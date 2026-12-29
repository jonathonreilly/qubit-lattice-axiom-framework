*Row 2755, gpt-6.3-astra max, state during its third session, 29 December 2026, 18:25 UTC. Written by the author, NOT CHECKED by another model, Lean drafts not run. The job goes on; the final file will replace this one.*

# What a neutral Wilson response must carry | job 2755

> **Expert prompt, imagined for David Brydges.** Build a scale-by-scale integration of the actual gauge law. Make the first strict gain come from noncommuting curvature in a signed neutral response. A spectral test leaves the estimate unpaid, a bare expansion loses control at crossover, and a library sweep earns its time only if it changes the calculation. Keep the scale and observable explicit. Try to defeat each gain with a photon and with a gapless field hidden in an interaction.

## Current summary and checkpoint

**Continuation in progress.** Incoming SHA-256 b09cc522a5676619c9a188a83b59f83911a3d32866c84989fcb7da05ef5ecc74. All input digests except the push index still match. It now includes [2752](drafts/push/2752.md) §§37–38. I will test conditional deletion on the physical walls, keeping the signed change of the posterior and the geometry of what is observed. In particular an estimate requiring thicker observations must charge that change. The common rotation cancels in (75).

**ARGUED.** Keep the full Jaffe–Witten target, including existence and nontriviality. The immediate question needs to distinguish scalar diffusion time, physical translation and transport of a derivative index. They probe different frequencies. I asked which part of the actual neutral overlap can be suppressed at physical distance and what the rest must do in a shell. No account, payment or owner action was needed. I cannot establish historical priority.

**PROVED on paper, direct estimate (70).** On a finite SU(2) Wilson four-torus let \(f\) be any centered square-integrable invariant measurement supported on \(q\) time slices. This includes the forecasts on the two receding walls. Set \(h_f=dL^{-1/2}f\) for the full Wilson diffusion \(L\). Then \(\langle h_f,h_g\rangle\) is exactly the scalar covariance. Move each coefficient one time step, transporting its colour back with the actual temporal link. For the spectral projection \(P_I\) of this unitary shift on **any** angular interval of length \(\sigma\), time period \(P\) in lattice units,
\[
       \|P_I h_f\|^2\le C(1+\beta+q)(\sigma+1/P)\|f\|^2 .
\]
There is no lower frequency cutoff or smoothing in this bound. At fixed physical width in momentum, \(P\gtrsim 1/a,\ \sigma=O(a)\), it removes that part of the wall overlap at cost \(O(a(1+\beta))\) in the two input norms. A normalized neutral Maxwell slice square violates it even at angle zero. Section 20 proves it by paying for mixed derivatives of both endpoints, conditioning on a complete line, and localizing the part omitted by a short heat step.

**PROVED on paper, repeated estimate (66).** For arbitrary separated probes on the same SU(2) law there is a second estimate on the signed covariance. At distance \(d\) in lattice units, logarithmically growing \(\beta\) and \(l=\lfloor\sqrt\beta\rfloor\), one can retain only words with order \(d^2/\sqrt\beta\) or more actual direction changes, or words with both of the following features, at any fixed accuracy for large physical-scale lattice distances.

* Order \(d^2/\beta^{3/2}\) longitudinal comparisons through \(l\) links.
* Either order \(d^2/\beta\) readings of large local plaquette deficits, or order \(d^2/\beta\) readings **in each of three directions** between two genuine mixed force factors.

The coefficients, taper, constants and finite bounds are in §§17 and 19. The estimate repeats across exact spatial cuts. The readings are signed operator insertions. They are not event probabilities. A key calculation is (37), (43), (55): a derivative at the opposite link still sees an individual face after every corner entering the output has been summed. Equation (63) then charges the cost of following a longitudinal transport even on atypical fields. Earlier results (32), (35) require many turns for every compact connected simple Lie algebra. They have no directional reading requirement.

**FAILED as a gap proof.** The shared Gaussian photon fails the new pair test. The interacting example (59) pays for the pairs and fails the column test with identity transport. Section 21 shows that noncommuting rotations built from its own variables can even pay the joint test and the angular bound while the scalar marginal stays free. This comparison lacks the Wilson gauge identity. In Wilson theory itself the two common rotations cancel exactly on the physical translation line (75). The first unproved step is contraction of the remaining signed overlap at a fixed physical distance (§23). There is no bound here on the first physical box and no proof of a continuum mass gap.

**Checkpoint.** Six lists read in sequence in the first session, all 2,311 rows matched to saved reads in the continuation. The 29 digests in [work/sources.sha256](work/sources.sha256) matched. Leads follow, trials in [TRIED.md](TRIED.md), proofs and failures in §§1–23, source places at the end. No Lean run. Finite drafts in work/Force.lean and work/Column.lean. Exact sample checks in work/check_column.log. Continue at the boundary-dependent term in §23. The common-transport route stops at (75).

## Candidate notes in reading order

### Part 1 (386 rows, abel-phase through curvature-minors)

**ARGUED, leads only.** adjoint-chain and adjoint-pairings suggest keeping the colour indices until the two paths forming a singlet have actually separated. commutator-cut and commuting-pairs suggest charging the angular deficit only where a transported vector could be nearly parallel. clipped-determinant suggests studying the bottom of the adjoint Laplacian under Wilson rather than using an arbitrary connection. Try the squared propagator including paths returning to the same bond. centered-pair could bound how much a bilinear conditional weld passes to arbitrary neutral functions. chain-differences and bridge-rectangle could retain cancellations through seams. conditional-overlap addresses exceptional configurations chosen by the response. block-fourth could handle repeated contacts in four dimensions if there is a positive path expansion. Pure trace tests and copies-product-rule do not supply a field loss.

### Part 2 (386 rows, curved-gaussian-thresholds through half-index-cusp)

**ARGUED.** defect-localization looks especially useful. Apply it to a *field-dependent* nearly parallel adjoint direction where it places its own squared mass. equal-visits may already do the unweighted walk problem. Combine these with frustrated-squares to keep holonomy in a matrix energy before taking absolute values. edge-harmonics may handle intersecting commutator tests. cyclic-reassignment could exchange relative orientations along a long cycle. diagonal-seam isolates the interaction of the two ends but still needs its size. flat-action, force-tensor and filtered-closure could control nonlinear force terms by their own energy rather than their maximum. deleted-source-bound and disagreement-deletion need a positive expansion.

### Part 3 (386 rows, half-line-deficit through odd-charge)

**ARGUED.** holonomy-log for the almost commuting locus, loop-curvature for one-link motions, interleaved-triple for hiding subproducts, and influence-moments for dependence of a stiffness on its own direction. Try to eliminate the direction entirely by minimizing the sum of discrepancies over paths with the same endpoints. marked-layer-gap offers a soluble conditional reference. moving-predictors and marginal-kernel may allow a loss to telescope across successive cuts. log-avoidance targets degeneracy in equality cases. long-leg and momentum-differences risk controlling only already differentiated observables.

### Part 4 (386 rows, odd-cubic through rank-trace)

**ARGUED.** plaquette-pinning (three entries) already targets spectral tails of the static connection Laplacian. Seek a statement for *slow random coefficients* of the Wilson field, with no volume exception, or for separated neutral insertions. plaquette-commutator may help with the curvature term of a differentiated equation. pinned-redraw, path-scores and opposite-drifts give ways to avoid a worst-case one-link estimate. patch-coboundaries and plaquette-moments could pay for defects. plaquette-locking cautions against exact independent reset arguments. orientation-triple distinguishes noncommuting information absent from pair data.

### Part 5 (386 rows, rare-valuation through split-sheets)

**ARGUED.** signed-packets for direction-dependent signs during propagation, separating-cut-tests for a sample-dependent derivative on each cut, score-translation for an adaptive tilt, and ray-density-test for integration along energy-weighted paths. rotated-staples, rotation-predictor, sparse-plaquette-paths and spin-memory set benchmarks for genuine neutral propagation versus a restricted product of conditional contractions. skew-plaquettes offers a local gauge-invariant tensor. replica-powers and shell-feedback might transmit a one-leg bound to a bilinear one if signs can be controlled. resolvent-coordinates for the scale cost of iterating a form bound.

### Part 6 (381 rows, split-stabilization through zero-strips)

**ARGUED.** two-field-occupancy looks directly relevant to using a normalized derivative as well as the mode. static-mazur, squared-score, star-heat and triangle-hessian suggest extracting what the score equation already pays for. stress-witness suggests a nonlinear escape estimate from a putative kernel. tree-frames, two-slice-angles and weighted-strings use products with shared links. unsigned-errors and translated-wall may help with reweighting after prediction. First choice is to put the cost of tracking a random connection on the *same* slow coefficients as in the response. A second possibility is a linked sequence of conditional neutral transmissions.

## 1. Which quantity to attack

**CITED.** Jaffe and Witten, §4 p. 6, require the gauge-invariant local fields, short-distance identification and axioms as well as a finite strictly positive mass. Nothing below changes that question. I choose SU(2) because each fundamental link lives on the round unit sphere in four real dimensions. This gives an exact expression for a derivative of the force in the original variables.

**ARGUED, controls first.** In 2732 §§4.9–4.10 a long cell interaction can hide a critical sign even with prescribed thin slab laws, and special plaquette weights on a grid can transmit a sign down tubes. I use these as challenges, without assuming the continuum claims about either example. A proof using only one conditional moment or a fixed support has to be tested by the former, a proof using only Markov locality by the latter. The calculation must handle tests of arbitrarily many links. In 2744 §14.3 (B71) changing the sign of an improvement affects a three-insertion test with ambiguous pair data. I will use the action itself and test with an arbitrary gradient, including the gradient of an invariant composite. Even a positive answer to a restricted transport question can coexist with a hidden neutral sector. The decisive control below is the same mixed derivative and a transverse, **quadratic** low scalar of the free field.

**CITED, notation.** As in 2746 §§25–26, take a finite four-dimensional periodic lattice, all periods at least five. Write one unit quaternion \(X_e\) at each positive link, and use probability
\[
 d\nu=Z^{-1}e^{-S}\prod_e dX_e,\qquad
 S=\beta\sum_p(1-\mathrm{Re}\,X_p)+\sum_e V_e(X_e),\qquad B=1+\beta,\quad \beta>0 .
\]
Haar probability, one weight per unoriented square, \(\mathrm{Re}=\tfrac12\mathrm{Tr}\), smooth real one-link potentials. A link is called free here if its extra potential is zero. Thus \(\nu\) can be the ordinary Wilson law or **any** fixed posterior of 2746, with the observed links excluded from the free set. No bounds on the other potentials are required. Let \(L=d^*d\) on scalar functions of the field in the product round metric, with the adjoint taken in \(\nu\). Use unscaled lattice units and write \(\|\cdot\|\) for the \(L^2(\nu)\) norm including any Euclidean indices. This is a configuration-space Laplacian, with no identification of its clock with physical time.

Take \(f\) anywhere in the spectral subspace \([0,\Lambda]\) of \(L\), \(u=df\). The applications use \(\Lambda\le B\), with no lower bound on a nonzero frequency. The spectrum is discrete and its eigenfunctions are smooth by ordinary elliptic theory on this compact manifold. We use the **relative** measure
\[
                     |u_e|^2\,d\nu\,/\,\|u\|^2
\]
on pairs of a starting link and a field if \(\|u\|>0\). This choice can place the starting link and virtually all the weight of the measurement where an unweighted estimate is worst. If \(G\) is a centered neutral input one can take \(f=L^{-1/2}{\bf1}_{(0,\Lambda]}(L)G\). Its gradient has squared norm exactly the slow spectral mass of \(G\). No special choice of Fourier mode or fixed number of input plaquettes is needed.

## 2. Simultaneous changes of links seen by the slow field

**PROVED on paper.** Let \(\mathcal I_k\) be *all* unordered sets of \(k\) free links with no two in a common face. In every link take the three derivatives \(D_{e,b}\) for \(X_e\mapsto\exp(tb)X_e\) with \(b\) an orthonormal imaginary quaternion basis. In \(D_A\) take one derivative at each member of \(A\), with the norm summing over all choices of its basis labels. Express \(u\) in the *other* orthonormal frame \(X_e\mapsto X_e\exp(tb)\), so taking its components commutes with every \(D\). Then
\[
 \boxed{\quad
 \sum_{A\in\mathcal I_k}\|D_A u\|^2
 \ \le\ \prod_{j=1}^k(C_0\beta+\Lambda/j)\,\|u\|^2 ,
 \qquad C_0=108\text{ suffices}.\quad}                                      \tag{1}
\]
In particular the sum has no factorial and no factor counting the sites. This is the main change from a probability bound for fixed disturbances. It also holds for vector-valued \(f\), by summation.

**Proof.** Set \(E_k(f)=\sum_A\|dD_A f\|^2\), which is the left side, and \(W_k(f)=\sum_A\|D_A f\|^2\). Thus \(E_0=\|df\|^2\). For \(k\ge1\), \(k W_k\le E_{k-1}\), by marking one member and then allowing its derivative at every link. Write
\[
 L=-\sum_g D_g^2+\sum_g (D_g S)D_g
\]
where single lower-case derivative indices in sums include colour. The sum of squares commutes with every \(D_i\) by invariance of the round Laplacian. For \(i\) at a free link,
\[
 [D_i,L]=\sum_g (D_iD_gS)D_g+\sum_g (D_gS)[D_i,D_g].
\]
Only the same link or a cofacial one occurs. The last sum uses only the same link. Each face derivative or second derivative in unit coordinate directions costs at most \(\beta\), by multiplication of unit quaternions. At the same link the brackets of distinct coordinate directions equal twice another unit direction up to sign. The absolute row and column sums of the resulting coefficient matrix (free rows, all columns) are at most \((6\cdot4\cdot3+2\cdot 2\cdot6)\beta\le C_0\beta\). Thus its pointwise Euclidean operator norm is at most \(C_0\beta\), by weighted Cauchy–Schwarz. Any other member of \(A\) commutes with this entire first-order expression. In particular differentiating the commutator never introduces a second marked member.
 
It follows that, summing the squared norms of \([D_A,L]f\), we pay at most \(k C_0^2\beta^2 E_{k-1}(f)\). Indeed first use the square-of-a-sum bound on the \(k\) choices of distinguished member, then group by the remaining set and use the matrix bound, extending the distinguished member to all free rows. Pair \(L D_A f\) with \(D_A f\) and sum to get
\[
 E_k(f)\le\sqrt{W_k(f)W_k(Lf)}+C_0\beta\sqrt{k W_k(f) E_{k-1}(f)} .
\]
If \(E_{k-1}(h)\le b_{k-1}\|dh\|^2\) throughout this band, apply it also to \(Lf\), using \(\|dLf\|\le\Lambda\|df\|\). This proves (1) with \(b_0=1\). The frame choice matters at a derivative on the coefficient's own link.

**PROVED, a version without a hard cutoff.** By the same proof, if \(\|dL^j f\|\le M D^j j!\) for \(j=0,1,\ldots\), then \(E_k(f)\le M^2(C_0\beta+D)^k\). To see the precise issue with the factorial, induct simultaneously on \(k\) for \(L^j f\) with
\[
 E_k(L^j f)^{1/2}\le M D^j j! \binom{j+k}{k}^{1/2}(C_0\beta+D)^{k/2}.
\]
The recurrence before the induction is
\(E_k(h)\le C_0\beta E_{k-1}(h)+\sqrt{E_{k-1}(h)E_{k-1}(Lh)}/k\).
The extra ratio at \(j+1\) in the square-root bound is \(D\sqrt{(j+1)(j+k)}\le D(j+k)\). The allowed binomial ratio in the squared bound is \((j+k)/k\). In particular \(f=e^{-tL}h\) permits \(D=1/t,\ M=\|dh\|\) by the exponential series. This is diffusion smoothing on the true interacting measure.


## 3. Making a local small probability survive a slow mode

**PROVED.** Conditional on all links except a free link \(e\), its density \(p\) on \(S^3\) is proportional to \(\exp(h\cdot X_e)\), \(|h|\le6\beta\), since every face is linear in this quaternion. Let \(a\) be a unit four-vector chosen from the exterior. For \(0<r\le1/2\), any differentiable scalar or vector \(v\), conditionally,
\[
 \int_{|a\cdot X_e|\le r/\sqrt B}|v|^2p
 \le C r\int \left(|v|^2+B^{-1}|D_e v|^2\right)p.                       \tag{2}
\]
Here \(D_e\) includes all three colours. This is for a thin band about a great sphere. The factor \(r\) is adjustable after all fixed geometric counting constants are known.

**Proof.** Set \(w=\sqrt p\,v\), \(b=\log p\). By integration by parts,
\[
 \int p|\nabla v|^2=\int |\nabla w|^2+
                  (|\nabla b|^2/4+\Delta b/2)|w|^2 .
\]
The potential in parentheses is at least \(-9\beta\) since \(\Delta b=-3h\cdot X_e\). Slice Haar along \(z=a\cdot X_e\). For \(|z|\le3/4\) the density is a fixed constant times \((1-z^2)^{1/2}\) and the axial part of the squared gradient is \((1-z^2)|\partial_z w|^2\), in coordinates \(X_e=za+\sqrt{1-z^2}\,\omega\). At each \(|z|\le r/\sqrt B\) average the fundamental theorem of calculus along an interval of radius \(1/(4\sqrt B)\) around \(z\). Cauchy–Schwarz bounds the value squared by a constant times \(\sqrt B\int|w|^2+B^{-1/2}\int|\partial_z w|^2\) on the larger strip. Integrate on the smaller strip and over \(\omega\), then use the displayed identity. No choice of the centre of the tilt was made.

**PROVED, simultaneous form.** For \(m\) such tests on different free links with no common plaquette between any two selected links, the axes and the selection of links fixed given the exterior of all selected links, the joint integral is bounded by
\[
                 (Cr)^m\sum_{A\subseteq I} B^{-|A|}\|D_A v\|^2 .          \tag{3}
\]
Here \(I\) is the selected set, fixed in the unconditional formula. For selections depending on the exterior use the conditional version with the same selected set throughout that fibre. Indeed the remaining variables are conditionally independent. Apply (2) successively to \(v\) and its derivatives on the other selected links. This proof also works in triangular order when each still present test is independent of the link being removed and its axis reads any later links. For that version take a fixed list of links. No derivative is put on an indicator.

The point of using the sum over **all** \(A\) in (1) comes now. Suppose for each start \(e\) there are at most \(D^m\) deterministic candidate lists of \(m\) such tests. A different list is allowed for each \(e\). Under squared gradient weights the probability that some list at the selected start passes is at most
\[
              (C D r)^m \sum_{k=0}^m (C_0+1)^k
           \le [C D r(C_0+2)]^m.                                        \tag{4}
\]
Use (3) with \(v=u_e\) in the commuting frame of §2. For fixed \(e\) bound its subset sum by the full sum over \(\mathcal I_k\) separately for each list. Only then sum over \(e\) and use (1). This order avoids the volume factor and requires no independence of the gradient or the chosen path. The same conclusion for a constant scalar weight at one deterministic root uses (2) with \(v=1\).

## 4. What actually propagates from one link force to the next

**PROVED.** Hold a direction \(i\) and the \(i\)-coordinate of the base fixed. Regard the parallel \(i\)-links as the vertices of a transverse three-torus, with its ordinary nearest-neighbour graph. Neighbours \(x,y\) are opposite links of one face. Use \(X_x\) for their quaternion variables. The plaquette term in the negative log density is
\[
     \beta(1-X_y\cdot R_{yx}X_x), \qquad R_{xy}=R_{yx}^{-1}\in O(4).
\]
Indeed the other two sides give left and right unit multiplications, with inversion of the plaquette if necessary. The whole family \(R\) depends only on links in directions different from \(i\). With \(\Pi_y=I-X_yX_y^\top\), the mixed block taking an increment of link \(x\) to a change of the force \(-\nabla_y S\), divided by \(\beta\), is exactly
\[
       M_{yx}=\Pi_y R_{yx}|_{X_x^\perp},\qquad M_{xy}=M_{yx}^*.             \tag{5}
\]
There are no frame derivatives across different links. This includes all the mixed blocks between distinct \(i\)-links of this layer. Singular value one occurs even for a random individual face. The tangent spaces and products transform isometrically under gauge transformations. In particular the norm-squared readings below for invariant \(f\) are neutral. They need no external charges, replicated weight, Gaussian matter or replacement of the action Hessian by a covariant Laplacian.

**Four vertices.** Call a free vertex \(x\) good if the radius-three graph ball consists of free vertices and the following holds for every four-vertex nearest-neighbour tree in it containing \(x\). Transport its four normals \(X_z\) to one root along the tree by the \(R\)'s. Require the four-column matrix to have least singular value at least \(\delta/\sqrt B\), \(0<\delta\le 1/4\). Changing the root left multiplies by a common orthogonal map. When all links of the ball are free, a failure has a witness of the type (2), with \(r=2\delta\), among a bounded number of choices. Indeed take a unit vector of coefficients giving a combination of length less than \(\delta/\sqrt B\). One absolute coefficient is at least \(1/2\). Project orthogonally to the other three columns on a unit normal chosen measurably from them, for example by projecting the first coordinate vector with nonzero projection, in fixed order, and normalizing. Pull back to the distinguished link. The axis does not use that link. Thus for roots more than eight graph steps apart these tests can be used together in (3). The side links in \(R\) are never the selected \(i\)-links.

**The deterministic loss, including unbounded returns.** Start a nearest-neighbour walk at a good vertex and stop at the first discovery of a fourth distinct vertex. Its ordered product of (5) has squared operator norm at most
\[
                         1-\delta^2/(48 B).                             \tag{6}
\]
Up to discovery the first three vertices form a tree since this graph has no triangles. Include only the entering edge to the fourth. Transport everything to one frame along this tree. Now the operations are orthogonal projections onto the hyperplanes of the four normals in order, with input already tangent to the initial link.

Here is the reason for stopping at exactly four. Among the first three vertices take the one whose **last** visit before discovery comes earliest. Starting there, the suffix goes from a vertex \(A\) to a nonempty alternating string on \(B_1,B_2\) containing both, then to \(D\). No limit on the length of the string. Let \(v\) be a unit vector at \(A\) in its hyperplane and \(d\) its total squared loss on the suffix. The first projection in the string changes it by at most \(\sqrt d\). From there the entire rest of the alternating string changes it by at most \(\sqrt{2d}\). To see this, remove the common intersection. The remaining two ranges are lines, with unit directions chosen at inner product \(c\in[0,1]\). An initial coefficient \(b\) on the first line becomes \(bc^k\) on the final line after \(k\ge1\) changes. The squared displacement is at most \(2b^2(1-c^{2k})\) since the inner product of initial and final components is at least \(b^2c^{2k}\). Equal hyperplanes do nothing. The last projection changes the result by at most \(\sqrt d\). Hence \(v\) has inner products of absolute value at most \(4\sqrt d\) with each of the three other normals, and zero with the first. The transpose singular-value bound gives \(\delta^2/B\le48d\). The prefix only contracts, proving (6). For complex inputs use the same real operator norm.

**PROVED, large-distance bound.** Let \(\mathcal W_e(R)\) contain every finite walk from \(e\) in its own parallel layer reaching transverse graph distance \(R\), staying in vertices with free radius-three balls up to and including first arrival. It can stop on arrival or continue, with arbitrary returns. Let \(M_\pi\) be the ordered product and let \(Z_e(R)=\sup_{\pi\in\mathcal W_e(R)}\|M_\pi\|_{\rm op}\), zero if empty. With absolute constants,
\[
 \boxed{\qquad
 \mathbb E_\nu\sum_e |u_e|^2 Z_e(R)^2
       \le C \exp[-c R/(1+\beta)]\,\|u\|^2 .
 \qquad}                                                              \tag{7}
\]
The sum can include every layer and every orientation. In particular the left side bounds \(\mathbb E_\nu\sum_e\sup_\pi|M_\pi u_e|^2\). The mark may be any scalar low mode or superposition in §1. The estimate is uniform in every external report, and in the volume and aspect ratios. There is also \(\mathbb E_\nu Z_e(R)^2\le C e^{-cR/B}\) at a fixed root with no weight.

**Proof.** If any reaching walk exists, erase loops through first arrival, obtaining a simple path whose first \(R\) steps are in the visited set. We use loop erasure only to locate distinct vertices. We never replace its matrix product. From a fixed root there are at most \(6^R\) such prefixes. If at least half the first \(R\) sites are bad, a greedy packing yields at least \(m=\lceil R/(2b)\rceil\) bad sites at pairwise distances greater than eight, with \(b=17^3\) an upper bound on a radius-eight ball. Choose exactly \(m\). Counting subsets by \(2^R\) and witnesses at each selected site by some absolute \(d_0\) gives at most \(D^m\) lists, \(D=12^{2b}d_0\). Only prefixes with free balls are used. By (4) with a sufficiently small fixed \(\delta\), under the normalized squared gradient weight the probability of any such prefix is at most \(2^{-m}\). This choice may make the constants very small. The argument has no asymptotic entropy assumption.

Otherwise among these visited sites at least \(R/2\) are good. Discard those within distance two of the first-arrival endpoint, at most \(5^3\). Greedily pack the rest with mutual distances greater than three, keeping at least \((R/2-5^3)/7^3\) when positive. Order these by their first visits **on the original walk**. After each such visit it discovers four distinct vertices counting from that visit before or at arrival, since it must reach a distance of at least three. This segment cannot include the next chosen site since all four vertices are within distance three. Thus the segments are disjoint. Apply (6), bounding the rest by one. Combining the two bounds and increasing \(C\) for bounded \(R\) proves (7). The proof for a fixed root uses the last sentence after (4). All suprema here are over countable sets.

**PROVED, branching and scale.** For a given field one can sum these paths with arbitrary signed scalar weights, even chosen after seeing \(u\), with total absolute weight at most one per start (in a common output space after arbitrary contractive endpoint maps). The same estimate on the squared output follows by the triangle inequality. Alternatively for matrices of path weights with both absolute row and column sums at most one, sum squared norms over outputs, using row Cauchy–Schwarz then the column sums with (7) at inputs. On doubling \(R\) the deterministic proof charges each new disjoint segment again. With spacing \(a\), \(R\ge r/a\) for fixed \(r>0\) and \(\beta=O(\log(1/a))\), the relative cost in (7) vanishes faster than any power of \(a\). This says nothing about a finite physical mass of the full theory. It would be too rapid to describe all propagation in a nontrivial continuum limit.


## 5. Turning a corner. A failure, and how to sum returns before it happens

Use the full link graph, where two different links are neighbours when they share a face, degree 18. For a face \(p\) and distinct edges \(e,e'\) of it, continue to write \(M_{e'e}=-\beta^{-1}(\nabla^2 S)_{e'e}\). These are exactly the off-diagonal coefficients of the differentiated Wilson drift, with the force sign. There is just one shared face.

**PROVED, simultaneous frames at a face.** Orient and order the four sides and write the holonomy \(P=c+\mathbf b\), \(c=\cos\theta\), \(\mathbf b=\sin\theta\,n\). Choose the frame at each side by writing a varying oriented factor as \(\exp(tw)X\) and conjugating \(w\) by the prefix before it. For a reversed edge this includes the isometry from differentiating inversion. Thus in a multiple variation the exponentials in these four frames appear in order at the left of \(P\). For \(j<k\) the mixed coefficient is
\[
       \mathrm{Re}(v_jv_k P)=-c\,v_j\cdot v_k-\mathbf b\cdot(v_j\times v_k).
\]
The move forward in order is \(-cI-[\mathbf b]_\times\), the reverse its transpose. All moves within this face multiply the axis by \(-c\), and on its perpendicular plane are \(-e^{\pm i\theta}\) after choosing orientation there. At a shared link the coordinate change between faces is a real orthogonal map. In any fixed link frame, the unnormalized axis \(\mathbf b\) is, up to sign, the vector representing the derivative of that plaquette trace. With any other one of its four links variable, the three components are an orthogonal projection of an orthogonal image of that unit quaternion. This follows also by writing the trace as the dot product of the shared link and its staple, and differentiating in three orthonormal tangent directions. Its norm is \(\sin\theta\).

**FAILED, with an exact counterexample to a tempting strengthening of (7).** On this graph the supremum of the norm of an individual product over all walks between any two fixed links is **one almost surely**, even if they are far apart. At a face a triangle of moves on three of its four sides returns to the same link, acts by \(-e^{\pm i\theta}\) in the plane and costs nothing there. Every face has irrational \(\theta/\pi\) almost surely by absolute continuity. The positive powers are dense on the circle (arbitrarily small rotations follow by pigeonhole, then take multiples). Between two consecutive faces choose a unit direction in the intersection of their two planes at the switching link. In each face enter in its plane, make as many triangles as needed and move to the required output link so as to approximate the prescribed exit direction. This works for an itinerary of any finite number of faces, combining adjacent equal ones. Errors add since every map contracts. Start in the appropriate plane and let the per-face tolerance tend to zero. The same supremum result holds under any absolutely continuous squared-mode weight. A zero-length move within a face can be realized to arbitrary accuracy on its plane by triangles as well. Thus a proof by maximizing over individual paths, with no control of these circuits, would be false.

**PROVED, summing a family of paths.** There is nevertheless an estimate for the actual *signed sums* of mixed blocks, at arbitrary order. A run is a maximal sequence of consecutive moves on one face. Prescribe that face, its entry and exit links and its length \(k\ge1\). Let its matrix be the arithmetic average over all sequences of that length within the face with those endpoints and no consecutive equal links. Use only nonempty choices. Runs can have unbounded lengths. Multiply such matrices in order with consecutive faces distinct. Denote the result by \(N_\pi\) for such data \(\pi\). This is the exact conditional average for uniform walks on the degree-18 graph given the run data. No conditional independence of the *field* is involved. We also allow more selective sums below.

Let \(Z'_e(R)\) be the supremum of \(\|N_\pi\|_{\rm op}\) for data starting at \(e\) and **ending** at link-graph distance at least \(R\). In the posterior case require every side of every used face to have a free link-graph ball of radius five. In the ordinary Wilson law there is no restriction of this sort. Then
\[
 \boxed{\quad
       \mathbb E_\nu \sum_e |u_e|^2 Z'_e(R)^2
           \le C \exp[-c_* R/B^2]\,\|u\|^2 .
       \quad}                                                         \tag{8}
\]
The estimate holds also for a fixed root in the original probability without the factor \(|u_e|^2\). It permits completely adaptive choices of run data, and signed branch weights as after (7). The following proof indicates why summation inside the face matters.

### 5.1. The order of averaging

**PROVED.** For the matrix of a run it suffices to consider convex combinations of contractions with the following form in the entry and exit frames of its face:
\[
          (-c)^k\ \text{on the axis},\qquad
          t e^{im\theta}\ \text{on its plane},\qquad
          -1\le t\le1,\quad |m|\le3,\quad m\in\mathbb Z.                \tag{9}
\]
Indeed, decompose a word by its last visit to its starting side. Before departure there is a closed walk there, possibly empty. If the endpoint is the starting side this is the entire word. Otherwise take its next step and repeat on the remaining sides, which exclude that first side. In the end there is a simple path of at most three steps and one closed walk at each successive retained side on the still allowed sides. Conversely every such choice reconstructs a word and this is its last-visit decomposition. Keep the simple path and all the closed lengths. Each closed walk can be reversed independently, preserving these data, with uniform counting measure. The diagonal action on the line is unchanged. In the plane each closed-walk phase is replaced by its real part after averaging the two orientations. The factors commute in the one face frame. This proves (9), with the signs on the simple steps absorbed into \(t\). It works even if one fixes each closed walk up to reversal before averaging its two orientations. Consequently (8) allows the supremum over those finer choices as well. This cancellation takes place in matrix coefficients, before taking norms.

### 5.2. Three distinct faces

**PROVED.** Take the last part of a path consisting of a move or run on \(p\), a run on \(q\), a move or run on \(r\), all three faces different. At the first junction use the \(q\) frame, and likewise at the second. Write \(a,b,d\) for the unnormalized axes of \(p,q,r\) at these junctions, with \(b=\mathbf b_q\) common in the \(q\) frames. Let \(h=\delta/\sqrt B\). Make the following two tests.

* The matrix with columns \(a,b\) has smallest singular value at least \(h\).
* For the unit normal \(w\) to these two columns, require
\[
                   |d\cdot O w|\ge h
\]
for each orthogonal \(O\) preserving the axis as a line and acting there by either sign and on its plane by \(\pm e^{im\theta_q}\), \(|m|\le3\). Here \(O\) maps from the first to the second \(q\) frame.

Failure of the first test implies one of two belts of width \(\sqrt2 h\), by taking the larger coefficient and projecting onto a unit normal of the other column. Work for this test in a **fixed common tangent frame** at the first junction, so it need not depend on \(q\)'s coordinates. For either chosen face take a private link in it outside the other two. Each other face uses at most one of its sides, so a private link exists, distinct from the junction. Section 5's derivative description makes the projected coordinate a unit linear functional of this link. Failure of the second test is also covered by a bounded number of belts, now using a private link of \(r\), with both \(q\) frames, \(w\), and the rotations fixed. The case \(b=0\) already fails the first test. All of these are tests of type (2). For a fixed first link of the three runs take all possible incident choices and all pairs of junctions, a bounded number. All the tests use links within graph distance three of that first link.

For a unit input let \(l\) be its total squared loss on the three runs. Let \(v\) and \(v'\) be the input and output for the middle run in its own frames. From the axial factor and contraction,
\[
 |a\cdot v|,\ |b\cdot v|,\ |d\cdot v'|\le\sqrt l,\qquad |v|\ge\sqrt{1-l}.
\]
Indeed an input axial component of size \(s\) costs at least \((1-c^2)s^2\) and its output is no larger in magnitude. It suffices by convexity to use a single middle matrix (9), also taking single terms on the outside. Choosing the signs to match the two real factors gives one of the listed \(O\) with \(|v'-Ov|\le\sqrt l\), since \((1-|z|)^2\le1-z^2\) for real \(|z|\le1\). Decompose \(v=\alpha w+v_0\). The first test gives \(|v_0|\le\sqrt{2l}/h\). The second gives
\[
                 h|\alpha|\le 2\sqrt l+\sqrt{2l}/h.
\]
Consequently \(1\le l+|v_0|^2+|\alpha|^2\le 19 l/h^4\) for \(0<h\le1\). The squared norm of this triple is at most \(1-h^4/19\), including after averaging. No estimate on the probability of a long run has been used.

### 5.3. Counting where this applies

**PROVED.** Call a link bad if a test for any such triple starting there fails. One may instead declare it bad if a test fails for any starting link within distance two. The latter declaration involves a bounded number of possible witnesses in the ball of radius five. For centres at distances greater than twelve the selected links have no common plaquette and no test reads any other's selected link. Thus (4) and the simple path count used for (7) apply with degree 18, the size of a radius-twelve graph ball bounded by \(b'=1+\sum_{j=1}^{12}18^j\), and a possibly smaller absolute \(\delta\). Explicitly use \(m=\lceil R/(2b')\rceil\), \(D=36^{2b'}d'_0\) with \(d'_0\) the number of possible belts per centre, and take \(2 C D (C_0+2)\delta\le1/2\) in (4). Enlarge the absolute \(C\) there if needed. The failure weight is at most \(2^{-m}\).

For precision about the geometry, use the sequence of **run endpoints**, with zero moves deleted for loop erasure only. Each nonzero move is an edge of the full link graph. Erase loops in this sequence to get a simple path of length at least \(R\). On the event just obtained, at least half its first \(R\) links are good. Remove those within distance two of the final endpoint and pack with distances greater than three as before. From each selected run boundary follow whole runs until the third distinct face first occurs. This must happen because the union of the first two adjacent faces has link diameter at most two. The last three run names through the discovery are pairwise distinct because adjacent names differ. Their starting point lies within distance two of the selected boundary and the last endpoint within three. Thus §5.2 applies and the selected pieces are disjoint. Chronological order is given by the occurrences of these boundaries in the actual run sequence. This proves (8) just as in (7). The radius-five free-ball condition ensures that all tests used at a selected boundary are legitimate.

**PROVED, ordinary products at bounded cost.** Suppose instead that one retains individual words of length at most \(K R\), \(K\ge1\), with no averaging. The same estimate (8) holds with \(B^2\) in the exponential replaced by \(C K^2 B^2\). Indeed the packing above gives at least \(\rho R\) disjoint pieces for \(R\) larger than an absolute constant, for some absolute \(\rho>0\). At least half have middle run length at most \(H=\lceil 2K/\rho\rceil\). For these the second test needs \(|m|\le H\) and threshold \(h/(H+1)\). For the union estimate sum the factor from (2) over these choices before proceeding to the next separated test. It is bounded by a constant times \(\delta\) since \((2H+1)/(H+1)\le2\). The first test is unchanged. The lower loss becomes \(h^4/[19(H+1)^2]\). More generally only the middle-run net rotation exponent needs to obey this bound on that many pieces. Per-step suppression fails when arbitrary triangle windings are free, exactly as in the counterexample above.


## 6. Sum over *all* parallel paths at the Wilson diagonal scale

**PROVED.** On each transverse layer let \(P\) act on tangent coefficients at a fixed configuration by
\[
                   (Pv)_y=\tfrac16\sum_{x\sim y} M_{yx}v_x .
\]
Take the direct sum of these operators over layers. Use here the ordinary Wilson law. The same arguments work on a union of wholly free layers in the presence of arbitrary smooth pins off those layers, restricting inputs to that union and retaining the global norm on the right. The \(6\beta\) used in this normalization is the diagonal of the flat action Hessian. In particular no factor from the number of parallel paths remains to be paid. This operator includes exactly the same-direction off-diagonal part of the force derivative. The field is held fixed for these powers.

For the slow \(u\) of §1 and integers \(n,\ell\ge1\), \(2\ell\) at most the shortest period, one has
\[
 \boxed{\displaystyle
 \|P^n u\|^2\le
 \left[C e^{-c n/(B+\ell^2)}+ C(1+n)^3e^{-c\ell^3}\right]\|u\|^2 .}        \tag{10}
\]
Taking \(\ell=\lceil n^{1/5}\rceil\) when allowed gives \(C\exp[-c\min(n/B,n^{3/5})]\) on the right as multiplier, by absorbing the polynomial into the second exponential. This works through diffusive orders on a large torus. It includes paths confined near their starting link for the entire time.

**Proof.** At a fixed field write \((\ ,\ )\) for the fibre inner product. The self-adjoint contraction \(P\) satisfies, for either sign,
\[
 6(v,(I\mp P)v)=\sum_{\{x,y\}} |v_y\mp R_{yx}v_x|^2=:\mathcal E_\pm(v).
                                                                         \tag{11}
\]
Each vertex occurs six times in the diagonal sum. Projection can be omitted in the cross term by tangency. Each error dominates the absolute difference of the two lengths. For a good \(x\) in §4 use just the straight tree of three successive steps along one fixed transverse coordinate. Transport \(v_x\) with the corresponding signs. Its inner product at each new site with that site's normal is bounded in absolute value by the sum of the errors so far, by tangency of the actual \(v\). Squaring and adding, then using the four-normal bound, gives
\[
 \frac{\delta^2}{B}|v_x|^2\le 6\sum_{\text{three edges}} |v_y\mp R_{yz}v_z|^2.
\]
The factor six is \(1+2+3\). Summing over good roots counts an edge at most three times. In particular even without any box partition, (4) at one root with \(m=1\), summed in the relative measure and with \(\delta\) small, gives
\[
       \langle u,(I\mp P)u\rangle\ge c B^{-1}\|u\|^2                     \tag{12}
\]
on the unpinned lattice. Here brackets include integration. No spectral assertion for arbitrary field-dependent vectors follows from (12) by powering.

Partition a layer in rectangular boxes with side lengths between \(\ell\) and \(2\ell\) by dividing each period into \(\lfloor D_i/\ell\rfloor\) almost equal integers for that period \(D_i\). A box is acceptable if at least half its sites are good. For a scalar \(z\) its squared deviations from its box average sum to at most \(C\ell^2\) times the sum of squared differences on internal edges. Indeed in one dimension the variance sum is the sum of squared pair differences over unordered pairs divided by the length. Telescope each pair and use Cauchy–Schwarz, then bound the number of pairs by length squared. In a product use the telescoping difference from the successive coordinate averages, which commute and contract in squared norm. In an acceptable box the squared mean times the volume is bounded by four times the sum of \(z^2\) on good sites plus four times the variance sum, by estimating the mean at each good site. Apply this to \(z=|v|\). Hence for \(v\) supported in any union of acceptable boxes, zero elsewhere,
\[
                  (v,v)\le C(B+\ell^2)\mathcal E_\pm(v).
\]
The straight trees may leave this union. Their boundary errors are included in (11) by zero extension. Thus the compression of \(P\) to the union has norm at most \(1-c/(B+\ell^2)\). Both signs matter.

For a specified box there are at most \(8\ell^3\) vertices. If it is unacceptable we can select \(m=\lceil\ell^3/(2\cdot17^3)\rceil\) mutually separated failures as in §4. There are at most \(2^{8\ell^3}d_0^m\) lists, bounded by an absolute constant to power \(m\). Decrease \(\delta\) once more. Formula (4) gives an exceptional weight at most \(C e^{-c\ell^3}\) for **one box specified as a deterministic function of the starting link**, summed over all starts.

Finally partition each layer also into chunks of side lengths between \(n\) and \(2n\), using the whole period if shorter than \(n\). For a chunk \(Q\) use the union of all boxes touching its \(n\)-neighbourhood. For input \(1_Q u\) its first \(n\) steps are unaffected by compression to this union, by finite propagation. There are at most \(C(1+n)^3\) boxes in the union since each touches this neighbourhood. Number these boxes deterministically for each chunk. Sum the exceptional weights for each number using the preceding paragraph, omitting absent numbers. In detail the error is bounded by the sum over \(Q\) of the integrals of \(|1_Q u|^2\) on failure for that chunk, so the start used by (4) is precisely the input link. On success use the compression bound to power \(n\), and on failure use norm one. The outputs are supported in the \(n\)-neighbourhoods of their chunks, of bounded overlap since each nonsingleton partition interval has length at least \(n\). Cauchy–Schwarz with this constant overlap proves (10). This avoids a factor \(n^3\) on its first term and avoids any factor of the volume on either term.


## 7. An estimate with the changing field and the exact diagonal

**ARGUED, change of method.** Powers of (5) leave two problems even if all face runs can be summed. The coefficient field evolves during diffusion and the true diagonal need not equal \(6\beta\). For parallel motion there is a way to keep both exactly. I use the response of a tangent vector to an infinitesimal transformation which fixes the whole layer of its own links. It also yields a bound **with all turns restored** in §8. No claim of priority. In SU(2), 2719 §14 (57) already reports a uniform bound for a larger compression, by a different argument. I do not use that claim. Here the gauge action gives an explicit constant, works for every compact simple Lie algebra, and needs no exclusion of bad fields. It only applies to equivariant coefficients.

**PROVED.** Take any compact connected group with simple nonabelian Lie algebra, an invariant inner product and the corresponding product metric. Use the unpinned Wilson weight with a smooth real class action \(S=\beta\sum_p s(U_p)\), where \(s\) is invariant under inversion. This includes \(1-\mathrm{Re}\,\mathrm{Tr}(\rho(U_p))/\dim\rho\) for a finite-dimensional unitary representation. Put
\[
  c_{\rm ad}=\min_{|v|=1}\sum_b |[b,v]|^2,\qquad
  \kappa=c_{\rm ad}/14>0
\]
for an orthonormal Lie algebra basis. The minimum is positive by compactness and zero Lie algebra centre. For the unit quaternions \(c_{\rm ad}=8\) by \([b,v]=2b\times v\), so \(\kappa=4/7\).

Use \(\delta_\nu=d^*\) and the one-form operator \(\mathscr H=d\delta_\nu+\delta_\nu d\) on the full probability space. Its form is
\[
        Q(v)=\|\delta_\nu v\|^2+\|dv\|^2 .
\]
Identify one-forms with tangent vectors by the metric. Equivariance means \(v(gU)=g_*v(U)\) for the site gauge action \(U_{xy}\mapsto g_xU_{xy}g_y^{-1}\). Invariant scalar gradients are equivariant. The operator preserves this subspace because both measure and metric are invariant. Gaps below are on the indicated subspace of coefficient fields over the **whole** configuration space.

Let \(A\) first be a matching of links, so no two have an endpoint in common. Suppose \(v\) has only components in \(A\). The mixed \(A,A^c\) part of the exterior square immediately gives
\[
 Q(v)\ \ge\ \sum_{e\in A}\sum_{h\notin A}\|\nabla_h v_e\|^2
        \ \ge\ \kappa\|v\|^2.                                           \tag{13}
\]
For the second inequality at a configuration and \(e=xy\), choose an infinitesimal site transformation \(b\) at \(x\), \(\operatorname{Ad}_{U_e}^{-1}b\) at \(y\), zero elsewhere. These values are **frozen** while differentiating. The transformation fixes \(U_e\) and all other links of \(A\). It moves the other fourteen incident links with unit speed for a unit \(b\). On \(v_e\), in the frame \(\dot U_e=v_e U_e\), its derivative is \([b,v_e]\). By Cauchy–Schwarz its squared length is bounded by fourteen times the sum of the squared directional derivatives on those incident links. As \(b\) ranges over the basis, each such link direction ranges over an orthonormal basis, including the incoming edges by metric invariance. Sum first over \(b\) then over \(e\). The index of the differentiated component is retained throughout. No overlap factor or number of links enters. This proves the second inequality pointwise. The first inequality is integrated and uses no derivatives of the density.

Let \(I_i\) be **all** links parallel to a given axis \(i\). Each layer in §4 is a matching. Different layers of \(I_i\) have zero cross term in \(Q\). One way to see this is the identity
\[
        \mathscr H=\nabla_\nu^*\nabla+\mathrm{Ric}+\nabla^2 S .           \tag{14}
\]
In product normal coordinates the two second derivatives from the exterior square and divergence square cancel in mixed order up to the contracted curvature commutator, giving Ricci. The weighted adjoint adds contraction with \(\nabla S\), whose anticommutator with \(d\) on a covector is the directional covariant derivative plus its contraction with \(\nabla^2 S\), by the product rule. This gives the weighted rough Laplacian in (14). Only the last multiplication matrix connects different link indices and no face uses parallel links of different layers. Equivalently the two mixed orders in the form expansion cancel by integration by parts since a drift derivative between those layers is zero. Thus
\[
             \boxed{\quad 1_{I_i}\mathscr H1_{I_i}\ge\kappa I
                     \quad\text{on equivariant forms in } I_i.\quad}    \tag{15}
\]
Smooth equivariant fields are a form core by smooth approximation and averaging over the compact site group. For instance in SU(2) the actual operator on this block is \(\nabla_\nu^*\nabla+2+\beta\,\mathrm{diag}(\sum_{p\ni e}\mathrm{Re}\,U_p)-6\beta P\), by twice differentiating along a unit geodesic. The bound holds including negative diagonal contributions. The proof permits arbitrary strength per face in (15), even more general smooth gauge-invariant actions with the same absence of cross-layer Hessians.

**PROVED, locality.** For one such block \(H_i\), fields supported in link-index sets \(E,F\) at tail distance \(r\), and any \(t\ge0\),
\[
       \|1_F(H_i+t)^{-1}1_E\|
        \le {2\over \kappa+t}
           \exp[-c r\min(1,\sqrt{(\kappa+t)/\beta})].
                                                                         \tag{16}
\]
In fact conjugate by \(w_e=\exp(\rho\min(\mathrm{dist}(e,E),r))\), with distance between tails. Weighting does not differentiate the field or affect equivariance. In the real part of the conjugated form every paired off-diagonal entry acquires a factor \(\cosh(\log w_e-\log w_h)\). Its change in the full quadratic form is bounded by \(C_s\beta\rho^2\|v\|^2\) for \(0\le\rho\le1\), by finite incidence, bounded plaquette Hessian on a compact group and \(2|v_e||v_h|\le|v_e|^2+|v_h|^2\). Take this error at most \((\kappa+t)/2\). Pair the conjugated equation with its solution and divide by its norm to prove (16). The corresponding heat kernel at diffusion time \(q\) has norm between those supports at most \(e^{-\rho r-q(\kappa-C_s\beta\rho^2)}\), by differentiating the weighted squared norm. Constants hereafter may depend on the group, metric and \(s\).


## 8. Every direction present. A signed curvature estimate on the full response

**PROVED.** Continue in every group of §7, and suppose the one-face action has Hessian \(a_0 I\) at the identity, \(a_0>0\), as for the trace action of a representation nontrivial on the Lie algebra. Indeed its Hessian is the normalized trace inner product of the infinitesimal representation, an invariant form. The associated self-adjoint endomorphism commutes with the adjoint action, so each eigenspace is an ideal. Put \(G\xi=(\xi_x-\operatorname{Ad}_{U_e}\xi_y)_{e=xy}\) in the preceding frames. Use the exact gauge cancellation of 2719 §3.1, now splitting into **four** directions:
\[
 A=\mathscr H+a_0\beta GG^*, \qquad
 B_0=\bigoplus_i A_{I_i I_i},\qquad C=B_0-A .
\]
Here \(B_0\) is an operator, distinct from the scalar \(B=1+\beta\). For an invariant scalar \(\phi\), \(G^*d\phi=0\) and \(Ad\phi=dL\phi\) by \(d^2=0\). All operators act on the equivariant subspace. In particular \(A\ge0,\ B_0\ge\kappa I\). The off-block entries of \(C\) occur only at actual corners. In outgoing frames at the shared site, the second variation of the plaquette at unit holonomy has cross term \(-a_0\langle x,y\rangle\) for the two outgoing increments. This follows by differentiating \(s(\exp(x)U_p\exp(-y))\) there. The gauge cross term is \(+a_0\langle x,y\rangle\). By smoothness and bounded incidence,
\[
       |C_{eh}|\le c_s\beta\,\mathrm{dist}(U_p,1),\qquad
       \|C\|\le C_s\beta .                                               \tag{17}
\]
An incoming edge can be put in the outgoing frame by differentiating inversion. There is no change of field law or of the exact scalar response. For SU(2) in the round normalization \(a_0=1\).

Here is a constraint on **every** invariant slow disturbance, including those supported on all four directions:
\[
   \boxed{\quad
   \langle u,Cu\rangle\ge \kappa\|u\|^2-\|Lf\|^2
                      \ge (\kappa-\Lambda)\|u\|^2,\qquad u=df .
   \quad}                                                                \tag{18}
\]
The last inequality uses the spectral band, the first holds on the scalar operator domain by closure. Indeed the difference of the two energies defining \(C\) leaves \(\langle u,B_0u\rangle-\|Lf\|^2\). This is a signed lower bound for the full off-direction curvature contribution with no frequency denominator. A stronger local identity behind it is
\[
 \langle u,B_0u\rangle =
 \sum_i\big(\|L_i f\|^2 +a_0\beta\|G_i^*d_i f\|^2\big)
       +\sum_i\sum_{j\ne i}\|d_j d_i f\|^2,\qquad L_i=d_i^*d_i .
\]
Here \(d_i\) uses links in direction \(i\), and \(G_i\) denotes those rows of \(G\). The pure \(i\) exterior derivative of \(d_i f\) vanishes, giving the identity by the form definition. The last sum includes all derivatives in other orientations. The directional diagonal estimate uses also the derivatives in other layers of the same orientation after the cancellation in (14).

For the normalized slow response take any centered invariant \(f\in L^2(\nu)\) and put
\[
 \phi_t=(L+t)^{-1} f,\quad D_t=\langle f,L(L+t)^{-1}f\rangle,\quad
 M_t=t\|d\phi_t\|^2,\quad \Gamma_t^{(4)}=t\langle d\phi_t,Cd\phi_t\rangle .
\]
There is **no support or boundedness requirement** on this input. At \(t>0\),
\[
 \kappa M_t-tD_t\le\Gamma_t^{(4)}\le C_s\beta M_t,\qquad
 \int_l^T\Gamma_t^{(4)}\,{dt\over t}
       \ge \kappa(D_l-D_T)-(T-l)\|f\|^2 \quad(0\le l<T).                 \tag{19}
\]
Indeed \(\|L\phi_t\|^2\le D_t,\ M_t=-tD'_t\) by the scalar spectral formula, \(D_0=\|f\|^2\) on a connected group, and (17) bounds the absolute value. In particular the lower bound sees all of the arbitrarily low-frequency weight even if \(D_l-D_T\) tends to zero on **every** polynomial window with \(l>0\) in a lattice limit. It does so only with \(l=0\) in that case. The two-block analogue in 2719 (62) concerned SU(2) and a specific pair of direction classes. Equation (19) sums the four-way turns and does not assert the same bound on any preassigned pair.

### 8.1. Iteration at the full coupling

**PROVED.** On equivariant one-forms put
\[
 K=B_0^{-1/2} C B_0^{-1/2},\qquad T_0=(3I+K)/4,\qquad j_f=B_0^{-1/2}df .
\]
Here \(K\) includes every corner with its sign, and the inverse square roots include the full diagonal evolution. For \(v=\sum_i v_i\), positivity gives
\(\langle v,Av\rangle=\|\sum_i A^{1/2}v_i\|^2\le4\langle v,B_0v\rangle\).
Thus \(-3I\le K\le I,\ 0\le T_0\le I\). For centered invariant \(f\) the following sums converge:
\[
 p_n(f)=\tfrac14\langle j_f,T_0^n j_f\rangle\ge0,\qquad
 \sum_{n\ge0}p_n(f)=\|f\|^2,\qquad
 R_z(f)=\sum_{n\ge0} z^n p_n(f)
 =\langle df,[(4-3z)B_0-z C]^{-1}df\rangle\quad(0\le z<1).                \tag{20}
\]
A step retains weight \(3/4\) at the same coefficient and includes the four-way signed turn with weight \(1/4\). The step index is an iteration count, not the number of nonidentity factors in each expanded monomial.

For smooth \(f\), expand the inverse of \(4(I-zT_0)\) in the \(B_0\) metric. At \(z\uparrow1\) use the variational formula for the inverse of the positive form \(zA+4(1-z)B_0\). For any test \(v\), \(|\langle df,v\rangle|^2\le\|f\|^2\|\delta_\nu v\|^2\le\|f\|^2\langle v,Av\rangle\). This gives an upper limit \(\|f\|^2\), and testing with \(v=dL^{-1}f\) gives equality in the limit. The scalar inverse here is only at fixed lattice on the orthogonal complement of constants. Monotone convergence gives (20). Smooth approximation and polarization extend the positive summands and their sum by the isometry \(f\mapsto(\tfrac12 T_0^{n/2}j_f)_{n\ge0}\). This also defines \(j_f\) for nonsmooth inputs without assuming a finite gradient norm.

**PROVED, spatial payment.** For two invariant centered probes \(f,g\) with derivative indices separated by tail distance \(r\), let \(R_z(f,g)\) be the polarized right side. With \(\rho=c_s\min(1,\sqrt{\kappa(1-z)/\beta})\),
\[
 |R_z(f,g)|\le \sqrt2 e^{-\rho r}\sqrt{R_z(f)R_z(g)}.                    \tag{21}
\]
Indeed write \(M=zA+4(1-z)B_0\), \(v=M^{-1}dg\), and take the weight of (16) growing away from \(g\). Now \(M\ge4(1-z)\kappa I\), and its off-diagonal row sums are \(O_s(\beta)\), including the gauge term. In \(\mathrm{Re}\langle wv,w Mv\rangle\) the same cosh error as in (16) is at most half the \(M\) energy of \(wv\). The left side is \(R_z(g)\), since \(w=1\) on the indices of \(dg\). Duality in the \(M\) metric against \(df\), where \(w=e^{\rho r}\), proves (21). For functions of specified link sets the support assertion extends by smoothing on those sets and averaging over the gauge group, which does not enlarge the sets.

For \(N\ge1\) take \(z=1-1/(2N)\). Then \(z^n\ge1/2\) for \(n\le N\). If \(r\ge C_s\max(1,\sqrt{\beta N/\kappa})\), (21) and (20) imply
\[
              \boxed{\qquad
                  \sum_{n=0}^N p_n(f)\le4\|f-g\|^2 .
                    \qquad}                                            \tag{22}
\]
Indeed \(R_z(f-g)\ge(R_z(f)+R_z(g))/2\). The estimate also covers \(f=g\) constant zero. The inverse at \(z<1\) is a proof device. Every coefficient on the left is calculated using the original law and the fully coupled operator in (20).


## 9. Lower bound in any intervening slab, with repeated signed turns

**PROVED.** This is the main use of the group calculation. There is a lower bound on a spatially **specified part of the unmodified response**. Neither an integral down to an unspecified cutoff in (19), nor an upper bound on a turn count in (22), by itself locates that part.

Work on the finite periodic lattice with the original law of §7. Let \(f,g\) be real, centered, invariant probes on link sets \(E,F\), respectively, \(g\ne0\). Choose **any** deterministic spatial cutoff \(\chi\) of the link indices, equal to zero on \(E\), one on \(F\), in \([0,1]\). Require
\[
    |\chi_e-\chi_h|\le 1/r
\]
whenever there is an off-diagonal entry of \(A\) between them. Let \(S_*\) include both ends of every such pair on which the values differ, and write \(P_*=1_{S_*}\). For example use distance from one side clipped to a ramp, allowing for the maximum two steps between tails. A slab on a torus must intercept **both** ways round. With two receding walls one uses a ramp on each moving side. Smoothness in the configuration variables places no constraint on this cutoff.

The actual response and its iterates are
\[
 u=dL^{-1}f,\qquad
 W=B_0^{-1}C,\qquad
 u^{[m]}=\left[\,W(3I+W)/4\,\right]^m u,\qquad m=0,1,\ldots .
\]
Each operation \(W\) is a turn by the true signed curvature followed by the full changing-field inverse within an orientation. The polynomial has nonnegative coefficients summing to one in powers of \(W\) from \(m\) through \(2m\). In particular there are **at least \(m\)** turns, with no artificial increase of coefficients. Define the constants \(J>0\) so that the off-diagonal absolute block row sums of \(A\) are at most \(J\beta\), and take \(J\) larger if needed in the bounds below. Then
\[
 \boxed{\displaystyle
 \|P_* u^{[m]}\|
 \ \ge\ \frac{r}{\sqrt{J\beta}}\,
             \frac{|\langle f,g\rangle|}{\|g\|}
       -\sqrt{\frac{5m}{2\kappa}}\ \|f\| .
 }                                                                      \tag{23}
\]
For nested predictions \(g=E[f\mid\mathcal F]\) on the further walls, the ratio in the first term is exactly \(\|g\|\). The constants do not depend on spacings, periods, coupling, gradients of the inputs or a lower spectral cutoff. In particular, if \(\|g\|^2\ge\theta\|f\|^2\), for every integer
\[
       1\le m\le \frac{\kappa\theta r^2}{10J\beta}
\]
the left side is at least \(r\|g\|/(2\sqrt{J\beta})\). With \(r\) of order a fixed physical distance divided by the spacing, this allows a diverging number of turns. There is also an equivalent useful upper bound on the **remaining** predictable signal for fixed \(m\), obtained by moving the second term to the other side of (23). There is no assumption that the norm on the left is small.

**Proof, flux.** At first take smooth inputs. Then \(Au=df,\ \delta_\nu u=f,\ \langle u,Au\rangle=\|f\|^2\). Use
\[
 \langle f,g\rangle=\langle u,dg\rangle=\langle\chi u,dg\rangle .
\]
Cauchy–Schwarz bounds its square by \(\|g\|^2\langle\chi u,A\chi u\rangle\). The real part of \(\langle\chi^2u,Au\rangle\) vanishes since \(\chi=0\) on the source. Subtract this zero from the energy. All derivatives in field space, all diagonal terms and all noncrossing pairs drop out. The result is exactly
\[
 \langle\chi u,A\chi u\rangle
 =-\tfrac12\sum_{e\ne h}(\chi_e-\chi_h)^2
                 \operatorname{Re}\langle u_e,A_{eh}u_h\rangle
 \le {J\beta\over r^2}\|P_*u\|^2.                                        \tag{24}
\]
The sum uses ordered pairs. Thus the first term in (23) is already forced for \(m=0\). This part alone is also true for a Gaussian field.

**Proof, retention under turns.** Put \(v=B_0^{1/2}u\) and \(p(x)=x(3+x)/4\). Then \(\langle v,(I-K)v\rangle=\|f\|^2\) and \(u^{[m]}=B_0^{-1/2}p(K)^m v\). On \([-3,1]\), \(-9/16\le p\le1\) and \(1-p=(1-x)(4+x)/4\le5(1-x)/4\). Consequently
\[
  (1-p^m)^2\le2(1-p^m)\le 2m(1-p)\le (5m/2)(1-x).
\]
The middle inequality follows by telescoping, even for negative \(p\). Functional calculus gives the stronger global error
\[
       \|B_0^{1/2}(u-u^{[m]})\|^2\le(5m/2)\|f\|^2 .                       \tag{25}
\]
Apply (15), restrict to the requested slab and use (24). This proves (23). For \(L^2\) inputs approximate on their link sets. At fixed lattice the scalar spectral gap on centered functions is positive by compactness, so \(dL^{-1}f\) converges in norm. Its \(B_0\) form norm also converges since \(B_0=A+C\), \(C\) is bounded, and the \(A\) energy of each difference equals the squared input error. This proves the extension without a uniform scalar gap assumption.

**PROVED, signed curvature at a spatial cut.** The same calculation gives a compactly supported identity with an error localized to the edges of the cutoff. In an open source-free region take \(0\le\psi\le1\) supported there, with variation at most \(1/r\) as above, and \(S_\psi\) containing the varying pairs. Then
\[
 \langle\psi u,C\psi u\rangle
      \ge\kappa\|\psi u\|^2-{J\beta\over r^2}\|1_{S_\psi}u\|^2.          \tag{26}
\]
Subtract (24) with \(\psi\) in place of \(\chi\) from the \(B_0\) bound. If \(\psi\) equals one on a separating ramp, (24) supplies a lower bound for its first term. The error is a genuine boundary cost. An enormous response on the edges could pay it. Equation (23) avoids that error by localizing the **output** of the signed product. It makes no claim that each turn occurs inside the slab.


### 9.1. Normalize the slab reading and recover the covariance itself

**PROVED.** The unbounded norm of an inverse near zero can make a lower bound like (23) difficult to interpret. The following version has norm at most one from the scalar input. It recovers **the signed covariance**, on the chosen slab, through repeated turns on *both* inputs.

Use \(P_*\) also as the restriction map to the slab, with zero extension \(P_*^*\) and projection \(P_*^*P_*\). Write
\[
 T_*=P_* A^{-1} P_*^*,\quad
 Y_{m,\ell}(f)=(T_*+\ell I)^{-1/2}P_* u_f^{[m]},\qquad \ell>0 ,
\]
where the subscript names the input. This normalization is independent of both probes. It uses a global inverse compressed to the slab and does not amount to computing with a slab marginal. For constants depending only on the fixed action and group,
\[
 \boxed{\begin{aligned}
 \|Y_{m,\ell}(f)\|&\le\|f\|,\\
 \left|\langle f,g\rangle-\langle Y_{m,\ell}(f),Y_{m,\ell}(g)\rangle\right|
 &\le \left[\sqrt2\exp\!\left(-c\min\{r,r/\sqrt{\beta\ell}\}\right)
                    +2\sqrt{5m/(2\kappa\ell)}\right]\|f\|\|g\|.
 \end{aligned}}                                                        \tag{27}
\]
In particular for any required absolute error \(\epsilon\in(0,1)\) in units of the two norms, choose \(b\ge1\) with \(\sqrt2 e^{-cb}\le\epsilon/2\). For \(r\ge b\), take \(\ell=r^2/(b^2\beta)\) and any \(m\le\kappa\epsilon^2\ell/40\). There is no infrared remainder in (27). The slab may be chosen **after** the two supports are known anywhere between them. The estimate is also valid with different iteration counts bounded by \(m\) on the two inputs.

**Proof.** First, \(A^{-1}\) exists as a bounded operator at each fixed finite lattice, with no claim of a uniform bound. Indeed the elliptic kernel of \(\mathscr H\) consists of smooth closed and weighted co-closed forms. A closed one-form on the product group has the same periods as its average under left translations, since each translation is connected to the identity by a path, and integration around a closed curve is unchanged by a homotopy by Stokes' formula. The averaged form is left invariant and closed, so kills all Lie brackets by the exterior derivative formula. These span the semisimple Lie algebra. Thus all periods vanish, the original form is exact by path integration, and weighted co-closedness forces zero by integration by parts. Compact elliptic resolvent and \(A\ge\mathscr H\) give the assertion.

Write \(D=P_* A^{-1/2}\). Then \((T_*+\ell)^{-1/2}D\) contracts since \(DD^*=T_*\). Also \(u\mapsto u^{[m]}\) contracts the \(A\)-energy: in the \(B_0\) coordinates its multiplier \(p(K)^m\) commutes with \(I-K\) and has norm at most one. Hence the first line of (27). Equation (25) implies
\[
       \|Y_{m,\ell}(f)-Y_{0,\ell}(f)\|
                 \le\sqrt{5m/(2\kappa\ell)}\,\|f\| .
\]
Thus the only remaining error is at zero iterations.

Put \(M=A+\ell^{-1}P_*^*P_*\). Multiplication by \(M\) verifies the resolvent subtraction
\[
 A^{-1}-M^{-1}
 = A^{-1}P_*^*(T_*+\ell I)^{-1}P_* A^{-1}.
\]
Between \(df,dg\) the first inverse gives \(\langle f,g\rangle\) and the difference gives the zero-iteration slab inner product. It suffices to control the second inverse. Here the added scalar cost is **only on the slab**. Take \(v=M^{-1}dg\) and \(w_e=\exp(\alpha(1-\chi_e))\). The change in real energy under conjugation by \(w\) is at most
\[
        C_s\beta(\alpha/r)^2\|P_*wv\|^2 \qquad (0\le\alpha\le r),
\]
by the paired cosh calculation of (16), since every differing pair lies inside \(S_*\). This is at most half the \(M\)-energy of \(wv\) for \(\alpha=c\min(r,r/\sqrt{\beta\ell})\). The right side of the weighted equation paired with \(wv\) is \(\langle dg,M^{-1}dg\rangle\le\|g\|^2\). Apply \(M\)-duality against \(df\) where \(w=e^\alpha\), using \(M\ge A\) again. This proves (27) on smooth inputs. The extension follows by the contractions already proved. The auxiliary \(M\) occurs only in the proof of the error. Both iterates and \(T_*\) in the reading are at **zero** added cost.

**PROVED, a restriction on which slab modes can carry the signal.** Let \(H\) project on the spectral subspace \(T_*\ge q\ell\), \(q>0\). Replacing both readings in (27) by \(HY\) costs at most an additional \(q/(1+q)\) in the brackets, because
\(\|(1-H)(T_*+\ell)^{-1/2}D\|^2\le q/(1+q)\).
Conversely there is no upper cutoff on those eigenvalues in this proof. This one-sided restriction matters even though all the readings have bounded norm. The common normalizing inverse can still encode arbitrarily slow propagation.

**Application on the actual field, with no continuum hypothesis.** For a smooth or square-integrable centered invariant insertion inside one interval of the periodic time axis, let \(f_s\) be its conditional mean given the two spatial walls bounding the expanded interval at displacement \(s\), as in 2719 (30). Conditional on the spatial links in those two slices, all remaining links split between the two open time intervals, including each time link in its own interval. Every plaquette belongs to one interval or lies on a wall, so the conditional law factorizes. Thus these are also forecasts from nested exteriors. For \(f=f_s,\ g=f_{s+d}\), with the walls still disjoint and facing each other in each intervening interval, \(\langle f,g\rangle=\|g\|^2\). One may take the middle half of both intervals with a margin of two lattice steps for the ramp and its neighbouring links. Then \(r\ge c d/a\) for mesh \(a\ll d\), adjusting by rounding. It follows, at every fixed physical age and separation in this geometry, that
\[
  \left|\|f_{s+d}\|^2-
       \langle Y_{m,\ell}(f_s),Y_{m,\ell}(f_{s+d})\rangle\right|
   \le\epsilon\|f_s\|\|f_{s+d}\|,
 \qquad m\le c_{\epsilon,s(\cdot),G}\,{d^2\over\beta a^2}.              \tag{28}
\]
The dependence \(s(\cdot)\) in the constant denotes the plaquette action, not the age. If the retained variance fraction is at least \(\theta>0\), take \(\epsilon\le\sqrt\theta/2\). The signed overlap is at least half the retained variance. The conclusion is simultaneous in the choice of interior ramps of comparable width, with the same constants. If the fraction is smaller, the two forecasts have already lost that fraction's complement on this step. This is a quantitative statement on the true field at each spacing. It does not bound the overlap away from one. In particular (28) is not a proof of contraction of the forecasts.


## 10. Passing the signal through successive cuts

**PROVED.** The next step can be repeated. Use \(k\ge1\) ordered intermediate sets of link indices \(S_i\) with restriction maps \(P_i\), and use the definitions of §9.1 on each set with \(\ell_i>0\). Denote
\[
    J_i=P_i^*(P_i A^{-1}P_i^*+\ell_i I)^{-1/2},\quad
    O_i=A^{-1/2}J_i,\qquad h_f=A^{-1/2}df .
\]
The maps \(O_i\) are contractions, \(\|J_i\|\le\ell_i^{-1/2}\), and \(\|h_f\|=\|f\|\). Suppose each \(S_i\) contains all varying pairs of a ramp as in §9 of width parameter \(r_i\) from \(S_{i-1}\) to the final support \(F\), using \(S_0=E\). They can for example be disjoint pairs of bands on the two arms of the torus. For consecutive intermediate sets define the transfer
\[
        \mathcal T_{i,i+1}(m)
          = J_i^*\,p(W)^m A^{-1}J_{i+1}\qquad(1\le i<k).
\]
It is a contraction. Indeed \(A^{1/2}p(W)^m A^{-1/2}\) contracts by the argument of (27). The maps still act on functions of the whole Wilson field. The \(J_i\) are the same for incoming and outgoing passages and for every choice of \(m\).

Then
\[
\begin{split}
 \Big|\langle f,g\rangle-
 \Big\langle O_1^*h_f,\
        \big(\prod_{i=1}^{k-1}\mathcal T_{i,i+1}(m_i)\big) O_k^*h_g
 \Big\rangle\Big|
 &\le\|f\|\|g\|\left(\sum_{i=1}^k e_i+
                  \sum_{i=1}^{k-1} b_i\right),\\
 e_i&=\sqrt2\exp[-c\min(r_i,r_i/\sqrt{\beta\ell_i})],\\
 b_i&\le {5m_i\over4\kappa\sqrt{\ell_i\ell_{i+1}}}.
\end{split}                                                            \tag{29}
\]
Take \(b_i\) to be the norm difference of the transfer at \(m_i\) and at zero. There is a stronger bound in §10.1. Products are ordered with increasing indices from left to right.

**Proof.** First insert the factors \(O_i O_i^*\) one by one from left to right between \(h_f\) and \(h_g\). At insertion \(i\) the vector on the left has the form \(A^{-1/2}j\), with \(j\) supported in \(S_{i-1}\) and \(\|A^{-1/2}j\|\le\|f\|\). For the first step use \(df\). The proof of (27) at \(m=0\) used just the dual energy norms of the two sources and their supports. It therefore bounds the error by \(e_i\|f\|\|g\|\) at this step. Regroup adjacent factors into transfers with zero turns. For any \(m\ge1\),
\[
 (I-p(W)^m)A^{-1}
   =B_0^{-1/2}
      \left[\sum_{j=0}^{m-1}p(K)^j\,(4I+K)/4\right] B_0^{-1/2}.          \tag{30}
\]
This follows by telescoping \(1-p(x)=(1-x)(4+x)/4\), with no norm estimate on \(A^{-1}\). Multiplication by the two \(J\)'s gives the bound on \(b_i\). Replace each transfer in turn using contractivity on both sides. This proves (29). For example distances and widths growing geometrically allow a fixed total error by taking summable errors, first in \(e_i\) and then in \(b_i\). There is no independence assumption on successive cuts.

### 10.1. Cost of the omitted terms between distinct cuts

**PROVED.** For tail distance \(d_i\) between \(S_i\) and \(S_{i+1}\), write \(L_0=\sqrt{1+\beta/\kappa}\). Then for \(m=m_i\ge1\),
\[
 b_i\le
  {C m\over\kappa\sqrt{\ell_i\ell_{i+1}}}
    \exp\left[-c\min\left({d_i\over L_0},
                              {d_i^2\over m L_0^2}\right)\right].          \tag{31}
\]
In particular at \(\beta\ge\kappa\) one can allow a count of order \(\kappa d_i^2/\beta\) divided by a logarithm of the reciprocal error, for comparable widths as specified below. A per-step norm bound on the unscaled corner matrix would grow like a power of \(\beta\) at each step and would not give (31).

**Proof.** For readability write \(B'=B_0\). Let \(a\) be a scalar multiplication on the indices, one-Lipschitz in the tail distance and bounded, and \(H\) either \(A\) or \(B'\). The only entries not commuting with \(a\) are bounded off-diagonal multipliers of range at most two and row sums at most \(C_s\beta\). In \(B'\) coordinates write
\[
 D_H(\rho)=B'^{-1/2}e^{\rho a}H e^{-\rho a}B'^{-1/2}
   =D_H(0)+\rho V_H+R_H,\qquad
 \|R_H\|\le C\rho^2\beta/\kappa,\quad V_H^*=-V_H
\]
for \(|\rho|\le1\), by the exponential remainder on each pair. Importantly,
\(\|V_H\|\le C\sqrt{\beta/\kappa}\).
To prove it, apply positivity to \(e^{it a}H e^{-it a}\) in the same coordinates. Its second derivative has norm at most \(C\beta/\kappa\) for **every** real \(t\) by the entry bound. Its value at zero lies between zero and \(4I\). For each unit vector the scalar Taylor upper bound \(4+t\langle iV_H\rangle+C t^2\beta/\kappa\) must therefore be nonnegative on the real line. Minimization proves the assertion since \(iV_H\) is self-adjoint. Complexification here preserves the original real norm.

Use \(\eta=|\rho| L_0\) small. The norm-convergent binomial series defines \(D_{B'}(\rho)^{-1/2}=I-\rho V_{B'}/2+O(\eta^2)\). Put
\[
  K_\rho=I-D_{B'}(\rho)^{-1/2}D_A(\rho)D_{B'}(\rho)^{-1/2}.
\]
Thus \(K_\rho=K+V+O(\eta^2)\), where \(V\) is skew-adjoint of norm at most \(C\eta\), since the first-order product terms are a skew-adjoint term and an anticommutator of a skew-adjoint with a self-adjoint term. The same expansion holds for \(p(K_\rho)=P+V'+O(\eta^2)\), \(P=p(K)\). Moreover
\[
                  \|p(K_\rho)\|\le1+C\eta^2 .
\]
Indeed, for a unit vector \(v\), the first-order cross term in the square is \(2\operatorname{Re}\langle(P-I)v,V'v\rangle\). Because \(-9/16\le P\le I\), \(\|(I-P)v\|^2\le C(1-\|Pv\|^2)\). Young's inequality absorbs the cross term at cost \(C\eta^2\). This is why retaining the signed factor \(p\) with a lower spectral endpoint strictly above \(-1\) helps.

Conjugating the right side of (30) replaces the two outer factors by \(B'^{-1/2}D_{B'}(\rho)^{-1/2}\) on the left and \(D_{B'}(\rho)^{-1/2}B'^{-1/2}\) on the right, and \(K\) by \(K_\rho\) inside. To verify this for a polynomial, expand into alternating factors \(B'^{-1},C\). A conjugated inverse is \(B'^{-1/2}D_{B'}(\rho)^{-1}B'^{-1/2}\), and the intervening multiplier in these coordinates is \(D_{B'}(\rho)-D_A(\rho)\). The inverse identity holds for forms as well, since the weights and their inverses preserve the form domain on a fixed finite lattice. The resulting operator norm is at most \(C m\kappa^{-1}\exp(Cm\rho^2 L_0^2)\).

Take \(a\) distance from \(S_{i+1}\) capped at \(d_i\). Returning to the unweighted form between the two sets gains \(e^{-\rho d_i}\). Choose \(\rho\) a sufficiently small constant times \(\min(L_0^{-1},d_i/(mL_0^2))\). The two source normalizations now prove (31).

**PROVED, example of iteration.** Suppose \(\beta\ge\kappa\), the \(r_i\)'s and \(d_i\)'s are all at least \(R\), and choose \(b\ge1\), \(R\ge b L_0\). Use \(\ell_i=R^2/(\beta b^2)\) and \(m_i=\lfloor R^2/(L_0^2 b)\rfloor\). Then each \(e_i\le\sqrt2 e^{-cb}\), and each \(b_i\le C b e^{-cb}\) by (31), since \(\beta/(\kappa L_0^2)\le1\). Thus \(b\) a sufficiently large group-dependent multiple of \(1+\log(k/\epsilon)\) suffices for error at most \(\epsilon\) in units of the two norms. Formula (29) is valid also at fixed coupling of order one, with (31) in its displayed general form. This is a repeated estimate for the signed transfer on the field. It gives no strict upper bound below one on the norm of that transfer.


## 11. Controls and exact failure points

### 11.1. A neutral photon fails

**PROVED.** Take the noncompact real Maxwell field on a four-torus of period \(D\) in lattice units. Give the potential \(a\) the Gaussian action \(\beta\|\mathrm{curl}\,a\|^2/2\) on the divergence-free subspace with constant modes removed. The elementary force blocks are computed in the original link variables before quotienting. For the gradient of an invariant scalar the derivative is horizontal. Curl uses forward differences and its adjoint backward differences. Adding \(\beta\,\mathrm{grad}\,\mathrm{grad}^*\) to the one-form operator cancels all mixed orientations by commutation of differences. Its remaining field-index potential is \(\beta\) times the positive lattice Laplacian in each orientation. Equivalently on the zero-mean extended link space this specifies the usual elliptic completion, which agrees on horizontal gradients with the quotient generator. Thus \(C=0\). The gauge stabilizer in (13) acts trivially on a tangent vector.

First take the real unit vector \(w\) in orientation 1 proportional to \(\cos(2\pi x_2/D)\), constant along the other axes. Its divergence vanishes and the sole nonvanishing curl difference gives \(\lambda=4\sin^2(\pi/D)\) for \(\mathrm{curl}^*\mathrm{curl}\). Write \(z=\langle w,a\rangle\). This is an invariant linear coordinate even under addition of constant potentials in the sense of being unchanged by that addition. Take the **even** scalar
\(f=z^2-1/(\beta\lambda)\).
In the unit coordinate \(z\) the generator is \(-\partial_z^2+\beta\lambda z\partial_z\), so \(Lf=2\beta\lambda f\), \(df=2zw\). It lies in the band of §1 for large \(D\). Parallel mixed blocks are exactly \(+1\), and all corner blocks have modulus one. Straight geodesics of distinct faces with runs of length one disprove (7) and (8) for increasing \(R\le D/3\) and \(\beta=O(\log D)\). Moreover \(Pw=(1-\lambda/6)w\) so
\[
        {\|P^{D^2}df\|^2\over\|df\|^2}
             =(1-\lambda/6)^{2D^2}\longrightarrow e^{-4\pi^2/3}>0 .
\]
This contradicts the analogue of (10) on the same sequence. The left side of (18) vanishes and its proposed right side would be positive for every fixed \(\kappa>0\) for sufficiently large \(D\). The test is a derivative of a quadratic neutral input, not a charge placed on a line. Compact lattice U(1) at finite coupling has cosine entries and is not identified here with this Gaussian field.

**PROVED, separated probes for (23), (27) and (29).** Use that spatial wave on one time slice, normalized there, writing the result as \(z_t\). The temporal precision is \(\beta(\lambda-\Delta_t)\) by the same curl calculation. If \(2(\cosh\alpha-1)=\lambda\), its normalized covariance at distance \(j\) is
\[
             {e^{-\alpha j}+e^{-\alpha(D-j)}\over 1+e^{-\alpha D}} .
\]
Indeed the numerator solves the homogeneous second-order difference equation away from zero and has positive residual there. Normalization at zero cancels that residual. Center and normalize the squares of \(z_0,z_{\lfloor D/4\rfloor}\) to give \(f,g\). Their correlation is the square of the displayed ratio by expanding the second Gaussian as a multiple of the first plus independent noise. Since \(D\alpha\to 2\pi\), the limiting correlation is strictly positive. The same variables could be obtained from a spatial curl smeared with the corresponding difference wave, since the spatial eigenvalue is positive. In this polarization the block inverse exists at fixed \(D\) and every expression with \(m\ge1\) vanishes identically. Ramps and any fixed number of intervening cuts fit with widths proportional to \(D\). Thus even one required turn makes the left side of (23) zero, and (27) and (29) would fail for an accuracy less than this limiting correlation if the Wilson constants held. Equivalently one can work throughout on the full polarization at this nonzero spatial wave, keeping all temporal modes and the other orientations in the diagonal completion. No choice of a gauge zero-mode inverse affects the vanishing mixed matrix.

### 11.2. Which gapless controls still pass?

**PROVED, a shared light mode.** The following calculation adapts the paired control of 2719 §7.2. Let four real fields have Gaussian precision
\[
       \beta(-\Delta+D^{-2})I+g_0(I-ww^\top),
       \qquad w=(1,1,1,1)/2,\quad g_0>0 .
\]
Here \(-\Delta\) is the positive four-dimensional lattice Laplacian and \(D^{-2}\) only regulates the periodic zero mode. In the direction \(w\) the precision is \(\beta(-\Delta+D^{-2})\). In the other three it is larger by \(g_0\). On one-forms the scalar Gaussian generator acts on every component and the precision is added, by direct differentiation. Splitting the components into four species gives \(B_0\ge3g_0/4\), \(C_{ij}=g_0/4\) for \(i\ne j\), with zero diagonal. For fixed \(g_0\) and \(\beta\ge1\) the range and size bounds needed after (17) hold. Consequently the proofs of (18)–(31) using those operator bounds work on this model with \(\kappa=3g_0/4\). For polynomials all inverse manipulations can even be restricted to a finite degree since the Gaussian generator preserves that filtration. Yet the very same slice calculation on \(w\) has \(\lambda+D^{-2}\) in place of \(\lambda\). In increasing lattice volume the exponential rate at this wave tends to zero as \(\sqrt{4\pi^2+1}/D\). In infinite volume the light dispersion reaches zero. This control passes the turn estimates without the group derivation or the pointwise identity \(C=0\) on flat plaquettes. It shows exactly why the estimate does not imply a gap.

**ARGUED, the other controls.** The sign and tube constructions described in 2732 §§4.9–4.10 are reasons to insist on the full action in (1), (5) and (14). A long-range cell weighting can alter the commutator support and the locality in (24), even if many finite slabs are unchanged. Inhomogeneous weights can leave the matching argument (13) intact while changing the flat cancellation and the ratios in (5). An independent hidden gapless factor leaves all estimates on the Wilson coordinates alone untouched. Mixing sectors can even preserve the uniform diagonal and all the subsequent transfer inequalities as just shown. None of the stress-pair ambiguities in 2744 are excluded by a manipulation of (28). The actual test here is a signed matrix of derivatives of the original action. No robustness claim against every gapless theory is made.

### 11.3. Why powering the full frozen force does not repair the gap

**FAILED, with a positive eigenvalue obstruction.** In the SU(2) torus let the periods be even, and divide the full off-diagonal force derivative by \(6\beta\) as in the parallel sum. Call this self-adjoint matrix \(N\). Take the centre configuration
\[
          U_{x,i}=(-1)^{\sum_{j<i}x_j}.
\]
In each face exactly one of the two parallel pairs changes sign, so every holonomy is \(-1\). Along small variations in a common imaginary colour the action Hessian divided by \(\beta\) is now \(-\mathrm{curl}^*\mathrm{curl}\), by taking the second derivative at the negative centre. The quadratic form is the same in each colour because the real part of two imaginary factors is minus their dot product. The diagonal is \(-6I\). Therefore \(N=(\mathrm{curl}^*\mathrm{curl}-6I)/6\). At momentum \((\pi,\pi,\pi,\pi)\) the forward difference vector has all entries \(-2\), so the curl square on a polarization perpendicular to it is \(16I\). This gives a **positive** eigenvalue \(5/3\), surviving even in \((I+N)/2\) as \(4/3\).

This is an obstruction in the Wilson integral, not just on a set of zero measure. Use the invariant probe \(S\) itself. At the central configuration \(dS=0\), but along the indicated perturbation of amplitude \(s\) it is \(-16\beta s\) times the chosen unit mode plus \(O(s^2)\) in smooth orthonormal coordinates. At each fixed volume, the spectral projection of \(N\) onto values above a threshold strictly between one and \(5/3\) chosen off the finite spectrum is continuous there, by finite matrix spectral calculus. Thus on an open neighbourhood of a sufficiently small nonzero perturbation this projection of \(dS\) is bounded away from zero. The smooth strictly positive density gives the neighbourhood positive probability. The squared norm of \(N^n dS\) grows at least geometrically there. This example concerns an invariant probe without a slow cutoff. It rules out a direct uniform powering estimate for that larger class. It does not disprove a low-band assertion for the full frozen sum. In (8) the analogous unrestricted branching would cost \(18/6\) per step before cancellations between different run data. The changing-field operator in §§7–10 accounts for those interactions by a different calculation.


## 12. Removing the prefactor and the auxiliary slab scale

**PROVED.** There is a stronger result. No \(\ell_i\), no factor \(m\), no size assumption on the derivative of a measurement. For arbitrary equivariant one-form sources \(j,j'\) supported in sets at tail distance \(d\), use the dual norm \(|j|_-=\|A^{-1/2}j\|\). Then
\[
 \boxed{\displaystyle
 \left|\langle j,(I-p(W)^m)A^{-1}j'\rangle\right|
 \le C\exp\left[-c\min\left({d\over L_0},{d^2\over m L_0^2}\right)\right]
                          |j|_-\,|j'|_- ,\qquad m\ge1 .
 }                                                                      \tag{32}
\]
As before \(L_0^2=1+\beta/\kappa\). In particular take \(j=df,\ j'=dg\). The dual norms are exactly the two scalar norms and the identity term is exactly the neutral covariance. In this formula even the **readout** needs no extra inverse localized on a slab. The difference is the finite signed sum (30), so (32) is a bound on a definite part of the original response. The residual \(p(W)^m A^{-1}\) has at least \(m\) signed turns. The sign of the early sum is unrestricted. An estimate by the norms of its separate paths would lose this result.

### 12.1. Energy at the endpoints of a twisted sum

**Proof.** Keep the notation of §10.1. In the \(B'\) coordinates put
\[
 S_0=I-K,\quad S_\rho=I-K_\rho,\quad T=p(K_\rho),\quad
 F_m=\sum_{j=0}^{m-1} T^j(4I+K_\rho)/4 .
\]
Here \(S_0\) denotes an operator only in this proof. Then \(0\le S_0\le4I\),
\(\mathrm{Re}\,S_\rho\ge S_0-C\eta^2 I\),
and \(S_\rho F_m=I-T^m\). The small parameter is still \(\eta=|\rho|L_0\). I first show that
\[
                  \|(I-T)T^m\|\le {C\over m}\exp(Cm\eta^2).              \tag{33}
\]
The first-order perturbations in §10.1 are skew. We need also their diagonal sizes. For \(H=A\) the unitary phase argument there, keeping the constant term instead of bounding it by four, gives
\[
 |\rho\langle v,V_Av\rangle|
      \le C\eta\|v\|\,\|S_0^{1/2}v\| .
\]
In \(S_\rho\) the other linear terms are \(-\rho(V_{B'} S_0+S_0 V_{B'})/2\), with the same bound since \(\|S_0 v\|\le2\|S_0^{1/2}v\|\). Write \(T=I-5S_\rho/4+S_\rho^2/4\). In the square the linear terms each have an \(S_0\) on one side and an \(O(\eta)\) operator on the other. Hence for unit \(v\) and \(s=\langle v,S_0v\rangle\),
\[
 |\langle v,(I-T)v\rangle|\le C(s+\eta^2),\qquad
                   \|Tv\|^2\le 1-cs+C\eta^2.
\]
For the second inequality retain half the dissipative term in the cross-term proof of §10.1, using \(1-p(x)^2\ge (7/16)(1-x)/4\) on \([-3,1]\). It follows that for a sufficiently large constant \(a_1\), the numerical range of \(U=e^{-a_1\eta^2} T\) obeys
\[
                          |1-z|\le C(1-|z|).
\]

Here are details of the elementary complex-variable step. This set lies in the convex hull of 1 and a disk about zero of some radius \(\sigma<1\). Indeed let \(h=1-|z|\). For \(0<h<1/M\) take \(w=1+(z-1)/(Mh)\), so \(|w|^2\le1-2/M+C^2/M^2\), and \(z\) lies on \([w,1]\). For \(h\ge1/M\) use \(|z|\le1-1/M\). Take \(M>C^2+1\) sufficiently large. Enclose this hull by the hull with a slightly larger radius \(\sigma'<1\). On its boundary away from 1 the distance to the smaller hull is at least \(c|1-z|\), by the strict angle between the straight portions and compactness on the rest. Near 1 replace the tip by the exterior circular arc of radius \(1/(m+1)\) centred at 1, retaining the tip inside the contour. The same distance bound holds on the arc by the same angle. Use this for all sufficiently large \(m\). Outside the smaller hull the resolvent is bounded by reciprocal distance, by pairing \(z-U\) against unit vectors and applying the lower bound also to its adjoint for surjectivity. Apply the contour formula to \((1-z)z^m\). This formula for a polynomial follows by expanding the resolvent on a large circle and deforming the contour. The factor \(|1-z|\) cancels the resolvent bound. The short arc has length \(O(1/m)\) with \(|z|^m\le e\), the two straight pieces have \(|z|^m\le\exp(-cm|1-z|)\) by their inward angle, and the remaining arc has radius \(\sigma'\) about zero. Thus \(\|(I-U)U^m\|\le C/m\), enlarging \(C\) for bounded \(m\). Undo the scalar damping and absorb \(1+m\eta^2\) into the exponential to obtain (33).

Since \(I-T=S_\rho(5I-S_\rho)/4\), and \(5I-S_\rho\) has bounded inverse for sufficiently small \(\eta\) by \(S_0\le4I\), (33) bounds \(\|S_\rho T^m\|\) by the same expression up to constants. Using \(\mathrm{Re}\,S_\rho\ge S_0-C\eta^2 I\) on the output of \(T^m\) gives
\[
       \|S_0^{1/2}T^m\|\le C m^{-1/2} e^{Cm\eta^2}.
\]
Also \(\|F_m\|\le C m e^{Cm\eta^2}\) by §10.1 and applying the same real-part bound to \(F_m\), using \(S_\rho F_m=I-T^m\), gives
\[
    \|S_0^{1/2}F_m\|+\|F_m S_0^{1/2}\|\le C\sqrt m\, e^{Cm\eta^2}.
\]
For the second term take adjoints, since \(F_m\) commutes with \(S_\rho\).

The important estimate is the two-sided one. Take \(\tau=1/m+C_1\eta^2\) with \(C_1\) sufficiently large and \(R=(S_\rho+\tau I)^{-1}\). The real part is coercive by \(S_0+(\tau/2)I\) before inversion. Pairing the equation \( (S_\rho+\tau I)y=S_0^{1/2}x\) with \(y\) gives \(\|S_0^{1/2}R S_0^{1/2}\|\le1\) and \(\|R S_0^{1/2}\|\le C/\sqrt\tau\). Use the exact identity
\[
                F_m=R-T^m R+\tau F_m R .
\]
Sandwich by \(S_0^{1/2}\). The three costs are at most 1, \(C e^{Cm\eta^2}/\sqrt{m\tau}\) and \(C\sqrt{m\tau} e^{Cm\eta^2}\), respectively. Thus
\[
 \left\|S_0^{1/2}D_{B'}(\rho)^{-1/2}
      F_m D_{B'}(\rho)^{-1/2} S_0^{1/2}\right\|\le C e^{Cm\eta^2}.       \tag{34}
\]
Indeed the additional factors equal \(I+O(\eta)\), so expanding costs at most \(C(\eta\sqrt m+\eta^2m)e^{Cm\eta^2}\) by the one-sided estimates. This removes the factor \(m\) from §10.1.

Finally write \(B'^{-1/2}j=S_0^{1/2}x\) with \(\|x\|=|j|_-\), and likewise for \(j'\). This follows from \(A=B'^{1/2}S_0 B'^{1/2}\) as forms. At fixed lattice \(B'\le A+\|C\|I\le c_{\rm lattice} A\), hence \(S_0\) is invertible there. No such inverse norm enters the result. Conjugate (30) using the capped distance of §10.1, so both endpoint weights are constants on their respective supports **before** taking the \(B'\) coordinates. Use (34) and optimize \(\rho\) as in (31). This proves (32).

### 12.2. Exact cuts, no smoothing of the receivers

**PROVED.** In the energy coordinates of §10 let \(\mathcal V_S\) be the closed span of \(A^{-1/2}j\) with \(j\) supported on \(S\), and \(\Pi_S\) its orthogonal projection. The orthogonal complement consists of \(A^{1/2}v\) with \(v\) in the form domain and zero on \(S\), by duality and the bounded inverse at fixed lattice. If removing \(S\) separates two supports in the off-diagonal graph of \(A\), this complement splits orthogonally over the resulting components, by locality of the form and stability of its domain under deterministic link masks. The vectors coming from sources on opposite sides therefore have zero mutual inner product on the complement. Inserting \(\Pi_S\) in their pairing is **exact**. This also holds for the closed spans by continuity.

Use any ordered separating cuts \(S_1,\ldots,S_k\) as in §10, now allowing even thin vertex separators, with \(S_0=E,\ S_{k+1}=F\). Write \(d_i\) for the distance of consecutive sets and \(\mathcal P_m=A^{1/2}p(W)^m A^{-1/2}\). Insert the projections successively from left to right, then use (32) on each neighbouring pair. One obtains
\[
 \boxed{\displaystyle
 \left|\langle f,g\rangle-
 \langle h_f,\mathcal P_{m_0}\Pi_{S_1}\mathcal P_{m_1}
         \cdots\Pi_{S_k}\mathcal P_{m_k}h_g\rangle\right|
 \ \le\ C\|f\|\|g\|\sum_{i=0}^k
     e^{-c\min(d_i/L_0,\ d_i^2/(m_i L_0^2))} .
 }                                                                      \tag{35}
\]
A zero count has zero error and the corresponding identity is used. Indeed (32) extends to the closed spans and bounds the norm of \(\Pi_{S_i}(I-\mathcal P_{m_i})\Pi_{S_{i+1}}\). Every other factor contracts. If all separations are at least \(R\ge b L_0\), the common count \(\lfloor R^2/(b L_0^2)\rfloor\) costs at most \(C(k+1)e^{-cb}\). This estimate applies to successively larger distances as well, with \(b_i\) increasing logarithmically in the interval index to make errors summable. It holds for quadratic probes on the original Wilson field at every coupling and for the normalized forecasts of (28). The turn exponent is measured in lattice steps squared divided by \(1+\beta/\kappa\), with no input-dependent length or lower frequency assumption. A free transverse photon has zero residual at positive counts and violates (32) and (35) by §11.1. The shared light mode of §11.2 still passes both estimates, since the proof uses the same bounded off-diagonal range and diagonal gap there.


## 13. Where the calculation stops

**PROVED, cost of persistence.** For nested wall predictions \(f,g\) in §9, apply (35) with total multiplier error \(\epsilon\). Starting at \(h_g\), let \(v_0=h_g,v_1,\ldots,v_n\) be the successive outputs on applying the factors of (35) from right to left. Every factor \(D_j\) is a self-adjoint contraction in these coordinates with spectrum in \([-9/16,1]\). Indeed the map \(A^{1/2}u\mapsto (I-K)^{1/2} B_0^{1/2}u\) is unitary by equality of the norms and invertibility of the two form coordinates at fixed volume. Thus the turn operation in these coordinates is exactly \(p(K)^m\). For each factor
\[
 \|v_{j-1}-v_j\|^2\le(25/7)(\|v_{j-1}\|^2-\|v_j\|^2)
\]
by the scalar ratio \((1-x)/(1+x)\). Since \(\langle h_f,v_n\rangle\ge\|g\|^2-\epsilon\|f\|\|g\|\), one obtains
\[
  \|h_f-v_n\|^2+\frac7{25}\sum_{j=1}^n\|v_{j-1}-v_j\|^2
    \le \|f\|^2-\|g\|^2+2\epsilon\|f\|\|g\| .                              \tag{36}
\]
There is no volume factor. This upper estimate is useful in testing a proposed source of dissipation, even when the scalar inverse on its own is large.

**FAILED.** I tried to supply the reverse payment from (4) and (8). The factors propagated there are multiplications by the off-diagonal force at a common field. In \(W\) the corner also has the gauge summand, the inverse between corners differentiates in the field variables, and the energy vector entering the next turn need not be a scalar low-band gradient. Replacing the inverse by its norm costs order \(\beta/\kappa\) per turn before one uses any belt, and the frozen signed shortcut has the positive eigenvalue in §11.3. Neither (4) nor (19) pays a positive fraction of the right size in (36). In the shared-mode example the length \(m\) in (32) can be reached while the retained part still carries light. The unit eigenvalue of the polynomial at \(K=1\) is the exact remaining endpoint.

**GUESS, first unproved step.** On a fixed physical interval for the receding two-wall prediction, show that an order-one fraction of the input energy is lost by the actual sequence in (36), or by its mismatch with \(h_f\), uniformly at late ages in the ordered limits. Start with just one intermediate cut and counts of order \(1/(\beta a^2)\) at fixed accuracy. A field-specific place to try is the law of the two mixed curvature multipliers on either side of a *single* \(B_0^{-1}\), keeping the derivative cost of the inverse. One needs a bound on a signed, energy-normalized passage. Repeating the frozen walk calculation or improving the exponential in (32) cannot supply it. The scalar pressure of a common light direction in §11.2 must remain a negative control. This is an open research step. The progress claimed here is the finite-field estimate through (35), not this proposed route to a gap.

**Verification and limits.** PROVED denotes a written proof. The real-algebra lemmas in [work/Force.lean](work/Force.lean) cover selected inequalities in (1), (6), §5.2, (11), (13), (25), (31) and §11.3. Lean was unavailable as stated in the brief. The file is unrun, and operator theory, integration, gauge geometry and the continuum question are outside that draft. No kernel check, numerical inference, claim of historical novelty, or independent verification of the earlier jobs. No change to the record or repository. All paper downloads, extracted text and the source inventory are under work/. Some direct preview requests failed. The eight primary preprint PDFs used below were obtained and read at the cited places. No paid resource or account was required.

## 14. A turn excites fast modes of the evolving diagonal

**ARGUED, direction.** The question in §13 was about the two mixed matrices on either side of a single \(B_0^{-1}\). There is a difference between coupling a light combination to a fixed heavy combination and coupling it through the actual corners of the action. For the latter, differentiation on one other link can still see a specified face *after summing all the corners*. It detects appreciable energy at large frequencies of \(B_0\). The frequency here belongs to an operator on forms, with derivatives in all configuration variables. It is distinct from the iteration count, the scalar diffusion spectrum and the physical Hamiltonian. I use the partner-field and defect ideas of §§2–3 with the opposing-link geometry of 2719 §2.2. The forcing and the test below both have **all** orientations available.

**PROVED.** Take round SU(2), the ordinary untilted field, \(\beta\ge1\), and the operators of §§7–8. In §§14–18 write \(B_d=B_0\) for the directional diagonal, \(B_i\) for its single direction \(i\), and
\[
 n^2=\|v\|^2,\quad E=\langle v,B_d v\rangle,\quad Q_A=\langle v,Av\rangle .
\]
These are form energies of an arbitrary equivariant \(v\). Use a fixed finite neighbourhood of each link \(e\). In detail put
\[
 d_p=1-\operatorname{Re}U_p,\quad
 h_e=\sum_{p:\ \text{some side within two link-graph moves of }e}d_p,\qquad
 D(v)=\mathbb E\sum_e h_e |v_e|^2 .
\]
The number of terms in each \(h_e\) is bounded absolutely. The extra margin allows one to read *another* face at an output link. No derivatives are taken on exceptional-set indicators.

There are absolute \(c_*,c>0\), \(C<\infty\) with the following property. Suppose \(1\le M\le c_*\beta\), \(n>0\), and
\[
             E\le M n^2,\qquad M D(v)\le c_* n^2.
\]
For **each** direction \(i\) for which \(\sum_{j\ne i}\|v_j\|^2\ge n^2/2\), put \(F_i=(Cv)_i\) and
\(P_i^b={\bf1}_{[c\beta/M,\,CM\beta]}(B_i)\).
Here \(v_j\) denotes an entire orientation. Then
\[
 \boxed{\quad
 \langle F_i,P_i^b B_i^{-1} F_i\rangle\ \ge c n^2,\qquad
 \|P_i^b B_i^{1/2}v_i\|+\sqrt{Q_A}\ \ge c n .
 \quad}                                                               \tag{37}
\]
The constants can be made common by shrinking \(c\) and enlarging \(C\). At least three directions qualify. The first expression is the sum over both incoming and outgoing orientations, including all their cross terms, with a spectral restriction inside the exact inverse. No independent redraw of the input, output or intermediate field. For the second bound, if the full energy is small, these excitations must occur in the original vector itself. In particular a fixed-dimensional shared light direction with bounded spring and no such excitations is excluded. This still allows a light direction dressed by fast fluctuations.

### 14.1. Coherence within a layer

**Proof.** Normalize \(n=1\), and write \(v_e\) in the frame \(\dot U_e=v_eU_e\). For links \(A,C'\) of the same direction \(j\) on opposite sides of the oriented square
\[
                 P=A\,B'\,(C')^{-1}D^{-1},
\]
use \(x=v_A,\ y_0=\operatorname{Ad}_D v_{C'}\) and \(y=\operatorname{Ad}_{PD}v_{C'}\). The letters here are link variables. In particular \(D\) in a product is a link. Take \(A\) along \(j\) and \(D\) along \(i\ne j\) at the same base. The contribution to the Hessian of the action divided by \(\beta\), when only the \(j\) components vary, is
\[
 H_{pj}=\operatorname{Re}P\,(|x|^2+|y_0|^2)+2\operatorname{Re}(xP y_0).
\]
This follows by differentiating \(-\operatorname{Re}(\exp(tx)P\exp(-t y_0))\) twice. At \(P=1\) this is \(|x-y_0|^2\). In general
\[
 H_{pj}\ge \tfrac12|x-y_0|^2-C d_p(|x|^2+|y_0|^2).
\]
Indeed the term from \(\operatorname{Im}P\) vanishes if \(y_0=x\) and is bounded in modulus by \(2|x|\sqrt{2d_p}|y_0-x|\). The change of the real part costs \(d_p|x-y_0|^2\). Also \(|y-y_0|\le2|P-1||y_0|\). By (14) and nonnegativity of the gauge term,
\[
 \begin{split}
  \sum_{p,j}\mathbb E |x-y|^2 &\le C(E/\beta+D(v)),\\
  \sum_a\|D_a v\|^2 &\le C(E+1+\beta D(v)),\\
  \sum_{i\ne j}\|D_{I_i} v_j\|^2&\le E,\qquad
  \beta\sum_j\|G_j^* v_j\|^2\le E .
 \end{split}                                                         \tag{38}
\]
Here the first sum takes the two choices of parallel pair in every square, and \(D_a\) are the unit link derivatives in §2 acting on frame components. Passing from covariant to component derivatives costs at most \(C\|v\|^2\) and a fixed factor, since there is a frame connection only on the indexed link. For the third bound use the mixed exterior square separately in each diagonal block as in (13). This is where a large derivative of the component on its **own** orientation would give a wrong bound if used in place of a derivative on another orientation.

### 14.2. A face-specific derivative with no sign choice

For each ordered pair \(j\ne i\) at each base take the square above, \(h=D,\ g=B'\), both in direction \(i\). For a unit basis colour \(b\) at \(g\) define
\[
                 m_{pgb}(v)=\beta^{-1}[(D_{g,b} C)v]_h .
\]
The \(C\) inside the derivative is the mixed operator. The gauge summand at a corner uses just its two incident links. The only face containing \(h,g\) is \(p\), and \(C\) has no input in direction \(i\) for this output. Thus the derivative hits exactly the two entries from \(A,C'\). This remains true in the full sum \(F_i\).

**PROVED, pointwise.** As \(b\) varies over the basis,
\[
                \sum_b |m_{pgb}(v)|^2\ \ge\ |x+y|^2 .                  \tag{39}
\]
Indeed inserting \(b\) at \(B'\) inserts \(q=\operatorname{Ad}_A b\) before \(P\). Inserting the two \(j\)-variations then gives \((xq-qy)P\) in the mixed derivative with \(v\) held fixed. At \(D\) the last insertion is right multiplication by minus the test colour. Taking real parts therefore reads the imaginary projection up to an overall sign. Equivalently expand
\(\exp(tx)\exp(sq)P\exp(-t y_0)\exp(-r z)\)
at \(str\) and pair against the unit test \(z\). Before multiplication by \(P\) the imaginary part is \((x+y)\times q\). Choose a unit \(q\) perpendicular to \(x+y\) and in the kernel of the real output **after** multiplication by \(P\). These are at most two linear conditions in dimension three. The norm of the imaginary output there is at least \(|x+y|\), proving (39) by the squared matrix norm summed over an orthonormal basis. This is the tangent calculation of 2719 (21) used on a different operator. The coefficients of \(m\) and their first two derivatives are bounded and involve a bounded number of links per row and rows per link.

Fix the output direction \(i\) and take the array of all these tests for it. By (38), (39) and \(|x+y|^2\ge2|x|^2-|x-y|^2\),
\[
              \|m(v)\|^2\ge 2\sum_{j\ne i}\|v_j\|^2-C(E/\beta+D(v)).
                                                                         \tag{40}
\]
There is exactly one outgoing square of each specified type at each base. A sign cancellation among distinct incident faces cannot change this estimate.

### 14.3. The cost of differentiating a test

For clarity, the next bounds are in the scalar component coordinates. Let \(R=(1+L/\beta)^{-1}\) and \(r=R^2 v\) componentwise. Gauge transformations commute with this operation in the stated frame because their matrices on components are constant in the field. By (38) and \((1-(1+s)^{-2})^2\le 4s\) for \(s\ge0\),
\[
 \|v-r\|^2\le C(E/\beta+\beta^{-1}+D(v)),\quad
 \|r\|\le1,\quad\|D r\|\le\sqrt\beta,\quad
 \|Lr\|\le\beta,\quad\|D Lr\|\le\beta^{3/2}.
\]
Only the test will be smoothed. Define the one-form supported on orientation \(i\)
\[
            z_h=\beta^{-1}\sum_{p:g\text{ opposite }h}\sum_b
                             D_{g,b}^* m_{pgb}(r),                       \tag{41}
\]
where the sum uses the chosen ordered squares with \(h=D\). Adjoints are in the Wilson law. All contracted colour indices rotate orthogonally under gauge transformations, so \(z\) is equivariant. One can also project the test by gauge averaging since the operators and target preserve this subspace. We have
\[
          \|z\|\le C/\sqrt\beta,\quad
          \|B_i^{1/2}z\|\le C,\quad
          \|B_i z\|\le C\sqrt\beta .                                    \tag{42}
\]

**Proof of (42).** Here and below array norms sum the indicated indices. For any array \(w_\alpha\) with one selected derivative \(a(\alpha)\) per entry,
\[
 \sum_\alpha\|D_{a(\alpha)}^*w_\alpha\|^2
 \le\|Dw\|^2+C\beta\|w\|^2 .
\]
In fact the difference of the two squares for a fixed derivative and its adjoint is the expectation of \(D_a^2 S\) against \(|w_\alpha|^2\), by the commutator. This proves the first bound. To detail the last, the commutator \([D_a,L]\) of §2 is \(\sum_b H_{ab}D_b\), with \(H\) supported on neighbouring links, entries and their first derivatives bounded by \(C\beta\). Here \(a,b\) include both link and colour. Integration by parts gives
\[
 \|D^2 r\|^2\le\|L r\|^2+C\beta\|Dr\|^2
\]
by summing \(\langle D_a r,L D_a r\rangle\). For \(w=m(r)\), the scalar product rule gives
\[
 \|w\|\le C,\quad \|Dw\|\le C\sqrt\beta,\quad
 \|Lw\|\le C\beta,\quad \|D Lw\|\le C\beta^{3/2}.
\]
In detail each term is \(a_p r_e\) with \(a_p\) a smooth local matrix. Both \(L a_p\) and \(D L a_p\) are bounded by \(C\beta\) from the bounded incidence and the first three ordinary derivatives of these quaternion polynomials. In \(D L(a_p r_e)\) the cross term uses at most \(D^2 r_e\). Each \(e\) enters boundedly often. Now \(L D_a^*w=D_a^*Lw+[D_a,L]^*w\). The preceding adjoint bound applied to \(Lw\) and to each \(H_{ab}w\) bounds the norm of the resulting array by \(C\beta^{3/2}\). Only a bounded number of terms are gathered into any output component in (41). Hence \(\|Lz\|\le C\sqrt\beta\), and \(\|Dz\|^2=\langle z,Lz\rangle\le C\). In the component frame \(B_i-L\) has first-order part bounded by \(C\|Dz\|\) in norm and zeroth-order part bounded by \(C(1+\beta)\|z\|\). Indeed only the indexed link carries a connection matrix, its drift is bounded by \(6\beta\), and the action Hessian and gauge matrices have bounded incidence. This proves the last bound in (42), and the middle follows by pairing.

### 14.4. The signed pairing and the band

Apply the adjoint in (41) to the actual, unsmoothed output. The exact identity is
\[
 \langle z,F_i\rangle=\langle m(r),m(v)\rangle+
        \beta^{-1}\sum_{p,b}\mathbb E
           \langle m_{pgb}(r),[C D_{g,b}v]_h\rangle .                   \tag{43}
\]
In the second term only components outside direction \(i\) are used. By (17), with \(|1-U_p|=\sqrt{2d_p}\), the absolute value of this term is at most
\[
        C\sqrt{D(r)}\sqrt E
          \le C\left(\sqrt{D(v)}+\|r-v\|\right)\sqrt E .
\]
Indeed a coefficient of \(r\) at \(A,C'\) in the test is at distance at most one from \(h\), and every face read by \(C\) here touches \(h\). Use Cauchy–Schwarz over that bounded list and (38). The crude replacement of \(D(r)\) by \(D(v)+C\|r-v\|^2\) would require \(M^2/\beta\) small. We use the following smoothing choice to avoid even that restriction.

For a real multiplication \(b\) with bounded configuration gradient,
\[
                     \|[b,R^2]\|\le C\|db\|_\infty/\sqrt\beta .
\]
Indeed \([b,R]\) is \(R[L,b]R/\beta\). In the form commutator the terms with a derivative on each argument cancel. Use \(\|dR\|\le\sqrt\beta/2\) and \(\|R\|\le1\), then commute through two factors. Apply separately at each \(e\) with \(b=\sqrt{h_e}\), a Lipschitz norm of a bounded list of \(1-U_p\) divided by \(\sqrt2\). Approximation by \(\sqrt{h_e+\varepsilon}\) gives the same estimate. Thus
\[
                  \sqrt{D(r)}\le\sqrt{D(v)}+C/\sqrt\beta .              \tag{44}
\]
Together (40), (43), (44) imply \(\langle z,F_i\rangle\ge 1/2\) if the absolute \(c_*\) is small enough. In particular the error containing the derivative of the unknown input is \(O(\sqrt{M D(v)}+\sqrt{M/\beta})\). The test did not move a derivative past an event chosen by that input.

For any vector supported on orientation \(i\), \(A\) and \(B_i\) have identical energy there. Also \(\|B_i^{-1/2}F_i\|\le3\sqrt E\) by §8.1. Thus in pairing (43) the two ends of the spectrum of \(B_i\), below \(c\beta/M\) and above \(CM\beta\), together cost at most
\[
 3\sqrt M\left[\sqrt{c\beta/M}\|z\|+(CM\beta)^{-1/2}\|B_i z\|\right].
\]
Choose \(c\) small enough and \(C\) large enough in (37) that this is at most \(1/4\). Now (42) proves the first inequality of (37) by duality. The second follows from \(F_i=B_i v_i-(Av)_i\) as forms and
\(\|B_i^{-1/2}(Av)_i\|\le\sqrt{Q_A}\) by Cauchy–Schwarz for \(A\). All tests above are valid first for smooth \(v\), then on the form domain by continuity, using the stated estimates on \(r\). Alternatively work with the finite sums of smooth eigencomponents and the bounded resolvent product in (41). This completes the proof.

**PROVED, weighted version.** There is a useful refinement without selecting a band. Define
\[
            b(s)=\frac{s}{1+s^2},\qquad
            H(v)=\langle v,B_d\, b(B_d/\beta)v\rangle .
\]
In particular \(0\le B_d b(B_d/\beta)\le\beta I\). By (42),
\(\|b(B_i/\beta)^{-1/2} B_i^{1/2} z\|^2
=\beta\|z\|^2+\beta^{-1}\|B_i z\|^2\le C\).
Consequently (43) gives the two conclusions of (37) also with \(P_i^b\) replaced in the first by \(b(B_i/\beta)\), and in the second by its square root. This bound can be stronger than a plain count above a threshold. A vector entirely at frequencies much larger than \(\beta\) is discounted as well.

## 15. Apply it to the slow response under its own weight

**PROVED, no spectral cutoff on the full operator.** Uniformly for \(1\le M\le c_*\beta\) and all equivariant \(v\),
\[
 \boxed{\displaystyle
  \|v\|^2 \le C\big[ Q_A+H(v)+E/M+M D(v)\big].}                         \tag{45}
\]
One can replace \(H(v)\) by the \(B_d\) energy in the band in (37), or by the first expression in (37) summed over \(i\). Indeed either one of the hypotheses of (37) on \(E,D(v)\) fails, paying directly for the left side, or the assertion follows by squaring (37). Constants are independent of \(M,\beta\) and all periods. Also, choosing \(M\) a sufficiently large constant multiple of a threshold \(s\ge1\), and requiring \(s^2\le c\beta\), gives
\[
 \|v\|^2\le C\left[Q_A+\|{\bf1}_{[s,\infty)}(B_d) B_d^{1/2}v\|^2
                          + s D(v)\right].                             \tag{46}
\]
Use \(E\le s\|v\|^2+\|{\bf1}_{[s,\infty)}(B_d) B_d^{1/2}v\|^2\) and absorb. Neither statement is a small-probability assertion. In particular (45) is valid at zero added mass even if effective localization on rare configurations is severe.

### 15.1. Paying for the defect by following the coefficient in its own direction

**PROVED.** There is a further estimate in the actual Wilson law which removes \(D(v)\) at a useful growing threshold. Use even periods, \(V\) sites, an integer \(\ell\) below all periods, and \(K>0\). Let \(\mathcal B\) mean that some string of \(\ell\) consecutive parallel plaquettes along **any** coordinate direction, including a transverse translation, has total deficit greater than \(K\). Then
\[
 \begin{split}
 \Pr(\mathcal B)&\le 24V (C\beta^{24})^\ell e^{-\beta K},\\
 D(v)&\le C K\left[\|v\|^2/\ell+\ell E/\beta\right]
                                +C\|{\bf1}_{\mathcal B}v\|^2 .
 \end{split}                                                          \tag{47}
\]
The exponent 24 is inessential. Here is the deletion proof from 2719 §5.3 to specify the uniformity used. Divide each face cost among its four incident four-cells, and delete selected cells' shares. If \(Z(S)\) is the integral with these deletions, maximize
\(\log Z(S)-(1-|S|/V)\log Z(\varnothing)\).
Cauchy–Schwarz on the shared tangential links at two opposite parallel site planes bounds this expression by the mean for the two reflected doubles. In fact the cell factors in the two halves involve disjoint remaining links, and reflection preserves the action. Both doubles of a maximizer maximize. From a deleted cell grow a deleted rectangle by reflecting in an end plane, doubling along an axis until a half-period fits, then reflecting a contained half-period to fill it. Repeat over the axes. The empty and full values are both zero, so the maximum is zero. Restricting all links to a ball of radius \(\beta^{-1/2}\) about 1 gives \(Z(\varnothing)^{-1/V}\le C\beta^6\) by the three-dimensional Haar ball bound and \(d_p\le8/\beta\) there. Delete all cells incident to the \(\ell\) specified faces. At most \(4\ell\) deletions bound the exponential moment of \(\beta\) times their total deficit. Markov and counting the strings give the first line. The ball bound follows from the round volume integral with radial element proportional to \(\sin^2 r\,dr\).

For the second line, at fixed configuration put \(a_x=|v_{(x,j)}|\) along a column of \(j\)-links. The difference of two successive lengths is bounded by the corresponding norm of \(G_j^* v_j\) because the intervening adjoint transport is isometric. On every consecutive interval \(I\) of length between \(\ell\) and \(2\ell\),
\[
        \max_I a_x^2\le 2\ell^{-1}\sum_I a_x^2+
                              4\ell\sum_{x,x+1\in I}(a_{x+1}-a_x)^2 .
\]
Telescope from a point of at most average square. Partition each column into such intervals by absorbing the final remainder. Outside \(\mathcal B\) the sum of \(h_e\) on any interval is at most \(C K\) by translating each of the boundedly many neighbouring face offsets along the column. Sum the preceding bound and apply the last inequality of (38). On \(\mathcal B\) use \(h_e\le C\). This proves (47) with the gradient's own choice of where to put its weight. Using only the probability of one atypical plaquette would not suffice.

### 15.2. A growing threshold with no defect remainder on a polynomial window

**PROVED.** Assume \(\log V\le C_0\beta\), shortest period \(>2\beta^{1/3}\), \(e^{-C_0\beta}\le t\le1\). This includes any fixed polynomial window under the logarithmic and fixed-box conventions in 2719 §5.4, by adjusting \(C_0\). Let \(f\) be any bounded centered invariant scalar and
\[
         v=\sqrt t\,d(L+t)^{-1}f,\qquad n^2=M_t(f),\qquad
         E=\Gamma_t^{(4)}+Q_A,\qquad Q_A\le t\|f\|^2 .
\]
For every fixed \(P>0\), at sufficiently large \(\beta\), there are constants independent of the source and lattice such that
\[
 \boxed{\displaystyle
 n^2\le C_{P,C_0}\left[
        t\|f\|^2+ H(v)+\beta^{-1/3} E+
                     e^{-P\beta}\|f\|_\infty\|f\|\right].}               \tag{48}
\]
One can replace \(H(v)\) by the \(B_d\) energy in
\([c_{P,C_0}\beta^{2/3}, C_{P,C_0}\beta^{4/3}]\).
In particular, decreasing \(c_0>0\) depending only on \(P,C_0\),
\[
 \|{\bf1}_{[c_0\beta^{1/3},\infty)}(B_d)B_d^{1/2}v\|^2
       \ge c_0 n^2-C_{P,C_0}
                    (t\|f\|^2+e^{-P\beta}\|f\|_\infty\|f\|).           \tag{49}
\]
This is a lower bound for the fast **directional** part even of a slow **full** response. There is no assertion that a positive part of the scalar signal lies in this window.

**Proof.** Set \(\ell=\lceil\beta^{1/3}\rceil\). Choose \(K\) large depending on \(C_0,P\). By (47) with \(K/2\), the exceptional probability \(p\) is at most \(\exp[-(2P+2C_0+4)\beta]\) for large \(\beta\). A piecewise linear cutoff \(\chi\) of the maximum total string deficit, zero below \(K/2\) and one from \(K\) on, has \(\|d\chi\|_\infty\le C\ell/K\). Put \(\phi=(L+t)^{-1}f\). The maximum principle gives \(\|\phi\|_\infty\le\|f\|_\infty/t\), and spectral calculus gives \(\|L\phi\|\le\|f\|,\ \|d\phi\|\le\|f\|/(2\sqrt t)\). As in 2719 §5.4, integration by parts now gives
\[
 \|{\bf1}_{\mathcal B}v\|^2
 \le t\mathbb E\chi |d\phi|^2
 \le \|f\|_\infty\|f\|\sqrt p\,(1+C\ell/(K\sqrt t)).
\]
For nonsmooth \(f\) use smooth bounded approximation by heat on the group factors and average over gauge transformations. In (45) take \(M=\delta\beta^{1/3}\). By (47) the \(MD\) term costs at most \(C K\delta n^2+C K\delta\beta^{-1/3} E\) plus the exceptional term. Absorb the first term by fixing \(\delta>0\) small depending on \(K\). The same argument gives the asserted band version. To get (49) use it and split \(E\) at \(c_0\beta^{1/3}\), absorbing the part below this value. This also proves (48) integrated against \(dt/t\) on any such window with the corresponding integrated right side, since all constants are uniform. The argument uses the bounded input only for the exponentially small error. An unrestricted \(L^2\) approximation cannot be inserted in (48) with this error unless its cost in the indicated energies is also controlled.

**ARGUED.** An order-one upper bound on the proposed 2719 (44) is still open. Equations (48)–(49) go in a complementary direction. If the directional energy stays bounded relative to the mass, the required response in a band of order \(\beta\) follows from (37) with fixed \(M\), (47) and the same exceptional estimate for nonvanishing mass. If the directional energy is very large, it can pay the bound. The next step is to reach zero added mass without assuming a polynomial window.

## 16. Counting the visits in the unmodified covariance

**PROVED.** One can keep the price of exceptional configurations explicit and bounded even at **zero** added mass. This section and §17 do not require even periods, bounded sources or a clock assumption. Define \(D_M\) to be the diagonal multiplication on link components by \(\min(1,M h_e/\delta_0)\), for a sufficiently small absolute \(\delta_0>0\). For \(1\le M\le c_*\beta\) put
\[
       F=B_d b(B_d/\beta)+(\kappa/4)D_M,\qquad
       X=B_d^{-1/2} F B_d^{-1/2}.
\]
Here \(F\) denotes an operator, unrelated to the input or its support. It is block diagonal in orientation, \(0\le X\le3I/4\). The first part of a marked step therefore weighs a diagonal frequency \(\lambda\) by \((\lambda/\beta)/(1+(\lambda/\beta)^2)\), at most \(1/2\) and small far from \(\beta\). The second part reads actual nearby plaquette deficits. One has, in the form sense,
\[
             \boxed{\quad I\le C(A+F+B_d/M).\quad}                     \tag{50}
\]

**Proof of saturation.** The only change to (45) is needed when \(E\le M\), \(n=1\), \(\langle v,D_M v\rangle\le\varepsilon\), with \(\varepsilon\) a small absolute number. Now \(D(v)\le C\varepsilon+\delta_0/M\), small enough for (38)–(40). In (41) take instead \(r=R^2[{\bf1}_{h_e\le\delta_0/M}v_e]_e\), where the mask is applied **before** smoothing. It changes \(R^2v\) in norm by at most \(\sqrt\varepsilon\), so (40) still gives a positive first term in (43). All bounds on \(r,Lr,D Lr\) used in (42) hold by the input norm bound. The commutator proof of (44) now gives \(\sqrt{D(r)}\le\sqrt{\delta_0/M}+C/\sqrt\beta\). Choose \(\delta_0,\varepsilon,c_*\) small. This proves the same lower bound on (43), with a smaller absolute constant if necessary. The weighted conclusion of §14.4 proves (50). For the complementary cases the last two terms of (50) pay directly. The proof is valid with the **hard** multiplication \({\bf1}_{h_e>\delta_0/M}\) in place of \(D_M\) everywhere in §§16–17. Indeed \(D(v)\le C\varepsilon+\delta_0/M\) still holds. We use that hard version from here on, so a curvature mark can occur only at a specified defect. Neither the location nor the field variable at this reading is frozen through subsequent inverses.

### 16.1. A signed sum with two counts

In \(B_d\) coordinates let \(S=I-K\), \(T=(4I+K)/5=I-S/5\). Thus \(I/5\le T\le I\). Split one step as
\[
             T(z)=\underbrace{(4I+K-X)/5}_{U} +z\underbrace{X/5}_{V_1}.
\]
Both pieces are positive operators and \(U\ge I/20\). At \(z=1\) the original signed solve is unchanged. The marked part is taken from the **diagonal stays** of a lazy sum. In particular it is not an extra transition added to the action. Write
\[
 L_{nk}={1\over5}B_d^{-1/2}\,[z^k]T(z)^n B_d^{-1/2},\qquad 0\le k\le n .
\]
This sums all orders of the indicated factors, preserving their signs. At fixed lattice
\(\sum_{n\ge0}\sum_{k=0}^n L_{nk}=A^{-1}\)
by the geometric sum. The sum over \(k\) is taken first. In general individual words and coefficients are not positive. The indices count steps and marks, not independent trials.

Take positive integers \(J,N\) with \(J\le MN\), and let \(\theta_H(l)\) equal one for \(0\le l\le H\), \(2-l/H\) for \(H<l<2H\) and zero above and at \(2H\). For link supports at tail distance \(d\) and arbitrary equivariant sources, use \(|j|_-=\|A^{-1/2}j\|\). Then
\[
 \boxed{\displaystyle
 \left|\sum_{n,k}\theta_J(n)\theta_N(k)
                        \langle j,L_{nk}j'\rangle\right|
   \le C e^{-c\min(d,\,d^2/(\beta N),\, d/\sqrt\beta)}
                         |j|_-|j'|_- .}                                \tag{51}
\]
The first argument of the minimum is redundant for \(\beta\ge1\). For this display at very large separation relative to the counts, the proof below uses radii depending on the counts and distance. With \(J=\lfloor MN\rfloor\), retaining the complement deletes **every** term with at most \(MN\) steps and at most \(N\) marks, with the displayed taper just beyond the two limits. In fact the deletion includes all \(n\le J,\,k\le N\), with no assumption on the remaining variables. A taper avoids a factor growing with the number of steps. Take \(j=df,j'=dg\) to obtain an absolute error on the original covariance in units of the two norms.

**Interpretation.** For fixed accuracy at distance \(d\gg\sqrt\beta\) one can require either at least order \(d^2/\beta\) marked steps **or** at least order \(M d^2/\beta\) total steps. Thus many more steps can be removed if marks are scarce. A mark of the first kind is a smooth frequency weight, not a sharp spectral projection. A mark of the second kind reads a site on a field with \(h_e>\delta_0/M\). The count has no probability interpretation. Below we also turn the step count into a lower bound on the number of actual \(C\)'s in the retained sum. For \(M\) a small fixed multiple of \(\beta\), the long alternative reaches order \(d^2\) steps. The curvature threshold then lies at order \(1/\beta\) and can be commonplace. The choice \(M\ll\beta\) makes a more selective test.

### 16.2. The twist for the two counts

**Proof of (51).** The generating inverse is
\[
 \mathcal G(w,z)=
 [5B_d-w(4B_d+C-F)-wz F]^{-1}
 =[A+(1-w)Y+(1-wz)F]^{-1},\qquad Y=5B_d-A-F .
\]
Here \(Y\ge B_d/4\) and \(F\ge0\). Its Taylor coefficients are \(L_{nk}\) for \(w^n z^k\). For \(|z|\le1\), \(T(z)\) has norm at most one, by Cauchy–Schwarz for the two positive pieces and \(T\le I\). Thus the series grouped by \(n\) converges uniformly on \(|w|\le r<1,\ |z|\le1\). Each \(n\) contributes a polynomial. At \(w=z=1\) the sum converges at fixed lattice as above by \(S\ge c_{\rm lattice}I\).

Let \(a\) be capped tail distance from the second support, equal to \(d\) at the first. For \(H=A,Y,F\), write \(H_\rho=e^{\rho a}H e^{-\rho a}\). Uniformly in \(M,d,\beta\),
\[
  H_\rho=H+\rho V_H+O_{\rm op}(\beta\rho^2),\qquad
  V_H^*=-V_H,\qquad
  |\langle v,V_Hv\rangle|\le C\sqrt\beta\,\|v\|\sqrt{\langle v,Hv\rangle}
                                                                      \tag{52}
\]
for real \(|\rho|\le c\). For \(A,B_d\) the expansion follows from their bounded off-diagonal entries of finite range. The hard mask in \(F\) commutes with \(a\). For the remaining part put \(Z=B_d/\beta\). It is
\(\beta[I-(I+Z^2)^{-1}]\).
Write the last inverse as the difference of \((Z-i)^{-1}\) and \((Z+i)^{-1}\) divided by \(2i\). Their untwisted norms are at most one and \(Z_\rho-Z\) has norm \(O(|\rho|)\) with second-order remainder \(O(\rho^2)\). The resolvent identity twice proves the expansion. For imaginary \(\rho=it\) the second derivative in \(t\) has norm at most \(C\beta\) on the entire line by unitary conjugation of the second derivative at zero. This applies to \(Y\) by linearity. Positivity of \(e^{ita}H e^{-ita}\) now gives the last inequality by minimizing the quadratic Taylor upper bound as in §10.1. The form domains are unchanged under deterministic link weights at finite volume. In particular no differentiation of a rare event occurs.

Choose \(0<\tau\le1,\ |w|=e^{-\tau/M},\ |z|=e^{-\tau}\). For \(|u|\le1\), \(|1-u|^2\le2\operatorname{Re}(1-u)\). Apply (52) with \(u=w,wz\) to the two corresponding terms of the twisted denominator. The real contribution of the first derivative of \(A\) is zero. For the other terms absorb half the unperturbed real part using Young's inequality and this scalar bound. Thus the real part is at least
\[
 A[v]+\tfrac12\operatorname{Re}(1-w)Y[v]
       +\tfrac12\operatorname{Re}(1-wz)F[v]-C\beta\rho^2\|v\|^2
 \ \ge\ \tfrac12 A[v]+(c\tau-C\beta\rho^2)\|v\|^2 .
\]
We used (50), \(1-e^{-x}\ge x/2\) on \([0,1]\) and \(|wz|\le e^{-\tau}\). This is the use of the interacting field in the estimate. Using just \(B_d\ge\kappa\) here loses the factor \(M\) in the allowed total count. Choose \(\rho=c'\sqrt{\tau/\beta}\). Pair the twisted inverse equation against its solution and apply \(A\)-duality to its two sources. Since the weights are constant on the original supports, one obtains
\[
            |\langle j,\mathcal G(w,z)j'\rangle|
           \le 2 e^{-c'd\sqrt{\tau/\beta}}|j|_-|j'|_- .                \tag{53}
\]

Here is the coefficient step with its cost. On a circle of radius \(e^{-u}\), to extract the tapered Taylor sum through \(H\), integrate against
\[
           \sum_{l\in\mathbb Z}\theta_H(|l|)e^{u|l|}e^{-il\alpha}
\]
with normalized measure in the angle \(\alpha\). Negative indices do not affect the Taylor sum. Its \(L^1\) norm is at most \(C e^{CHu}\) for \(0\le u\le1\). Indeed the sum of the absolute coefficients is at most \(C H e^{2Hu}\). The sum of absolute second differences is bounded by \(C e^{2Hu}(H^{-1}+u+Hu^2)\), by taking differences inside each linear stretch and adding the changes of slope at \(0,\pm H,\pm2H\). Twice summing by parts therefore bounds the kernel by the latter quantity divided by \(|1-e^{i\alpha}|^2\). Integrate the first bound on \(|\alpha|\le1/H\), the second elsewhere, and absorb \(1+Hu+(Hu)^2\) into the exponential. Using two such integrals in (53) costs at most \(C\exp(C N\tau)\) since \(J/M\le N\). Taking
\(\sqrt\tau=c''\min(1,d/(N\sqrt\beta))\)
with sufficiently small \(c''\) gives (51) for \(d>0\). Take the limit \(\tau\downarrow0\) for \(d=0\).

### 16.3. Actual turns and repeated cuts

**PROVED.** Let \(M\ge1,\ J=\lfloor MN\rfloor\). In the complementary sum (weight \(1-\theta_J(n)\theta_N(k)\)) one can further discard **every word** with fewer than \(\gamma n\) actual \(K\)'s for a sufficiently small absolute \(\gamma>0\), at extra cost
\[
                        C e^{-cN}|j|_-|j'|_- .                         \tag{54}
\]
Split the unmarked step into \((4I-X)/5\) and \(K/5\). Split \(X\) in the marked step into its two nonnegative summands. The sum of the bounds for the norms of all the pieces other than \(K/5\) is at most \(4/5+(1/2+1/4)/5=19/20\). The remaining piece costs at most \(3/5\). For the subfamily with at most \(\gamma n\) turns insert a factor \(q\in(0,1)\) per turn and multiply by \(q^{-\gamma n}\). For example choose \(q=1/32,\ \gamma=1/256\). The bound per step \((19/20+3q/5)q^{-\gamma}\) is strictly below one, since \((31/32)^{256}32<1\) by the binomial expansion of \((1+1/31)^{256}\). The complement has \(n>N\), and the two endpoint norms \(\|B_d^{-1/2}j\|\le2|j|_-\) follow from \(A\le4B_d\). Summing proves (54). The remainder is interpreted by summing at fixed \(n\) first, then in increasing \(n\). Unrestricted absolute summation is not asserted.

For any fixed accuracy with \(N\) of order \(d^2/\beta\) and a sufficiently small coefficient, at growing \(d/\sqrt\beta\) the retained terms thus all contain actual direction changes. They either contain more than \(N\) marked steps or more than \(\gamma\lfloor MN\rfloor\) actual turns. This gives a further bound on the part left unestimated by simply forcing many turns. The polynomial \(p\) in (32) and the lazy coordinate used here are different summations of the same inverse. We have not equated their individual coefficients.

For repeated intervals, use the exact separators of §12.2. Between two consecutive energy subspaces replace the identity pairing by the retained pairing just proved, extended by continuity. If the error in (51) plus (54) is \(\varepsilon_i\), its operator norm between these subspaces is at most \(1+\varepsilon_i\). Expand the product by writing each replacement as the original projected pairing plus its error. The difference from the exact product has norm at most
\(\prod_i(1+\varepsilon_i)-1\le\exp(\sum_i\varepsilon_i)-1\).
Thus it is valid at different sizes with summable errors. This argument uses the sharp separator only on link indices. The coefficient functions continue to read the full law. It applies by approximation to any square-integrable invariant probes supported at the specified ends, including (28). No eigenvalue floor of \(L\) uniform in the lattice has been assumed.

## 17. Put each reading between two actual turns

**PROVED.** The marks need not be introduced on diagonal stays as in §16. We can split an existing **pair of consecutive mixed factors** into two positive parts with their actual intervening inverse. There is also a choice which detects variation of the summed signed force in the configuration variables. It distinguishes even a growing constant spring in a control where the spectral reading alone becomes large. Here are the operators and the full estimate.

### 17.1. Read the derivative of the entire incoming force

On output orientation \(i\) define \(\mathcal D_i w\) to be the array \(D_{g,b}w_h\) for the ordered squares and frame components of §14.2. Let \(R=(1+L/\beta)^{-1}\) act separately on each array entry. Define
\[
      J_i=\frac{a_*}{\beta^2}\mathcal D_i^* R^2\mathcal D_i,\qquad
      Z_i=B_i^{1/2}J_i B_i^{1/2},
\]
with a sufficiently small absolute \(a_*>0\). These act in the original Wilson Hilbert space. For any set \(I\) of at least two output orientations, \(J_I,Z_I\) denote their direct sums, zero on the other orientations. This use of \(J_i\) is local to §§17–18. Then
\[
 \begin{split}
 &0\le Z_I\le I_{\rm op}/2,\qquad
   0\le J_I\le B_d^{-1}/2,\qquad \|J_I\|\le C/\beta,\\
 &\boxed{\quad \|v\|^2\le C\left[
     Q_A+\langle Cv,J_I Cv\rangle+\langle v,D_M v\rangle+E/M\right].\quad}
 \end{split}                                                          \tag{55}
\]
Here \(D_M\) is the hard mark of §16 and \(I_{\rm op}\) is the identity. The constants are independent of the choice of two orientations. The new quadratic term is precisely \(a_*\beta^{-2}\sum_{i\in I}\|R\mathcal D_i (Cv)_i\|^2\). The derivative acts on the *whole incoming force including the input*, not just on the plaquette matrix. Without controlling the error in (43) the estimate would not follow.

**Proof.** To verify the first line it suffices to show for an arbitrary array \(u\)
\[
 \|\mathcal D_i^*R u\|\le C\sqrt\beta\|u\|,\qquad
 \|B_i^{1/2}\mathcal D_i^* R u\|\le C\beta\|u\|.
\]
For \(w=Ru\), the scalar spectral formula and the second derivative calculation of §14.3 give \(\|w\|\le\|u\|\), \(\|D w\|\le\sqrt\beta\|u\|\), \(\|D^2 w\|\le C\beta\|u\|\). The first assertion follows from the adjoint-square bound there. For the derivative of \(D_a^*w\), commute \(D_b\) through \(D_a^*\). Their commutator is a same-link derivative with bounded coefficients plus multiplication by \(D_bD_a S\). For fixed \(a\) the latter has only boundedly many nonzero \(b\), each of size \(O(\beta)\). Apply the adjoint-square bound to \(D_b w\) and sum over \(b\) and the array. Thus \(\|D\mathcal D_i^*w\|\le C\beta\|u\|\), using the bounded multiplicity at each \(h\). Now (14) and the bounded row sums of the gauge and Hessian terms give the second assertion. This proves the operator bounds by adjoints and defines the initially formal products by bounded extension. All constructions are equivariant by the orthogonal rotation of contracted bases at each site. Importantly \(J_i\) does **not move the output index** \(h\): the array labels it separately on both sides of \(R^2\).

For the second line use the proof of (50). Under the normalization and smallness conditions there, at least one \(i\in I\) qualifies in (37). For the masked and smoothed test of §16, (43) gives
\[
 c\le\beta^{-1}\langle m(r),\mathcal D_i(Cv)_i\rangle
 \le\beta^{-1}\|R^{-1}m(r)\|\,\|R\mathcal D_i(Cv)_i\| .
\]
The first norm on the right is bounded by §14.3. This proves (55) after restoring the normalization. This argument also works with the spectral choice \(J_i=B_i^{-1}b(B_i/\beta)\), \(Z_i=b(B_i/\beta)\) by §14.4. For that choice the locality used below follows by the resolvent calculation in (52), since \(J_i=\beta(\beta^2+B_i^2)^{-1}\).

**PROVED, local variant.** In fact if the hypotheses of (37) hold, the derivative reading is at least \(c n^2\) for *each qualifying orientation separately*. One can even keep only a prescribed set of ordered test faces in \(\mathcal D_i\) whenever their corresponding input links \(A\) carry at least \(n^2/2\) in total, at most once per link. The positive term in (40) sums just this mass, every error can be estimated by the old global bound, and the derivative of the entire force is still taken. This locates which input has been tested without deleting the other inputs before taking the derivative.

### 17.2. A count with no artificial pair added

Use \(r_0=32,\ D_0=(r_0+1)B_d,\ O=r_0 B_d+C\) and \(T=(r_0 I_{\rm op}+K)/(r_0+1)\) in this section. One pair of lazy turns is
\[
 T^2=(r_0+1)^{-2}(r_0^2 I_{\rm op}+2r_0K+K^2).
\]
Use all four output directions to define the following split. For each orientation take the nonnegative piece \(V_i=K Z_{\{i\}} K/(r_0+1)^2\) **from \(K^2\)**. Take \(V_*=(\kappa/4)B_d^{-1/2}D_M B_d^{-1/2}/(r_0+1)^2\) from the scalar term. Call the rest \(U\). Explicitly, up to the common denominator, the three parts in \(U\) are
\[
 r_0^2 I_{\rm op}-(\kappa/4) B_d^{-1/2}D_M B_d^{-1/2},\qquad
 2r_0K,\qquad K(I_{\rm op}-\textstyle\sum_i Z_{\{i\}})K .
\]
Both \(U\) and every marked piece are positive as operators. Indeed \(T^2\ge (r_0-3)^2 I_{\rm op}/(r_0+1)^2\) and the norm of the sum of marked pieces is at most \(5/(r_0+1)^2\). The sum is \(T^2\le I_{\rm op}\). In the original coordinates the split at the middle of \(C B_d^{-1} C\) is exactly into \(C J_i C\) and the remainder using \(B_d^{-1}-\sum_i J_i\). The unsplit step and its input and output laws are unchanged.

Let \(L_{n,\boldsymbol k}\) be the coefficient of \(\prod_{\alpha}z_\alpha^{k_\alpha}\), \(\alpha=1,2,3,4,*\), in
\[
       D_0^{-1/2}\left(U+\sum_\alpha z_\alpha V_\alpha\right)^n D_0^{-1/2}.
\]
Thus \(n\) counts **pairs of steps**, \(k_i\) a reading inside a pair of actual turns through direction \(i\), and \(k_*\) a curvature defect on a stay. In order of increasing \(n\),
\[
        2\sum_{n,\boldsymbol k} L_{n,\boldsymbol k}
               = A^{-1}+(2D_0-A)^{-1}.                               \tag{56}
\]
In fact \(D_0^{-1/2} O D_0^{-1/2}=T\), and \(2(I_{\rm op}-T^2)^{-1}=(I_{\rm op}-T)^{-1}+(I_{\rm op}+T)^{-1}\). The extra inverse has only an exponentially short effect on distant sources. By (16)'s twist proof with \(2D_0-A\ge A,\ 2D_0-A\ge c I_{\rm op}\) and off-diagonal size \(C\beta\), its pairing is at most \(C e^{-c d/\sqrt\beta}|j|_-|j'|_-\).

**PROVED, main bound.** Let \(J=\lfloor MN\rfloor\) for an integer \(N\ge1\), and use \(\theta\) of §16. For each two-element subset \(I\) of the four orientations put
\[
 t_I=\theta_J(n)\theta_N(k_*)\prod_{i\in I}\theta_N(k_i),
 \qquad \omega(n,\boldsymbol k)=\prod_{|I|=2}(1-t_I).
\]
Then
\[
 \boxed{\displaystyle
 \left|\left\langle j,\left(A^{-1}
    -2\sum_{n,\boldsymbol k}\omega(n,\boldsymbol k)L_{n,\boldsymbol k}
                     \right)j'\right\rangle\right|
 \le C e^{-c\min(d/\sqrt\beta,\ d^2/(\beta N))}|j|_-|j'|_- .}            \tag{57}
\]
There are six factors. Consequently every retained word has at least one of the following properties:
* \(n>J\).
* \(k_*>N\), actual readings of \(h_e>\delta_0/M\).
* At least three different intermediate orientations each have \(k_i>N\) readings of a pair of **actual** mixed force blocks, with the derivative choice of §17.1 or the spectral choice made throughout.

If \(n\le J,\ k_*\le N\) and two orientations both have counts at most \(N\), one factor vanishes exactly. The statement is about the coefficients of a signed pairing. The ordering of the factors in each word always matters.

### 17.3. Two copies of the link-index space, one Wilson field

**Proof of (57).** We cannot assume that the squared step has short-range entries. Its internal inverse is the very one being studied. Introduce a second copy of the **coefficient space only** and keep that inverse as a diagonal solve there. For every selected orientation let
\[
       F_i=CJ_i C/(r_0+1),\qquad F_*=(\kappa/4)D_M/(r_0+1).
\]
Now \(F_\alpha=D_0^{1/2}V_\alpha D_0^{1/2}\). In particular \(\sum F_\alpha\le5B_d/(r_0+1)\). All satisfy (52): for the derivative reading, \(J_i\) commutes with the weight and has norm \(O(1/\beta)\), and \(C\) has norm \(O(\beta)\) and range at most two. The spectral choice uses the two resolvents specified after (55). The uniform imaginary-phase second derivative and positive form give the last bound of (52) in either case.

For \(|w|<1\), \(|z_\alpha|\le1\), take \(\lambda^2=w\) with \(\operatorname{Re}\lambda\ge0\). Consider the matrix of forms
\[
       \mathcal M=
       \begin{pmatrix}
         D_0+w\sum_\alpha(1-z_\alpha)F_\alpha &-\lambda O\\
         -\lambda O&D_0
       \end{pmatrix}.                                                  \tag{58}
\]
Eliminating the lower component gives
\(D_0-w O D_0^{-1} O+w\sum(1-z_\alpha)F_\alpha\).
The upper left block of the inverse is therefore precisely the generating series for the coefficients above, with \(w^n\) for the number of pairs. This follows also by bounded conjugation in the \(D_0\) form coordinates. The norm of the step there is at most one for all these phases by the positive-piece Cauchy–Schwarz argument. The choice of square root does not enter the series.

Select the defect and any set of at least two orientations. Use \(|w|=e^{-\tau/M}\), \(|z_\alpha|=e^{-\tau}\) for selected variables, \(z_\alpha=1\) otherwise, \(0<\tau\le1\). Write \(r=\operatorname{Re}\lambda,\ p=1-r,\ p_\alpha=\operatorname{Re}(1-z_\alpha)\). Before the upper diagonal correction the real part is
\[
       p\,\mathrm{diag}(D_0,D_0)+r\,\mathcal M_0,
   \qquad \mathcal M_0=\begin{pmatrix}D_0&-O\\-O&D_0\end{pmatrix}.
\]
In sum and difference coordinates \(\mathcal M_0\) has blocks \(A,2D_0-A\). In particular the uncorrected real form dominates \(A[x]+A[y]\), a constant times \(\|x-y\|^2\) and the displayed \(p\) term separately. Since
\[
 \operatorname{Re}\big(w(1-z_\alpha)\big)
 \ge p_\alpha/2-|1-w|^2\ \ge p_\alpha/2-8p ,
\]
the loss against \(\sum F_\alpha\) is at most \(40p B_d[x]/(r_0+1)\), less than one quarter of \(pD_0[x]\). The first scalar inequality uses \(|1-z_\alpha|\le\sqrt{2p_\alpha}\), the second \(|1-\lambda^2|\le2|1-\lambda|\). Also \(p\ge c\tau/M,\ p_\alpha\ge c\tau\) on the selected variables. By (55) on \(x\) and \(\|y\|^2\le2\|x\|^2+2\|x-y\|^2\), the real form controls
\[
                A[x]+A[y]+\tau(\|x\|^2+\|y\|^2)
\]
up to an absolute constant, retaining a fixed portion of all the positive terms just used.

Twist both copies by the same weight. For detail, write the uncorrected matrix as \(\lambda\mathcal M_0+(1-\lambda)\mathrm{diag}(D_0,D_0)\). Both real matrices satisfy (52) by finite range and positivity. The first variation of the real part for each is bounded by \(C|\rho|\sqrt\beta\|(x,y)\|\) times its square-root energy times \(|\operatorname{Im}\lambda|\le\sqrt{2p}\). Both energies are bounded by twice the diagonal energy. Hence it is absorbed by a small portion of \(p\,\mathrm{diag}(D_0,D_0)\) plus \(C\beta\rho^2\|(x,y)\|^2\). For the upper correction use \(|w(1-z_\alpha)|\le\sqrt{2p_\alpha}\) and absorb into the retained \(p_\alpha F_\alpha\) in the same way. The second-order errors have the same bound by (52). Taking \(\rho=c'\sqrt{\tau/\beta}\) proves (53) for the upper left inverse in (58). No expansion in the size of the actual corner interactions has occurred.

Expand \(1-\omega\) by inclusion and exclusion. In each nonempty product, the selected orientations are the union of the pairs in it. There are at least two. Each taper can be raised to an integer power from 1 through 6. The kernel bound in §16.2 still holds by the same second-difference computation: on each stretch of length \(H\) the first and second differences of a fixed taper power cost \(C/H,C/H^2\), with boundedly many changes of slope costing \(C/H\). Use the coefficient integrals for the selected variables and \(w\), leaving unselected variables at one. The resulting cost is at most \(C\exp(C N\tau)\) for each of the 63 products. Optimize as in (51), and use (56) with its short-range error. This proves (57).

**PROVED, number of actual turns.** In (57) one can remove from the retained part all words with fewer than \(\gamma n\) individual \(K\)'s, paying an additional \(C e^{-cN}|j|_-|j'|_-\) for a fixed \(\gamma>0\). Indeed count one in \(2r_0 K\) and two in each marked or unmarked \(K\)-pair. The sum of the bounds on pieces with no turn is at most \((r_0^2+1/4)/(r_0+1)^2<1\). Those with one and two turns cost at most \(6r_0/(r_0+1)^2\) and \((9+4\cdot9/2)/(r_0+1)^2\), respectively. Insert a sufficiently small positive \(q<1\) per turn, then take \(\gamma>0\) so small that multiplying the resulting sum by \(q^{-\gamma}\) still gives less than one. Since any retained word has \(n>N\), sum as in (54). Group all other terms at fixed \(n\) as stipulated in (56). In particular the long alternative now requires more than \(\gamma\lfloor MN\rfloor\) genuine turns. The exact-cut product estimate of §16.3 applies without change to (57) and to this version.

## 18. What these bounds exclude, and a harder negative control

### 18.1. The old shared light mode now fails

**PROVED.** Take §11.2 on equal periods \(D\to\infty\), \(\beta=\log D\), allowing \(g_0=g\ge1\) with \(g=o(\beta)\). Use the derivative choice of §17. There are no plaquette defects in this comparison, so the defect channel is zero. One can also take any hard mask which is zero below a fixed positive threshold on the scale \(M h\) with \(h=0\). A constant one-form in the light combination at the lowest spatial wave has energy \(O(\beta/D^2)\), directional energy \(3g/4+O(\beta/D^2)\), and every derivative reading in (55) vanishes. Take \(M=\sqrt{\beta g}\). Then \(M=o(\beta)\), \(E/M\to0\), disproving the analogue of (55). With fixed \(g\) the same field fails even the frequency-only version of (37).

Here is a test of **the entire covariance bound (57)**. It uses centered even quadratics for fixed \(g\) as well as the simpler linear variables for growing springs. On linear sources the gradient is constant in the field and every directional solve and mixed multiplication preserves this space. Thus every \(V_i\) annihilates it in the derivative version, at every word position. Project also to the shared light species, on which \(K\) at each momentum is the scalar \(k=(3g/4)/(b_0+3g/4)\), \(b_0=\beta(\lambda-\Delta_t+D^{-2})\) in the notation of §11.1, acting in time. In particular \(1-T\ge c\beta/(gD^2)\) here for large \(D\). On the normalized linear slice variables of §11.1 in this combination, the retained sum has only \(n>J\). In the \(A\)-dual metric its norm is bounded by
\[
          2\sup T^{2J}\le 2e^{-c J\beta/(gD^2)}.
\]
Indeed \(D_0^{-1/2} A D_0^{-1/2}=1-T\) and the geometric tail is bounded by the indicated supremum after this normalization. Put \(d=\lfloor D/4\rfloor\), \(N=\lfloor d^2/(\beta L_*)\rfloor\), \(J=\lfloor MN\rfloor\) with \(L_*\) a large fixed constant. The retained sum tends to zero since \(M/g\to\infty\), while the slice correlation has a strictly positive limit by §11.2. The proposed error can be made arbitrarily small by increasing \(L_*\) before sending \(D\) to infinity. The discrepancy is at physical distance, independent of the assignment of any finite-lattice inverse at zero momentum.

For the quadratic version take \(g\) fixed and \(M=\sqrt\beta\). Work on the first polynomial degree for the one-form coefficients, with or without the constants. This space is invariant for \(B_d,K\), and \(J_i\) preserves it since a derivative makes a constant and its Gaussian adjoint produces a linear function. There \(C\) is constant with bounded norm and \(\|J_i\|\le C/\beta\) by §17.1, or directly since a first-degree gradient is bounded in norm by the square root of the maximum precision, \(O(\sqrt\beta)\). Thus \(\sum F_i\le C/\beta\) as forms on this space. This smallness relative to \(B_d\) alone would not bound the **number** of marks after summing the inverse. Use instead positivity at the spectral endpoints as follows.

Let \(U,V_i\) be the positive pieces of §17.2, \(V_*=0\), on this degree. With circles \(|w|=|z_i|=1\), write the generating inverse in the original coordinates as
\[
 \mathcal G_p=\left[D_0^{1/2}(I_{\rm op}-wT^2)D_0^{1/2}
                    +w\sum_i(1-z_i) F_i\right]^{-1}.
\]
Its real part **before inversion** dominates \(D_0^{1/2}(I_{\rm op}-T^2)D_0^{1/2}\ge A\) by the positive split. The same is true at \(z_i=1\). At fixed \(D\) these series converge even on the circles by \(\|T^2\|<1\). Since \(A\ge\beta D^{-2}\), the resolvent identity bounds the difference from setting all \(z_i=1\), in the two endpoint energies, by
\[
           C\min\{1,(D^2/\beta^2)\sum_i |1-z_i|\}.
\]
When extracting the removed part \(1-\omega\), the defect taper is identically one. Each selected angular kernel with parameter \(N\) and \(u=0\) is bounded by \(C\min(N,1/(N\alpha^2))\) as in §16.2, also for fixed powers. Its integral in absolute value against \(\min(1,H|\alpha|)\) is at most \(C\sqrt{H/N}\): use \(\min(1,s)\le\sqrt{s}\) and integrate the two pieces. The count kernel at \(J\) has bounded \(L^1\) norm. It follows that the removed sum changes by \(O(\sqrt{L_*/\beta})\) in the endpoint energies when all marks are ignored, with constants for fixed \(g\). The total at \(w=z_i=1\) is unchanged. With marks ignored only \(n>J\) remains. Since \(D_0\le C_g(A+I_{\rm op})\) on this space, \(1-T\ge c_g\beta/D^2\) and the same geometric bound as for linear sources tends to zero. The two centered normalized slice squares still have limiting correlation strictly positive. This proves failure for a neutral even observable as well. The spectral choice of §17 obeys the same bound on \(J_i\). The tests for a pure photon already fail by §11.1, since no mixed turns are available.

### 18.2. A gapless interacting field which pays even the derivative price

**PROVED, negative result.** There is a local continuous-spin example where every output orientation has the force response of (55), **with no defect term and no \(E/M\) term**, yet (57) is compatible with a free massless marginal. This tests the strength of the new bound itself. It has no nonabelian gauge group. In particular this is not a construction of a second Wilson law.

Start with four real \(x_{i,s}\) per lattice site \(s\) and the precision of §11.2 with \(g_0=1\). At each site and ordered \(i\ne j\) take two channels \(a=1,2\). For each channel use two private real variables \(y,z\), in species \(i\), one at \(s\) and one at \(s+e_j\) respectively. They can be implemented with separate outgoing and incoming component slots at each site. Add to the action, once per channel and ordered pair,
\[
   \frac\beta2(y^2+z^2)
       +\epsilon\beta\,\sin y\sin z\, f_a(x_{i,s}-x_{j,s}),
         \qquad f_1(u)=\sin u,\quad f_2(u)=\cos u .                      \tag{59}
\]
Use a fixed sufficiently small \(\epsilon>0\), Euclidean product metric, and the weighted Hodge operator of this law, with \(B_d\) its four species diagonal and \(C=B_d-A\). No gauge addition is needed. The exponent is confining since \(|\sin y\sin z|\le (y^2+z^2)/2\). At each site the light coordinate \(\xi_s=\sum_i x_{i,s}/2\) splits off **exactly** from the remaining integration. Its precision is \(\beta(-\Delta+D^{-2})\). Thus all the positive slice correlations of §11.2, including the quadratic ones, persist. This is a gapless sequence in infinite lattice volume. The coupling (59) really is nonlinear in the fields on which the derivatives below are taken.

Here are details that make this a test of the estimates, beyond just a small example of a nonzero derivative. For a scalar or array \(b\), conditional integration by parts gives
\[
 \beta\,\mathbb E (y^2+z^2)|b|^2
 \le C\|b\|^2+(C/\beta)(\|\partial_y b\|^2+\|\partial_z b\|^2).
                                                                         \tag{60}
\]
Indeed \(y S_y+z S_z\ge(1-\epsilon)\beta(y^2+z^2)\); integrate the radial vector field times \(|b|^2\) and absorb the cross term. All estimates hold first for smooth compactly supported functions and then by the form closure. For an arbitrary one-form \(v\) write its \(x\) entries as \(w\phi+v_\perp\) with \(w=(1,1,1,1)/2\) at each site, and its auxiliary entries as \(v_y\) (including both slots). By (14) in Euclidean variables,
\[
 A[v]\ \ge\ c\big(\|\nabla v\|^2+\|v_\perp\|^2+\beta\|v_y\|^2\big)
                  +\beta D^{-2}\|v_x\|^2 .                             \tag{61}
\]
To see this, the change of the auxiliary Hessian costs \(C\epsilon\beta\|v_y\|^2\). The \(x,x\) error at each channel costs at most \(C\epsilon\beta(y^2+z^2)\) times the squared difference of the two \(x\) entries of the form, and that difference uses only \(v_\perp\). The mixed error is bounded by this same cost plus \(C\epsilon\beta\) times the squared auxiliary entries by Young's inequality. Use (60), summing with bounded incidence, and absorb by taking \(\epsilon\) small independently of \(\beta\ge1\). The remaining spatial Laplacian is nonnegative. The Hessian has norm at most \(C\beta\) and finite index range. A single-species form has \(\|v_\perp\|^2=3\|v_x\|^2/4\), so the same block floor holds with a model-dependent constant. All integrations and operator inversions here may be justified directly: at fixed lattice the weight is bounded above and below by positive multiples of a nonsingular Gaussian, the drift is linear plus a bounded function, and the Hessian is bounded. For the derivative estimates, the integration by parts equalities for the weighted scalar generator on compactly supported tests extend to its operator domain by cutoff and smoothing. Indeed the drift times a radial cutoff derivative on annuli of radii \(R,2R\) is bounded uniformly in \(R\) at fixed lattice, and the remaining derivative errors tend to zero in the tail. Interior smoothing follows from the ordinary Laplacian with smooth lower order coefficients on a compact set.

Use the derivative detector with output the first private slot \(y\) and differentiating variable the other slot \(z\) of that channel. These really are different sites in the same species. Include all such rows for a given \(i\). The proof of the bounds on \(J_i\) in §17.1 applies verbatim with commuting derivatives and the above Hessian bound. For every orientation \(i\), for sufficiently large \(\beta\),
\[
          \|v\|^2\le C_\epsilon\big(A[v]+\langle Cv,J_i Cv\rangle\big).
                                                                         \tag{62}
\]
Here is a proof with uniform constants. Normalize \(\|v\|=1\). It suffices to consider \(A[v]\le\eta\) for a small fixed \(\eta\). Then the residual \(v'=v-w\phi\) has norm \(O(\sqrt\eta)\) and derivative norm \(O(\sqrt\eta)\) by (61). The mixed matrix applied to it satisfies
\(\|Cv'\|\le C\sqrt{\beta\eta}\).
For the \(x\)-to-auxiliary and \(x\)-to-\(x\) entries of the perturbation, bound one sine by the absolute auxiliary variable and the other factors by one, and use (60). For the auxiliary inputs use \(C\beta\|v_y\|\), and the original mixed spring is bounded. Since \(\|J_i\|\le C/\beta\), the residual costs \(O(\sqrt\eta)\) after taking the square root of the reading.

For the pure light part the incoming force at \(y\) is, up to sign,
\(\epsilon\beta\cos y\sin z\, f_a'(x_{i,s}-x_{j,s})\phi_s/2\).
Only the \(x_j\) input is counted because the \(x_i\) input is in the same species as the output. Apply \(\partial_z/\beta\). The term differentiating \(\phi_s\) has array norm \(O(\epsilon\sqrt\eta)\) by (61). The other term is within \(O(\epsilon/\sqrt\beta)\) in array norm of
\(\epsilon f_a'(x_{i,s}-x_{j,s})\phi_s/2\), by (60) and \(|1-\cos y\cos z|\le C(|y|+|z|)\). This last array has norm \(\epsilon\sqrt3\,\|\phi\|/2\), using both channels and all three other species. Its gradient norm is \(O(\epsilon(1+\sqrt\eta))\), so the change on applying \(R\) is at most \(O(\epsilon/\sqrt\beta)\) by scalar spectral calculus. The two errors before smoothing cannot grow. Choosing \(\eta\) sufficiently small at the fixed \(\epsilon\) and then taking \(\beta\) large proves (62).

Consequently the entire two-copy argument of §§17.2–17.3 works in this example with \(D_M=0\), including (57) and the removal of words with few genuine turns. All needed form and finite-range bounds have just been proved for the **derivative** version. No statement about a specific Wilson constant in this comparison is intended.

**FAILED inference.** The local signed response to moving the opposite link can be compulsory in three or even four orientations without mass generation. In (59) the variation caused by changing \(x_j\) is canceled pointwise by changing \(x_i\) in the same way. It remains visible after the diagonal split at every renewal. This is a different obstruction from a constant spring and from a separate spectator added to observables which never read it. Even here one can take the observable to be a single \(x_i\) at the wall, which combines the common coordinate with the interacting variables. For the common observable \(\xi\), the conclusion needs no small-error approximation at all.

## 19. A second price, with no exceptional fields

**ARGUED.** In (59) the common light coefficient can be constant along a column; there is no cost of transporting it in its own species. For Wilson there are two ways to follow a column. The coefficient can vary with the intervening links, or it can disagree with the transported coefficient. Resolving these alternatives over a **variable length** gives a new restriction on the original response, including in the presence of arbitrarily large plaquette defects. The comparison below uses the actual links, without assigning extra degrees of freedom to a line.

### 19.1. An uncertainty bound along the indexed direction

**PROVED.** Write \(T_j v_{(x,j)}\) in the sense
\[
 (T_j v)_{(x,j)}=\operatorname{Ad}_{U_{x,j}}v_{(x+\hat j,j)} .
\]
Take the direct sum \(\mathcal U\) over \(j\), a unitary multiplication and index shift. Define \(W(v)\) to be the sum of \(\|D_h v_e\|^2\) (all colours) for **parallel** \(h,e\) in the same column and different layers. Then \(W(v)\le E\). Indeed the directional form is a sum of matched layer forms with zero cross terms by (14), and the same-layer block of the gauge penalty can be handled by keeping the entire nonnegative directional gauge energy separately. Each matched layer form controls the derivatives of its coefficients on all other layers by (13). Also \(\beta\|(I-\mathcal U)v\|^2=\beta\sum_j\|G_j^*v_j\|^2\le E\) by a shift of the index.

For **every** integer \(2\le l<\) shortest period,
\[
  \boxed{\displaystyle
    \|v\|^2\le C\left\{\frac{W(v)}{l}
           +\left(1+\frac{\beta}{l}\right)\|(I-\mathcal U^l)v\|^2\right\}.}  \tag{63}
\]
This holds also without equivariance. A more local statement uses only \(D_h v_e\) for the \(l-1\) links strictly between the two indices, at the two endpoints. In particular columns which are coherent to squared error \(o(l/\beta)\) for \(l\le\beta\) cost order \(l\) in interlayer derivatives per unit of squared mass. For an exact scalar gradient these are mixed second derivatives of the scalar itself. For the shared free polarization with identity transport the statement fails even on constant-coefficient gradients. Its proof is different from estimating a charged line by integrating its links before choosing the endpoint coefficients.

**Proof.** Fix a starting link \(e\) and let \(e'\) be its translate through \(l\) steps. Denote by \(P_e\) the adjoint transport in \(\mathcal U^l\) from \(e'\) to \(e\). Put \(u_e=P_e v_{e'}\), \(w_e=v_e-u_e\). On the \(l-1\) interior links \(h\), define
\(m_{ehb}=(D_{h,b}P_e)v_{e'}\).
All components of \(v_{e'}\) are held fixed in this definition. The derivative of the product is the bracket with the appropriately rotated unit colour on \(u_e\). Consequently
\[
 \|m\|^2=8(l-1)\|v\|^2,\qquad
        m_{ehb}=D_{h,b}v_e-P_e D_{h,b}v_{e'}-D_{h,b}w_e .
\]
Each pair of component and interior link in the first two terms is counted at most twice. Pair with \(m\), summing before applying the adjoint. The first two terms cost \(C\sqrt l\,\|v\|\sqrt{W(v)}\). For the last, the stronger bound than separate triangle inequalities is
\[
 \sum_e\left\|\sum_{h,b}D_{h,b}^*m_{ehb}\right\|^2
       \le C\{(\beta l+l^2)\|v\|^2+lW(v)\}.                             \tag{64}
\]
Indeed for each \(e\) restrict the weighted exterior form calculation to the interior links conditional on the exterior. Treat the output colour as a spectator, and \(m\) as a one-form in the interior variables. The inner sum is its weighted divergence in a divergence-free invariant frame for Haar. Its norm squared is bounded by the full conditional form. In (14) the conditional Ricci and Hessian have norm at most \(C(1+\beta)\), by the same incidence count, uniformly in the exterior. Component and covariant derivatives differ only by bounded frame coefficients. Differentiating \(m\) on each interior link costs at most a fixed constant times \(|v_{e'}|\) per ordered pair of interior links (unitary transports with at most two bracket insertions), plus the corresponding derivative of \(v_{e'}\) counted \(O(l)\) times. This proves (64). No expansion of an unbounded score against unconditioned probabilities is used.

If \(W(v)\ge c l\|v\|^2\) we are done. Otherwise choose \(c\) small to absorb the first two terms, and use (64) to get \(l\|v\|^2\le C\sqrt{\beta l+l^2}\,\|v\|\|w\|\). Squaring proves (63). The proof works for any compact connected simple Lie group in §7 with \(8\) replaced by the adjoint Casimir lower bound and group-dependent derivative bounds. It requires neither small curvature nor a spectral cutoff.

**PROVED, consequences.** Put
\[
         H_l=\frac{\beta}{l^2}(I-\mathcal U^l)^*(I-\mathcal U^l).
\]
Telescoping the unitary shift gives \(0\le H_l\le B_d\) in forms. For \(2\le l\le\beta\), (63) gives
\[
             I_{\rm op}\le C(B_d/l+lH_l).                              \tag{65}
\]
In particular if \(E\le M n^2\) and \(l\ge C' M\) in this range, then \(\|(I-\mathcal U^l)v\|^2\ge c l n^2/\beta\). For the other end, if \(v\) is any gradient in a scalar band \([0,\Lambda]\), then \(W(v)\le E\le(\Lambda+C\beta)n^2\) by (17)–(18). Thus at every \(l\ge C'(\Lambda+\beta+1)\) below the shortest period the squared discrepancy is at least \(c n^2\), including \(l\) of physical size at logarithmic coupling. The same is true for arbitrary \(v\) with \(Q_A\le\Lambda n^2\). There is no implication of a gap for gauge-invariant scalar measurements just from this loss of longitudinal coherence.

### 19.2. Combine with the signed passage

**PROVED, joint estimate.** In (57) take \(M=l\) an integer between 2 and \(c_*\beta\), below the shortest period. Take \(N\ge l\), \(J=lN,\ H=\lfloor N/l\rfloor\). Alongside the previous marks take
\[
            V_L=\frac{B_d^{-1/2} H_l B_d^{-1/2}}{(r_0+1)^2}
\]
from the scalar stays and reduce \(U\) by this piece. It is a block-diagonal reading of the directional mismatch through \(l\) links. The positive split remains valid by (65)'s upper bound, the reserve at \(r_0=32\), and \(\|\sum V_\alpha\|\le6/(r_0+1)^2\) for the enlarged list. Denote the new coefficients by \(\widehat L_{n,\boldsymbol k}\), where \(k_L\) is included. Use
\[
 \begin{split}
 \widehat\omega={}&1-\theta_J(n)+\theta_J(n)\left(1-\theta_H(k_L)\right)
        \prod_{|I|=2}
         \left(1-\theta_N(k_*)\prod_{i\in I}\theta_N(k_i)\right).
 \end{split}
\]
Then
\[
 \boxed{\displaystyle
 \left|\left\langle j,\left(A^{-1}
    -2\sum_{n,\boldsymbol k}\widehat\omega\,\widehat L_{n,\boldsymbol k}
                         \right)j'\right\rangle\right|
 \le C e^{-c\min(d/\sqrt{\beta l},\,d^2/(\beta N))}|j|_-|j'|_- .}         \tag{66}
\]
For \(n\le lN\) the retained word must now have **both** \(k_L>\lfloor N/l\rfloor\) and the defect or three-orientation requirement of §17.2. A defect cannot exempt a word from the new requirement. At greater lengths the operator still allows an alternative with many more turns, specified below.

**Proof.** In (58) add \(F_L=H_l/(r_0+1)\) with its own variable \(z_L\). This positive operator obeys (52) for \(|\rho|l\le1\). Indeed the two shifts have range \(l\), unit norm and coefficient \(\beta/l^2\), so the second-order bound is \(C\beta\rho^2\), and the unitary phase argument again gives the first-order form bound. For a nonempty product in the expansion of \(1-\widehat\omega\) there are two possibilities. If one of the orientation pairs is selected, the proof of (57) gives the needed positive term. If only the longitudinal taper occurs, set \(|z_L|=e^{-l\tau}\), \(|w|=e^{-\tau/l}\), \(0<\tau\le1/l\). The two positive terms now include \(c\tau(B_d/l+lH_l)\) on the first copy. Use (65). When both kinds are selected use the same longitudinal radius and the previous radii \(e^{-\tau}\) for all other selected variables. The bound \(8p\sum F_\alpha\) in §17.3 is still less than a quarter of \(pD_0\), with 6 replacing 5. All the twist estimates hold with \(\rho=c'\sqrt{\tau/\beta}\), since \(l\le\beta\). The coefficient extraction now costs at most \(C\exp(CN\tau)\), using \(H l\le N\). Take \(\sqrt\tau=c''\min(l^{-1/2},d/(N\sqrt\beta))\). This proves (66).

The few-turn removal of §17.3 works with \(r_0^2+5/4\) in place of \(r_0^2+1/4\). Now a retained word necessarily has \(n>H\), so the additional error is \(C e^{-cH}\). With this removal, each retained word has more than \(\gamma lN\) actual turns or it has the two simultaneous requirements above. A larger \(n\) with too few actual turns is removed by the same rule. The product estimate of §16.3 again holds, and the derivation is uniform in the choice of \(l\) from interval to interval.

**Scale and observable.** Take unit-norm invariant wall probes, \(d\) of order \(a^{-1}\), \(\beta\) of order \(\log(1/a)\), and \(l=\lfloor\sqrt\beta\rfloor\). With \(N=\lfloor d^2/(b\beta)\rfloor\) for fixed sufficiently large \(b\), the error is at most \(C e^{-cb}+o(1)\). Up to fixed factors depending on \(b\), one must retain
* more than \(d^2/\sqrt\beta\) genuine changes of direction, or
* more than \(d^2/\beta^{3/2}\) longitudinal readings, together with either more than \(d^2/\beta\) readings of a deficit sum above \(\delta_0/l\), or more than \(d^2/\beta\) readings **in each of three orientations** inside a consecutive turn pair.

These are lower limits on the words needed in the signed covariance to this accuracy. All large-count terms are retained or tapered according to the formula, including returns, and the same formula determines the error even if all correlations vanish. At a fixed location the probability of a curvature flag here is at most \(C\beta^{24}\exp(-c\beta/l)\) on even periods, by the single-face deletion bound and a union over the fixed neighbourhood. The calculation does not discard such terms in the propagation. At order-one bare coupling (63) still applies for all permitted \(l\); the long-count gain from a growing \(l\) is a statement for growing \(\beta\). No identification of bare and renormalized couplings is used.

### 19.3. The interacting control fails the joint bound

**PROVED.** In (59) use the identity comparison of species slots along their own column. Use the same \(H_l\) with this shift, including the auxiliary slots, and no curvature mark. The common light polarization of unit constant coefficients has \(W=0\) and zero discrepancy, immediately failing (63). More significantly the **error estimate (66) itself fails**, even using a normalized quadratic observable.

Here are the details for the comparison of operators. In (61) keep also the nonnegative spatial-gradient energy \(\beta\|\nabla_{\rm space}v_x\|^2\) of the \(x\)-coefficients from the base precision. No part was used in its proof. Then
\[
                 H_l\le C A,\qquad B_d\le C(A+I_{\rm op}).
\]
For the first, telescope on \(x\), and bound the auxiliary shift cost by \(4\beta\|v_y\|^2/l^2\). For the second apply the upper bounds of the proof of (61) to each species separately, including the \(x\)-diagonal spring and the spatial energy. They cost at most a constant times \(\|\nabla v\|^2+\|v_x\|^2+\beta\|v_y\|^2\) plus the base spatial and regulator energy. This proves the comparison. If needed multiply the longitudinal mark in the comparison by a fixed small constant so that it fits the stays. In fact the estimate \(H_l\le B_d\) follows for \(x\) from the retained spatial energy in every diagonal block, and for the auxiliary part once \(l\) is sufficiently large by the retained \(c\beta\) bound. We only use large \(l\).

With all variables on unit circles the generating inverse of the enlarged pair series is bounded in the two \(A\)-dual endpoint norms by one, exactly as in §18.1. The real part of its denominator dominates \(D_0^{1/2}(I_{\rm op}-T^2)D_0^{1/2}\ge A\), and at fixed lattice the series converges since \(B_d\le C(A+I_{\rm op})\) and \(A\) has a positive bottom by (61). Changing \(z_L\) to one changes the pairing in these units by at most \(C|1-z_L|\) by the resolvent identity and \(F_L\le C A\). In the expression for \(\widehat\omega\) only terms with a factor \(\theta_H(k_L)\) require integrating in that angle. All other angular kernels have bounded \(L^1\) norm. As in §18.1 the change is at most \(C/\sqrt H\). When \(z_L\) is fixed at one in this extraction, evaluation of the longitudinal taper gives its value one at index zero. The entire second term of \(\widehat\omega\) cancels, leaving just \(1-\theta_J(n)\). This particular taper order avoids summing absolute values of long signed words.

Take \(\beta=\log D,\ l=\lfloor\sqrt\beta\rfloor\), \(d=\lfloor D/4\rfloor\), \(N=\lfloor d^2/(b\beta)\rfloor\). The remaining sum has norm at most \(2 e^{-cJ\beta/D^2}\) in the endpoint metric by the geometric bound of §18.1, since \(B_d\le C(A+I_{\rm op})\), \(A\ge c\beta D^{-2}\). Both this and \(C/\sqrt H\) go to zero for each fixed \(b\). But the normalized slice squares of the exactly free common coordinate have strictly positive limiting correlation. The right side of (66) would be at most \(C e^{-cb}+o(1)\) for every fixed \(b\). This contradicts (66) on the comparison model. Thus even the counterexample which meets the complete derivative-pair estimate distinguishes the new calculation from that estimate alone. This is a test of the Wilson mechanism against another law, without asserting any of its group properties for that law.

## 20. An upper bound on a part of the actual covariance, down to zero scalar frequency

**PROVED.** There is a way to avoid both the count of rare visits and the long-count exit for a more specific part of the response. Fix a direction \(j\) and transport every component, in its **tail frame**, from the translated tail \(x+\hat j\) back to \(x\) with the link \(U_{x,j}\), preserving its orientation label. Call this unitary \(\mathcal U_j\). It acts on coefficient fields by multiplication and permutation, without translating the argument of the field. The following also holds for \(\mathcal U\) of §19, where the shift follows each component's own direction. Use \(\mathcal V\) for either unitary. Write \(P\) for the period in the chosen direction, or the shortest period for the direct sum. Eigenphases are taken on the circle with angular distance in radians.

For a centered invariant scalar \(f\) put
\[
          h_f^t=d e^{-tL} L^{-1/2} f,\qquad t=(1+\beta)^{-1}.
\]
The scalar inverse is on the complement of constants. Thus \(h_f^t=e^{-tA}h_f\) and \(\|h_f^t\|\le\|f\|\); even a scalar frequency arbitrarily near zero is included with factor arbitrarily near one in the isometric coordinate \(h_f\). For two arbitrary such inputs,
\[
 \boxed{\displaystyle
 |\langle h_f^t,\mathcal V^r h_g^t\rangle|
       \le C e^{-c|r|/(1+\beta)}\|f\|\|g\|,
                   \qquad 0<|r|<P .}                                  \tag{67}
\]
For any circular arc \(I\) of length \(\sigma\), let \(P_I\) be the spectral projection of \(\mathcal V\) on that arc. Then
\[
 \|P_I h_f^t\|^2\le C(1+\beta)(\sigma+1/P)\|f\|^2.
\]
For sources on link-index sets at tail distance \(d\), this gives
\[
 \boxed{\displaystyle
 \big|\langle f,g\rangle-
      \langle (I_{\rm op}-P_I)h_f^t,(I_{\rm op}-P_I)h_g^t\rangle\big|
 \le C\left[e^{-cd}+(1+\beta)(\sigma+1/P)\right]\|f\|\|g\|.}             \tag{68}
\]
All constants are absolute. There is no requirement on \(\|df\|\), on the volume, on boundedness of the sources or on the mass of a polynomial scalar window. In particular any fixed range of **physical** longitudinal covariant momenta, \(\sigma=O(a)\), on tori of period at least \(c/a\), contributes at most \(O(a(1+\beta))\) in these units. The same holds for any centre of the arc. This is an upper bound on the neutral overlap in that portion of the field. The frequency is that of a covariant shift of the derivative index. It is not energy of physical time translation and it need not be small for a massless composite.

### 20.1. Two inputs allowed to track the same random transport

**Proof.** We give the estimate in the tail frame. In §2 the derivatives \(D\) used for (1) were opposite to the frame of the gradient. For the tail frame use instead right multiplications as differentiating fields at every link, including in the definition of \(D_A\) in that estimate. The commutator proof and constants are unchanged by interchange of the two invariant frames. Write \(B=1+\beta\).

First, conditional on the exterior of one link, let \(O\) be its adjoint transport or its inverse, possibly with fixed orthogonal changes of frame on either side. Multiplication by \(O\) is an isometry on vector fields over this one-link space. With \(L_e\) the conditional scalar generator, for each fixed \(0<\epsilon\le1\),
\[
 \left\|(1+\epsilon L_e/B)^{-1/2} O
                 (1+\epsilon L_e/B)^{-1/2}\right\|
                    \le 1-c_\epsilon/B .                              \tag{69}
\]
**Proof.** For arbitrary \(a,b\) in the one-link form domain, put \(w=a-Ob\), \(m_s=(D_s O)b\). By the adjoint Casimir, \(\sum_s\|m_s\|^2=8\|b\|^2\). The derivative of \(O\) is a bracket on one side in rotated frames. Its first two derivatives are uniformly bounded. Since \(m_s=D_s a-O D_s b-D_s w\), pairing with \(m_s\) and using the adjoint-square bound of §14.3 gives
\[
 8\|b\|^2\le C\|b\|(\|Da\|+\|Db\|)
       +C\|w\|(\sqrt B\|b\|+\|Db\|).
\]
Absorb by Young's inequality and use \(\|a\|\le\|w\|+\|b\|\). Thus
\(\|a\|^2+\|b\|^2\le C(B\|w\|^2+\|Da\|^2+\|Db\|^2)\).
Normalize each input to have unit squared norm plus \(\epsilon/B\) times its derivative square, meaning that the **sum** of those two terms is one for each input. Rotate one input by a constant phase if necessary. Twice the loss in their pairing through \(O\) is exactly \(\|w\|^2+(\epsilon/B)(\|Da\|^2+\|Db\|^2)\). This proves (69), also on complexification. It is uniform over all Wilson staples.

Consider now any fixed path with a set \(S\) of links each visited exactly once, no two sharing a plaquette. Condition on all other links. The selected links are independent in this conditional law, and the transport is an ordered product of one-link matrices and exterior orthogonal matrices. Write
\(\mathcal R_S=\prod_{e\in S}(1+\epsilon L_e/B)^{1/2}\)
in the conditional space, acting componentwise. The norm of
\(\mathcal R_S^{-1}O_{\rm path}\mathcal R_S^{-1}\)
is at most \((1-c_\epsilon/B)^{|S|}\). Indeed each scalar inverse half factor commutes through every *other* matrix and through the other scalar factors. Move each one to its own matrix on both sides, then apply (69) successively. No independence of the two endpoint coefficients from the path is assumed. In particular the endpoint coefficients can depend on every selected link and on each other.

On a straight segment shorter than its period, all \(|r|\) links qualify, because different parallel links in a face have equal longitudinal coordinate. The conditional norm of \(\mathcal R_S u_e\) squared is the sum over \(A\subset S\) of \((\epsilon/B)^{|A|}\) times the conditional square of \(D_A u_e\). This follows by expanding the product form, or by the joint spectral resolution of the separate conditional generators. Integrate and sum over the starting indices. At the other end reindex by the translation, which is a bijection. In either sum, even though each starting index specifies its own \(S\), every subset occurs at most once per component and can be included in \(\mathcal I_k\) of §2. For \(u=h_f^t\) the analytic form of (1) with \(D=B\) and initial norm \(\|f\|\) yields
\[
       \sum_e \mathbb E|\mathcal R_{S(e)}u_e|^2
          \le \sum_{k\ge0}\big[\epsilon(C_0+1)\big]^k\|f\|^2
          \le2\|f\|^2
\]
at \(\epsilon=1/[2(C_0+1)]\). This uses the elementary multiplier bound
\(\|d L^k e^{-tL}L^{-1/2} f\|\le B^k k!\|f\|\).
Cauchy–Schwarz now proves (67). The argument bounds even the sum of the absolute values of the conditionally integrated pairings, taken after integrating the selected links. It also applies directly to gradients in the scalar band \([0,B]\) with no smoothing, in units of the two gradient norms, by (1). It cannot be applied to a path chosen by an endpoint after reading its own selected links.

### 20.2. From a shift to part of a neutral covariance

For \(m\le P\) use the positive trigonometric polynomial
\[
            m^{-1}\left|\sum_{j=0}^{m-1} e^{ij\theta}\right|^2 .
\]
It is at least \(c m\) on \(|\theta|\le1/m\), by taking real parts termwise. Its Fourier coefficients have absolute value at most one. Integrate its translate to the arc centre against the spectral measure of \(h_f^t\). By (67) the result is at most \(C B\|f\|^2\). For \(\sigma\le1\) take \(m=\min(P,\lfloor1/\sigma\rfloor)\), using \(m=P\) at width zero. The larger arcs use the trivial norm bound. This proves the projection estimate. Cauchy–Schwarz and orthogonality therefore control the removed arc in (68).

For completeness the cost of smoothing is exponentially small **between separated sources**. For smooth inputs the omitted term equals
\[
        \int_0^{2/B}\langle df,e^{-s A}dg\rangle\,ds .
\]
Write \(A=D+V\) with \(D\) its diagonal in single link indices. This use of \(D\) is an operator. Then \(D\ge0,\ \|V\|\le C\beta\), with \(V\) of range at most two. The diagonal heat factors preserve link-index support. For \(0<s\le2/B\),
\[
    \|e^{-sD}df\|\le C s^{-1/2}\|f\|.
\]
Indeed test against a unit vector, use \(|\langle df,y\rangle|\le\|f\|\sqrt{A[y]}\), and \(A\le D+C\beta\). In the iterated heat integral with \(k\ge1\) insertions of \(V\), bound the first and last heat intervals \(a,b\) by these two estimates and all interior ones by contraction. The integral over interval lengths with total at most \(2/B\) of \(a^{-1/2}b^{-1/2}\) equals \(\pi(2/B)^k/k!\), by integrating at fixed \(a+b\) first. Terms with \(2k<d\) vanish. The diagonal term vanishes for \(d>0\). The bounded-perturbation expansion follows by iteration of the heat equation with remainder bounded at fixed \(s\) by the exponential series on smooth data. The integrated estimate is thus \(C\sum_{k\ge d/2}(2C)^k/k!\le C' e^{-c d}\) in units of the two norms, by multiplying terms by \(e^k\). For \(d=0\) use contraction. Finally approximate on the given link sets as in (21). This proves (68).

**PROVED, control.** For the transverse Maxwell slice wave of §11.1, use the shift in direction 1, in which the coefficients of the wave are constant. Adjoint transport is identity in the abelian theory. The gradient of either centered slice square has only that polarization and is fixed by this shift. Scalar smoothing and the isometric gradient coordinate preserve it: in the Gaussian law the linear span of the temporal translates of the wave is invariant under the precision, and the generator preserves quadratic polynomials in these coordinates. Thus even the arc consisting just of angle zero removes the entire overlap. For \(P=D,\ \beta=\log D\), (68) would incorrectly force the strictly positive limiting correlation to vanish. The same failure with identity transport occurs for the common mode of (59), by taking that slice wave in the free marginal. No charged source has been inserted into either observable.

### 20.3. No smoothing at all on the walls

**PROVED.** The original wall question permits a stronger result. Use \(\mathcal V=\mathcal U_{\rm time}\), moving **every** coefficient index in the time direction. Suppose the support of the scalar \(f\) uses links with tails on a union of at most \(q\) time slices, with no spacing or separation requirement. Then for the **unaltered** isometric response \(h_f=dL^{-1/2}f=A^{-1/2}df\),
\[
 \boxed{\displaystyle
          \|P_I h_f\|^2\le C(B+q)(\sigma+1/P)\,\|f\|^2 .}               \tag{70}
\]
In particular \(q=2\) works for the receding forecasts, irrespective of the initial insertion, and one can use any coordinate in place of time. This bounds both inputs of the exact covariance with no \(e^{-cd}\) remainder even when the two walls coincide. For a nested forecast \(g\) on further walls of the same type it gives, for example,
\[
 \big|\|g\|^2-\langle (I_{\rm op}-P_I)h_f,(I_{\rm op}-P_I)h_g\rangle\big|
       \le C(B+2)(\sigma+1/P)\|f\|\|g\|.
\]
The inequality is simultaneous over arc centres. The covariant momentum is a fixed operator, not selected by the measured field. This statement costs a number of slices, independent of the number of links on any of them.

**Proof.** The part \(h_f^t\) was estimated in §20.2. We first show that the remainder \(v=(1-e^{-tA})h_f\) has norm at most \(C\|f\|/R_0\) on indices at time distance at least \(R_0\ge1\) from the support slices. Use smooth \(f\) first. By the integral of the scalar exponential,
\[
 v=\pi^{-1/2}\int_0^\infty
   [s^{-1/2}-{\bf1}_{s>t}(s-t)^{-1/2}]e^{-sA}df\,ds
\]
with the second term interpreted as zero before \(t\). We have \(\|e^{-sA}df\|\le C s^{-1/2}\|f\|\) from \(df=A^{1/2}h_f\). Above \(s_0=cR_0/B\), for \(R_0\ge 2/c\), the integral thus costs \(C t/s_0\) by the mean-value theorem. For smaller \(R_0\) use \(\|v\|\le\|f\|\).

Up to \(s_0\) use the same diagonal expansion as §20.2, now with just one source. For \(k\ge1\) the integral over ordered insertion times for the heat kernel, with the source heat interval \(b\) first, costs at most
\[
   (C\beta)^k C\|f\|
   \int_0^s b^{-1/2}(1+\sqrt{B b})\frac{(s-b)^{k-1}}{(k-1)!}\,db
   \le C\|f\|\,s^{-1/2}(1+\sqrt{Bs})\frac{(CBs)^k}{(k-1)!}.
\]
Here the longer-interval diagonal estimate uses \(A\le D+C\beta\). Necessarily \(k\ge R_0/2\). After multiplication by either absolute weight in the integral for \(v\), integration up to \(s_0\) costs at most \(C(1+\sqrt{B s_0})(CBs_0)^k/(k-1)!\) in units of \(\|f\|\), by integrating \(s^{k-1}\) or bounding \(s^{k-1/2}\) by its maximum and integrating \((s-t)^{-1/2}\). With \(c\) small this tail is \(O(e^{-c'R_0})\); insert \(e^k e^{-R_0/2}\) and sum. This proves the asserted localization.

For an arbitrary coefficient vector \(u\) supported on \(p\) time slices,
\(\|P_I u\|^2\le C p(\sigma+1/P)\|u\|^2\).
Indeed from a single slice the translated vectors are mutually orthogonal through shifts \(0,\ldots,P-1\) by disjoint index supports. The trigonometric polynomial proof of §20.2 then costs just the zeroth coefficient. Sum over the \(p\) slices by Cauchy–Schwarz. Decompose \(v\) into the source slices and dyadic annuli of time distances \([2^k,2^{k+1})\). The annulus uses at most \(C q 2^k\) slices and has norm at most \(C2^{-k}\|f\|\). Summing projected norms costs \(C\sqrt{q(\sigma+1/P)}\|f\|\) since \(\sum 2^{-k/2}<\infty\). Add the smoothed part and approximate \(f\) on its own support. This proves (70).

**PROVED, photon comparison in the time direction.** Use the normalized centered square on one slice of §11.1 and the temporal zero Fourier coefficient \(Z\) of that same nonzero spatial polarization, standardized to variance one. The squared correlation of the linear slice variable with \(Z\) is
\[
 \frac{1/\lambda}{\sum_{j=0}^{D-1}1/(\lambda+4\sin^2(\pi j/D))}.
\]
It is bounded below independently of \(D\), since \(\lambda\asymp D^{-2}\) and the sine chord bound makes the denominator at most \(C D^2\sum_{j\ge0}(1+j^2)^{-1}\). The centered normalized squares have correlation equal to this fraction. The response of \((Z^2-1)/\sqrt2\) lies entirely at temporal shift angle zero: it is an eigenfunction of \(L\) and its gradient has constant temporal polarization. By isometry and Cauchy–Schwarz, the projection of the original response onto that angle therefore has norm bounded below. The right side of (70) tends to zero for \(\sigma=0,\ P=D,\ \beta=\log D\). This test also works for (59) with the identity shift in its common light coordinate. The conclusion concerns the exact zero-angle projection as well as arcs containing it.

## 21. A countercheck with transport made from the interacting variables

**PROVED, limit of the method.** The preceding controls with the identity shift do not check whether random transport itself can hide an exactly massless field. Here is an explicit example in which even (66), (67) and (70) hold, with comparison constants. It is important that this test changes what the transport is. This is not a second action on SU(2) links, and it does not satisfy the relation of the Wilson transport to the Wilson gauge symmetry.

Take three independent copies of (59), with the coefficient of the light and heavy spatial difference energy increased from \(\beta\) to \(2\beta\) on the \(x\)'s, leaving regulator \(\beta D^{-2}\) and the other terms unchanged. Spatial difference here includes all four lattice coordinates. Group corresponding component slots of the copies into real triples. For each species \(i\) select one of its three \(j\)'s and channel 1 in (59). At each site \(s\) let \(Y_1,Y_2\) be the first-slot variables \(y\) of this channel in copies one and two there. For the shift on an \(i\)-link rotate each triple by
\[
             O_{s,i}=\mathcal R_1(\delta Y_1)\mathcal R_2(\delta Y_2),
\]
where \(\mathcal R_k\) is rotation about coordinate axis \(k\) and \(\delta>0\) is a small fixed constant. For the shift in a common direction use the corresponding direction's rotations on all species. These variables already occur in the force on the light and heavy combinations before taking their sum. No extra probability factor is attached. The rotations are generally noncommuting. Their sole role is to prescribe the comparison of tangent slots at different sites. By §18.2, each copy retains an exactly free component with gap tending to zero and nonvanishing normalized slice correlations. Indeed the normalized covariance now has \(\lambda+(2D^2)^{-1}\) in the temporal recurrence after dividing the precision by \(2\beta\).

**Why the longitudinal tests pass.** At each link the sum over the two derivatives of the squared length of the derivative of \(O v\), holding \(v\) fixed, is at least \(\delta^2 |v|^2\). At the output the axes are the first axis and the rotation of the second about the first, hence perpendicular. The first two derivatives of \(O\) are bounded. In (63) and (64) use these two private variables instead of the colour derivatives at the interior links. Their derivatives on the endpoint coefficients sum to at most a constant times the full derivative square, which is bounded by \(C B_d[v]\) by (61) on the separate species. The conditional Euclidean adjoint estimate uses the same uniform Hessian bound. Consequently
\(I_{\rm op}\le C_\delta(B_d/l+l H_l)\) for \(2\le l\le\beta\). This is the lower comparison actually used in (66).

For the upper comparison, on \(x\)-slots telescope the one-step shift and use
\[
 \beta\|(I-\mathcal U)v_x\|^2
 \le \tfrac32\beta\|\nabla_{\rm space}v_x\|^2
        +C\delta^2(\|v_x\|^2+\beta^{-1}\|\nabla v_x\|^2),
\]
by \(\|O-I\|\le C\delta(|Y_1|+|Y_2|)\) and (60) on the translated coefficients. A bounded number of slots occurs per site. The first term is covered by the doubled spatial coefficient. The second is covered by the derivative and single-species mass terms in (61) for small enough \(\delta\). On the auxiliary slots use \(4\beta/l^2\) times their squared norm. Thus \(H_l\le B_d\) for all sufficiently large \(l\), in particular the growing choice in §19. The same range and twist bounds hold. The proof of (62) continues to hold after summing over the three copies: the force in one copy uses just its own variables, while the slow coefficient is allowed to depend on all copies, and the estimates there used the full derivative square. The comparison also follows by applying the proof to the three-component array at once. Hence (66) holds with derivative marks, \(D_M=0\), and the stated growing \(l\). In contrast to §19.3, the estimate \(H_l\le C A\) is no longer available: a constant common coefficient already observes the random rotations. The \(x\) amplitudes along a column do not have to rotate in order to propagate as scalars.

**Why the arc removal passes.** The proof of (69) applies with the same two derivatives and the lower bound \(\delta^2|v|^2\). Conditional on all other variables, these pairs at distinct sites of a straight line are independent since no term contains two of the selected \(y\)'s. The mixed derivatives of the scalar generator needed for (1) still obey the same estimates with a different absolute constant. More explicitly take one or both copies as choices of a derivative at each selected site, one derivative per site in each product. Each \(y\) occurs in a single interaction, and the derivative of its force row in another selected \(y\) is identically zero. The action Hessian has entries \(O(\beta)\) and bounded incidence. There are no frame brackets now. Use the proof of (1) on the family of all subsets of the chosen site variables, including both derivative labels in the norm. For a direction-wise sum one may group the four directions separately, a factor of at most four.

For precision about the noncompact version, at fixed lattice the density ratio to the base nonsingular Gaussian is bounded above and below by positive constants since the perturbation is bounded. The scalar form domain embeds compactly in \(L^2\): in diagonal Gaussian coordinates the product Hermite basis has derivative-square weights given by the sums of the coordinate degrees times their positive precisions, tending to infinity off finite sets. The one-variable identity follows by differentiating the Hermite generating exponential and integrating by parts; completeness follows since a function orthogonal to polynomials has zero Gaussian-weighted Laplace transform by its entire power series and hence zero Fourier transform. Form and norm equivalence transfer compactness. On smooth eigenfunctions the commutator induction can be justified at each new order by first observing \(D_A f\in L^2\) from the previous derivative estimate. Its scalar equation has \(L^2\) right side from the commutator and that same estimate. Test it against the function times a squared radial cutoff at radius \(R\), with gradient \(O(1/R)\). Absorb the derivative cross term by half the localized energy and \(O(R^{-2})\|D_A f\|^2\), then let \(R\) grow. This gives the global first derivative in \(L^2\), so one can integrate the original equation against the function by closure. Local smoothness is ordinary interior elliptic regularity. Finite eigenfunction sums now give the same estimates and spectral approximation gives the smoothed version. Thus (67) follows with constants depending on \(\delta\). The proof of (70) uses additionally only bounded off-diagonal couplings of finite range and \(A\ge0\); both hold by (61). It follows that (70) can be true even of the exact common-coordinate square which failed it with the identity shift.

**FAILED inference.** In this example a comparison selected from the fluctuating variables can shift a light response out of every narrow angular interval. The free marginal remains. What is absent is the identity of three roles in Wilson theory: the link in the parallel transport, the variable differentiated to produce the response at that link, and the intervening variable of the elementary face action. Colour randomness and directional derivative costs treated separately have not exploited this identity sufficiently to give a mass estimate.

## 22. The simultaneous translation trial

**PROVED.** The two motions can be tested on exactly the same links. Write \((sU)_{x,i}=U_{x+\hat t,i}\) for one field shift, \(V=\mathcal U_{\rm time}\) for the index transport of §20, and
\[
    (T v)_{x,i}(U)=v_{x+\hat t,i}(s^{-1}U),\qquad
    Y=VT^{-1}.
\]
On scalars use \(T f=f\circ s^{-1}\). These are unitaries, \(T^P=I_{\rm op}\) at period \(P\), and \(T\) intertwines the scalar and derivative actions. It commutes with \(V\) since the temporal link at \(x+\hat t\) in \(s^{-1}U\) is the link at \(x\) in \(U\). On equivariant coefficients there is a pure field description
\[
 \begin{split}
  (Yv)_{x,i}(U)&=v_{x,i}(\Psi U),\\
  (\Psi U)_{x,i}&=U_{x,t}U_{x+\hat t,i}U_{x+\hat i,t}^{-1}.
 \end{split}                                                          \tag{71}
\]
Indeed \(\Psi\) is \(s\) followed by the site gauge change \(g_x=U_{x,t}\). Every temporal link is fixed by \(\Psi\). Given these links, it merely permutes the spatial variables and left and right multiplies by fixed elements, hence preserves the conditional Haar reference. The action is unchanged by the translation and gauge transformation. This is an exact symmetry of the conditional spatial law.

For the smoothed coordinates of §20 there is the uniform inequality
\[
 \left|\langle V^m h_f^t,Y^n h_g^t\rangle\right|
 \le C e^{-c|m-n|/(1+\beta)}\|f\|\|g\|,
                 \qquad 0<|m-n|<P .                                  \tag{72}
\]
In the superscript \(t=1/(1+\beta)\), distinct from the time direction in (71). Apply (67) to \(f,T^{-n}g\) using \(Y^n=V^n T^{-n}\) and \(T L=L T\). This is uniform even if the two translated scalars coincide.

**PROVED, conditional angular version.** Let \(E_J\) be the spectral projection of \(T\) on any subset \(J\) of its finite set of phases. Since it is a finite linear combination of translates, \(E_J h_f^t=h_{E_J f}^t\). Thus
\[
       \|P_I(V) E_J h_f^t\|^2
        \le C B(\sigma+1/P)\|E_J f\|^2 .                              \tag{73}
\]
This applies even to a single Fourier frequency of physical lattice translation. On each such frequency \(Y\) differs from \(V\) by a constant phase; (73) therefore holds for \(P_I(Y)\) too, summing the individual estimates over the orthogonal frequencies. These are Euclidean translations of periodic fields. No Hamiltonian spectral assertion is used.

For the unmodified \(h_f\) with \(q\) support slices, if \(J\) lies in a circular arc of width \(\sigma'\), one has
\[
 \|P_I(V) E_J h_f\|^2
 \le C B(\sigma+1/P)\|E_J f\|^2+
          C q\big(\min(\sigma,\sigma')+1/P\big)\|f\|^2.                \tag{74}
\]
Indeed the high part in §20.3 has exactly the same localization for the two projections because either shift moves the support by one time step, and the projections commute. Use the better of the two bounds on the high part and (73) on the rest. This gives control inside each Euclidean momentum window despite the loss of wall support on projecting.

**FAILED, exact cancellation on the desired line.** Write \(P_x^{(m)}\) for the adjoint of the temporal product starting at \(x\) and running through \(m\) links. For positive \(m=n<P\), the two factors inside the pairing at \(x,i\) are
\[
                P_x^{(m)} v_{x+m\hat t,i}(U),\qquad
                P_x^{(m)} w_{x,i}(s^m U).
\]
Differentiate along any one of those temporal links. With the other factors held fixed, the derivative of the product matrix equals \(J P_x^{(m)}\) with the same skew matrix \(J\) on the two sides. Its entire contribution is
\(\langle J a,b\rangle+\langle a,J b\rangle=0\).
The remaining derivatives hit \(v,w\). In particular this is not just an estimate at a flat field or a first-order approximation: the two transport matrices cancel identically **before** differentiation. The exact unmodified pairing is
\[
              \langle V^m h_f,Y^m h_g\rangle
                     =\langle f,T^{-m}g\rangle .                       \tag{75}
\]
The corresponding smoothed expression inserts \(e^{-2tL}\) in the scalar pairing. There can be no estimate like (72) for arbitrary probes on this line: \(g=T^m f\) gives equality with the entire variance in (75). Even one fixed nonconstant translation-invariant probe, such as the centered total action on a nontrivial finite lattice, gives equality at every \(m\). The latter is nonconstant because a single changed link can change six faces and the density has full support. These falsifiers do not decide late receding-wall contraction. They show that paying separately for the two transports, or differentiating a common transport yet again, cannot prove it. This trial reaches the actual common-link obstruction even when \(m\) grows faster than \(\beta\).

## 23. What is still missing

**FAILED.** Neither the length of the word in (66) nor the momentum in (70) bounds the late neutral prediction itself. In particular, with \(g\) the prediction at the next pair of walls, the remaining overlap of the complements in (70) could still equal \(\|g\|^2\) to leading order. In §21 the narrow interval can be negligible precisely when the common light measurement propagates perfectly well. Counting the individual marked excursions as independent losses, or identifying the angle in (70) with a Hamiltonian energy, would give an incorrect answer on that example.

**GUESS, first unproved step for this route.** Show a strictly positive loss in that remaining overlap relative to \(\|f\|^2\) for the two receding forecasts at a fixed physical separation, uniformly at the required late ages in the ordered limits. The endpoint data matter: the same arbitrary input can occur on both sides of (75). A still untried combination here is to restrict the signed pair readings of (55) to a layer adjacent to a moving boundary, in the law conditional on that boundary, and compare the two sides **before** integrating the boundary. Use only interior derivatives for (43) and keep the variation of the conditional normalization when moving the boundary. The local variant of (55) does not give a lower bound for the amount arriving on those particular input links, and a conditional corner operator need not have the same stabilizer as (13) at a fixed boundary. These are open problems. Neither another common rotation nor an improvement to the off-line exponent in (72) would address them.

**Checks and scope of the continuation.** The additional proofs are §§14–22. The SU(2) normalization, measures, operators and comparisons are in this file. No external theorem about a claimed continuum construction was used. [work/Column.lean](work/Column.lean) is an unrun finite algebra draft, in addition to [work/Force.lean](work/Force.lean). Neither is a kernel check of the analysis. [work/check_column.py](work/check_column.py) used rational arithmetic for direct quaternion slot insertions and separate matrix elimination. The first fixture had norm squared \(45/49\) and failed its setup assertion. With the corrected unit vector the finite diagnostics passed on 768 vector evaluations, 256 squared bounds and 12 matrix cases, including the two-resolvent identity. See [work/check_column.log](work/check_column.log). These are sample checks, not proof steps. No Monte Carlo or floating point was used. The updated record of trials is [TRIED.md](TRIED.md). No changes to the supplied repositories, snapshots or published record.

## 24. A fixed proportion of holes on the original wall

**ARGUED, choice.** The cancellation (75) is pointwise. I now change the set of observations while keeping their law exact. [2752](drafts/push/2752.md) §37.1 obtains a bound for erasing about the square root of the number of patches. The problem with using an independent replacement for each missing patch is that its density relative to the conditional law of all the patches can be enormous. I use signed estimates of the *value of a predictor*, and average a squared error in the original field. One answer has no enlargement of the observed region and a restriction on the predictor. The other answer uses larger surrounding surfaces and has no restriction on the predictor.

### 24.1. Geometry and inputs

**PROVED, finite setup.** Use the ordinary finite Wilson torus of §1, no reports. Let \(F\) be a real centered square-integrable observable beyond a separating set \(\mathcal S\), and put
\[
                   G=E[F\mid\mathcal S],\qquad \Gamma=E G^2 .
\]
For example, take \(\mathcal S\) to be the two spatial-link walls of [2719](drafts/push/2719.md) (30) at age \(s\), and measure the field around the next two walls at age \(s+d\). Require the boxes below to lie strictly in the outer arm, without meeting \(\mathcal S\). Then \(\Gamma=v_s\). The prediction of \(F\) on **any** part of the outer arm equals that of \(G\), by conditioning on \(\mathcal S\) and factorizing the plaquette density. If the data are on the new walls this is also the prediction of \(f_{s+d}\) there. This includes a real, nonzero transverse modulation, and does not require a stress identification. No restriction on the number of observations in a patch.

Use \(L_0\) pairwise disjoint closed four-cubes. Write \(B_i\) for the tangential links on the outer boundary of cube \(i\), \(W\) for the field left after discarding the open interiors, and \(U_i\) for a list of links confined to a smaller concentric cube. Usually \(U_i\) is a three-dimensional wall patch. \(W\) contains \(G\) and all \(B_i\). Conditional on \(W\) the \(U_i\) are independent with laws \(p_i(du_i\mid B_i)\). Indeed a plaquette touching an interior link lies in that closed cube, so the part to be integrated is a separate product with just these boundary parameters. For links not in the interiors one may include any side information \(C=C(W)\) in all observations. This does **not** include a wall collar running right up to \(U_i\) through that same interior.

Write \(\nu_i\) for a fixed reference probability, and suppose
\[
                  p_i(du_i\mid b)\ \ge\ \epsilon\nu_i(du_i)
            \quad(0<\epsilon<1)                                      \tag{76}
\]
for all boundary values. At finite cutoff this is unconditional. For instance take Haar product and \(\epsilon=\exp(-2\beta n)\) if at most \(n\) faces involve interior links, decreasing \(\epsilon\) if needed. Every factor is between \(e^{-2\beta}\) and one, the normalizing integral is at most one, and one can integrate out the unwanted links. All laws on the fixed lists then have bounded positive density ratios on a given lattice.

**CITED, conditional physical version throughout §§24 ff.** Use the shell comparison of [row 2615](record/ym4d-opus56-free/snapshots/unwind-20261224.md) §4.5, definition of \(K(R,R')\), Corollary S1(b) on its sequence or S2(b) with the additional calendar input. For fixed physical radii \(r,r+\tau\) and the volumes and couplings there, one may take \(\epsilon=e^{-K}\) independent of the cutoff, the locations, the volume and \(L_0\), \(K\le C(\eta,\tau)(1+r)^{3+\eta}\), using the common reference in that statement. Allow rounding slack inside the gap. With the actual marginal in place of the common reference one may always use \(e^{-2K}\). This is an imported, conditional estimate, not an independent verification of (I0)–(I8) or the release. Neither the magnitude of \(K\) nor a small running coupling is assumed here. In particular all applications to a fixed positive physical pitch retain this premise.

### 24.2. Estimate a sum of arbitrary functions of at most \(k\) patches each

Let \(\mathcal D_k\) be the closed span in the **actual law** of the functions of \(C,U_A\) for \(|A|\le k\). Here \(U_A=(U_i:i\in A)\). Products are not required, the number of summands is unrestricted and cancellations are allowed. Write \(h\) for the orthogonal projection of \(G\) on this space, \(v=E h^2\). Keep each patch independently with probability \(p\in(0,1]\) and let \(J\) be the set retained. Let \(v_k(J)\) use the same definition but only subsets of \(J\). In particular \(v_k(J)\le E|E[G\mid C,U_J]|^2\) at each fixed \(J\).

**PROVED.** If \(v>0\), then with \(b=(1-p)/(p\epsilon)\)
\[
 \boxed{\quad
       E_J v_k(J)\ \ge\
       \frac{v}{1+\big[(1+b)^k-1\big](1-v/\Gamma)} .
       \quad}                                                        \tag{77}
\]
For \(v=0\) all the smaller projections vanish. In particular the loss is at most \([(1+b)^k-1](\Gamma-v)\), with no fourth moment or product-law norm on the right. This answers the deletion question for all fixed orders, including the intermediate orders between the two special cases in (137)–(139) of 2752. It also allows growing \(k\) when \((1+b)^k(1-v/\Gamma)\to0\). It does not assert that a particular \(k\) recovers the wall.

**Proof.** Write \(M_i h\) for integration of just coordinate \(i\) against \(\nu_i\), \(D_i=1-M_i\), and \(D_A=\prod_{i\in A}D_i\). These are commuting operators, generally not orthogonal in the true norm. For \(\xi_i=1_{\{i\in J\}}\), form the following function of the data that remain:
\[
      R_J h=\prod_i\big[M_i+(\xi_i/p)D_i\big]h .
\]
It uses only \(C,U_J\) and belongs to the corresponding degree space because every factor preserves each of the original coordinate subspaces and integrates out the missing coordinates. Boundedness at fixed lattice follows also from the estimate below. It is unbiased **pointwise in the original input**. Expanding in the centered independent mask variables \(\xi_i/p-1\) gives the exact identity
\[
          E_J\|R_Jh-h\|^2
              =\sum_{A\ne\varnothing}[(1-p)/p]^{|A|}\|D_Ah\|^2.     \tag{78}
\]
For each \(W\) separately use the actual orthogonal averaging \(P_i\) against \(p_i\), and \(Q_i=1-P_i\). On the one-site conditional space, with \(r_i=d\nu_i/dp_i\), one has
\[
       \|D_i u\|^2=\|Q_i u\|^2+|\langle r_i-1,Q_i u\rangle|^2
       \le \|r_i\|^2\,\|Q_i u\|^2\le \epsilon^{-1}\|Q_i u\|^2 .
\]
The equality uses the orthogonality of constants to \(Q_i u\). Use Fubini with the other sites fixed to iterate the inequality, commuting the different coordinates. Decompose \(h=\sum_S h_S^W\) on this product space by applying \(Q_i\) for \(i\in S\) and \(P_i\) elsewhere. All \(S\) of size above \(k\) vanish, first on finite sums and then by squared-norm continuity after integration over \(W\). Since \(\|\prod_{i\in A}Q_i h\|^2=\sum_{S\supset A}\|h_S^W\|^2\) conditionally, the right side of (78) is bounded by
\[
       E_W\sum_{S\ne\varnothing}[(1+b)^{|S|}-1]\|h_S^W\|^2
       \le [(1+b)^k-1]\,E\operatorname{Var}(h\mid W).               \tag{79}
\]
All conditional component norms inside \(E_W\) are at that \(W\). No statistician needs \(W\) to run \(R_J\). Now \(v=E Gh=E[G E(h\mid W)]\), so \(E\operatorname{Var}(h\mid W)\le v-v^2/\Gamma\). In the joint space of field and mask, \(E_{J}E[G R_Jh]=v\). Project \(G\) first for each \(J\), and use Cauchy–Schwarz, \(E_J\|R_Jh\|^2=v+E_J\|R_Jh-h\|^2\), and (79). This proves (77).

**PROVED, fixed number of erasures.** For a uniformly chosen subset of exactly \(m\) deletions with \(m/L_0\le 1-p\), the loss averaged on that slice is bounded by the Bernoulli loss divided by \(\Pr\{\operatorname{Bin}(L_0,1-p)\ge m\}\), by nested projection and the uniform ordering of sites. In particular for \(m\le (1-p)L_0/2\) the divisor is at least \(1-4p/((1-p)L_0)\) by the variance inequality, useful for large \(L_0\). Any prescribed fraction below one works by taking a strictly larger Bernoulli deletion rate. The Bernoulli formula alone controls the full finite range.

## 25. Unrestricted observations and actual conditional surfaces

### 25.1. A repeated inequality including rare neutral signals

**PROVED.** Use the same setting. For any integrable \(G=G(W)\), any convex function \(\Phi\) with finite expectations (vector-valued \(G\) allowed) put
\[
   \mathcal V_\Phi(H)=E\Phi(E[G\mid C,H])-E\Phi(E[G\mid C]).
\]
For \(J\) independent of the field, keeping each site with probability \(q=1-\epsilon\),
\[
 \boxed{\quad
             \mathcal V_\Phi(U_{[L_0]})\ \le\
                    E_J\,\mathcal V_\Phi(B_J).
       \quad}                                                       \tag{80}
\]
The retained data on the right are **only the boundary links of the retained larger cubes** and the same \(C\). In particular their law at each fixed \(J\) is the ordinary Wilson marginal. There is no likelihood factor exponential in \(L_0\) and no extra observation of the other \(B_i\). The same result holds for absolute values and posterior tail tests such as \(\Phi(x)=(x-u)_+\). It is uniform over arbitrary changes of probability on \(W\) that leave the interior specification unchanged.

**Proof.** Sample \(W\) by its true law. Given the independent mask, draw \(U_i\) independently from \(\nu_i\) if omitted and from \((p_i(\cdot\mid B_i)-\epsilon\nu_i)/q\) if kept. This generates the exact joint marginal of \((W,U)\) after averaging the mask. The conditional expectation of \(G\) given \(C,J,B_J,U\) is \(E[G\mid C,J,B_J]\), since the revealed surfaces supply every parameter of this last draw. Condition again on \(C,U\) and use Jensen. Subtracting the common baseline gives (80). In this construction \(U_J\) conditional on the mask would have the residual laws. Replacing \(B_J\) by ordinary \(U_J\) in (80) on that basis would be invalid.

For the quadratic case the nonnegative difference in (80) is exactly
\[
 E\,\left|E[G\mid C,J,B_J]-E[G\mid C,U]\right|^2                   \tag{81}
\]
in this coupling. In particular the projection on the retained surfaces already tracks the original signed prediction when it is slow and well observed. There is also a restricted version
\[
                    v_k(U)\le E_J v_k(B_J),                         \tag{82}
\]
where \(v_k\) includes \(C\) as in §24. Indeed the conditional expectation of \(h(C,U)\) given \(C,J,B_J\) belongs at each mask to the corresponding span for \(B_J\). This holds on individual terms by the independent draw, hence by closure. Its squared norm averaged over \(J\) is at most \(v_k(U)\), and its pairing with \(G\) remains \(v_k(U)\). Project and use Cauchy–Schwarz as before.

**PROVED, iteration.** Around each site take radii \(r_0<\cdots<r_n\) with the largest closed cubes disjoint, \(G,C\) outside. If the successive shell bounds are \(\epsilon_j\), replace \(q\) by \(\prod_{j=1}^n(1-\epsilon_j)\) and the boundaries by the last boundaries in (80) and (82). Indeed a retained set at any step is a fixed set for the next application, and the masks may be sampled independently. More generally, group the surviving cubes inside disjoint, buffered parent cubes. Observe only parents with a surviving child and apply (80) to the whole list in each such parent. A parent with children of independent survival probabilities \(z_i\) survives with probability
\[
                        q_{\rm parent}\left(1-\prod_i(1-z_i)\right). \tag{83}
\]
For a deterministic nested family with disjoint subtrees the choices in different subtrees are independent. This is a bound on the original prediction at **every** depth, including after a change of the number of spatial boxes. If there is no other observation, the probability of at least one surviving root times \(E\Phi(G)-\Phi(EG)\) is an upper bound. The proof needs genuine buffers between the grouped data and the next surface. It does not produce any free deletion of links in the corridors. At large physical radii the available lower bound on \(\epsilon_j\) can be exponentially small. With several children in each parent (83) can stay close to one indefinitely.

**PROVED, a sharper quadratic version.** If the log cross ratios of the shell kernels are bounded by \(K_i\), (80) for \(\Phi(x)=x^2\) holds with independent retention probabilities \(\rho_i^2=\tanh^2(K_i/4)\). This version takes all orders. To see it, first give \(B_i\) an arbitrary prior. For two possible \(B_i\)'s the likelihood ratio of the laws of \(U_i\) has max/min at most \(e^{K_i}\), by integrating the shell cross-product inequality over both inner surfaces including the draws of the patch. For the reverse channel the same bound holds, since the prior and the two normalizers cancel. A mean-one density in \([a,b]\) has total variation distance from one at most \((1-a)(b-1)/(b-a)\), by the chord bound on the positive part. With \(b/a\le e^{K_i}\) this is at most \(\rho_i\), by first increasing \(b\) to \(ae^{K_i}\) and using \(a e^{K_i}+1/a\ge2e^{K_i/2}\). The constant-density case gives zero.

The two conditional averages in succession therefore contract the essential oscillation of any bounded function by \(\rho_i^2\), since the difference of two probability averages is bounded by total variation times oscillation. Their product on the prior space is a positive self-adjoint operator \(T\). For bounded centered \(u\), \(\langle u,T^n u\rangle\le\|u\|_1\rho_i^{2n}\operatorname{osc}(u)\). By the spectral theorem on the cyclic space of \(u\) the spectral mass above \(\rho_i^2\) must vanish. Thus \(\langle u,Tu\rangle\le\rho_i^2\|u\|^2\), and truncation proves it in \(L^2\). For one site condition on all other selected observations, including \(C\). The remaining channel from \(B_i\) to \(U_i\) is unchanged by this conditioning. The increase of the squared prediction norm from adding \(U_i\) is at most \(\rho_i^2\) times the increase from adding \(B_i\), by applying the preceding result to the conditional prediction given \(B_i\) minus its conditional mean. This replaces the observation by the independent choice of adding \(B_i\) or adding nothing. Iterate in any order, **recomputing the posterior at each replacement**. This proves the claim without ever taking a product of bounds on the priors.

### 25.2. Where an enlargement can be paid for

**PROVED.** Suppose the initial observations already are closed cubical boundaries at radius \(r\), or the entire closed cubes there. Write \(v(r,J)=E|E[G\mid C,B_J(r)]|^2\), \(v(r)=v(r,[L_0])\). The entire cube gives the same prediction by factorization. For \(r<r'\), (80) gives
\[
   0\le v(r')-E_J v(r',J)\le v(r')-v(r).                            \tag{84}
\]
For an **inner ordinary wall patch** one may replace the last \(v(r)\) by its squared prediction norm at that patch list. In both cases if the inner observations account for \(1-\delta\) of \(\Gamma\), the loss from deleting a fixed positive fraction in the larger list is at most \(\delta\Gamma\). This conclusion needs no degree or moment bound. If there are \(n\) consecutive enlargements with common retention \(q<1\) (use the worst one by monotonicity), then the sum of the losses **at unchanged radii on each left side** is at most \(v(r_n)-v(r_0)\). Thus the average loss at those radii is at most \(\Gamma/n\). These are spherical in the maximum norm, not flat wall observations. Subdividing a fixed interval into ever thinner shells can drive \(q\) up to one.

### 25.3. A neutral failure for light with the original marginal law

**PROVED.** Even a single nontrivial Gaussian channel contradicts (80) for absolute value and every \(q<1\), with no reweighting. Take \(C\) trivial, one patch and standardized jointly Gaussian real linear readings \(X\) in the patch and \(Z\) in the exterior with correlation \(c\ne0\). They can be magnetic field readings, so no gauge-variant variable need be observed. Set \(A_m=\{|Z|\ge m\}\), \(u_m=\Pr(A_m)\) and \(G_m=1_{A_m}-u_m\). Test with \(D_m=\{|X|\ge |c|m/2\}\). This is even in each field. Since \(X=cZ+\sqrt{1-c^2}N\) for independent standard normal \(N\) when \(|c|<1\), we have \(\Pr(D_m\mid A_m)\to1\), while \(\Pr(D_m)\to0\). For perfect correlation the same conclusion is immediate. Thus
\[
  \frac{E|E[G_m\mid U]|}{E|G_m|}
   \ \ge\ \frac{\Pr(D_m\mid A_m)-\Pr(D_m)}{1-u_m}
   \ \longrightarrow\ 1.                                            \tag{85}
\]
Indeed the dual test is \(2\,1_{D_m}-1\), and \(E|G_m|=2u_m(1-u_m)\). The right side of (80) divided by \(E|G_m|\) is at most \(q\). In particular arbitrarily small nonzero correlations suffice. A finite number of patches similarly gives the strict bound \(1-(1-q)^{L_0}\). This is an estimate on rare neutral disturbances in the physical law. It is not a quadratic spectral gap or a test requiring a chosen pole to have a particular residue.

For an explicit field pair use the periodic noncompact Maxwell lattice in a transverse Gaussian gauge with zero modes removed, with action proportional to the sum of squared curls. Use the spatial \(12\) curl at one point and the same component at the same spatial point a positive time away, outside the cube. At spatial momentum \(\mathbf k\) its temporal covariance is proportional to the inverse of
\( (2+\lambda)I-S-S^*\), multiplied by \(|e^{ik_1}-1|^2+|e^{ik_2}-1|^2\), where \(S\) is cyclic time shift and \(\lambda=\sum_{j=1}^3|e^{ik_j}-1|^2\). Indeed the curl multiplier is transverse, so on this polarization the quadratic form is the scalar lattice Laplacian by expanding the squared exterior product. The zero spatial mode contributes zero. When \(\lambda>0\) the inverse has strictly positive entries by the geometric series in \((S+S^*)/(2+\lambda)\). At equal spatial locations the sum has no spatial phases and at least one strictly positive term. This proves \(c\ne0\) even at separations growing with the cutoff. The threshold \(m\) in (85) may depend on the cutoff. There is no lower bound on the unnormalized likelihood of those events.

## 26. Starting with **complete** walls. Many holes with a thin rim

Here is a way to avoid assuming that the sparse observations captured anything to start with. It uses more about the Wilson field than (76). We pay for observations off the wall only in thin rings. The number of holes grows faster than any fixed power of the logarithm of the wall area. This number is smaller than the square root of the number of possible locations for large walls. Unlike §37 of 2752 the input can use **every link on both walls**, including all links touching a deleted patch. The output below is an approximation of a joint law and works also for rapidly varying signals.

### 26.1. Precise input and geometry

**CITED, hypotheses for this section.** In addition to the physical shell hypothesis of §24.1, I use the comparison in [2615](record/ym4d-opus56-free/snapshots/unwind-20261224.md) Appendix F.2, Proposition F.2, including the tower locality in its setup, the size bounds of §4.4 Step 2 (ii)–(v), (24), and the availability of that comparison at the same coupling on one **fixed physical reference torus**. This last condition is via (I7), with (I8) when varying the calendar. All the physical claims below are conditional on these inputs. I need neither a uniform cross ratio in the presence of common pins nor a bound on a slab that touches those pins. It matters that F.2 compares expectations for tests of the original common list, not arbitrary tests of the entire enlarged tower.

**PROVED from those inputs.** Take \(N_0\) candidate positions in total on the two new walls of §24.1, with a fixed physical separation. At each position choose three concentric four-cubes inside the outer arm of respective radii \(r,3r,4r\), rounded with slack. The closed largest cubes are pairwise disjoint, strictly inside that arm, with no other wall through any of them. Here \(r>0\) is fixed. Write \(X_i\) for the spatial wall links based in radius \(r\). Choose a fixed positive physical number \(\zeta<r/20\), sufficiently small for the comparison, and \(h_0=\lfloor\zeta a_0\rfloor\) in lattice units. At erased position \(i\) we allow the following data:

* the original wall outside \(X_i\), subject also to the other erasures;
* the field within distance \(h_0/5\) of the list \(Z_i\) of the remaining wall locations at distance at most \(2h_0\) from \(X_i\).

Here distances between lists use their base sites in the maximum norm. We can round the enlargement out by two links. It leaves the concentric wall cube of radius \(r/2\) completely unobserved for sufficiently fine lattice. Thus this is a hole of **fixed physical radius**. Its rim extends into both time directions. In particular this is not a theorem for a punctured plane alone.

Denote the complete pair of new walls by \(A\), the field on and outside the boundaries of all the largest cubes by \(W_*\), and the observations just specified for a mask \(D\) of holes by \(O_D\). A mask is independent of the field. Use \(P\) for the actual Wilson law. For any fixed \(0<\alpha<1\), there is a constant \(c>0\) and a family of local probability kernels, using only \(D,O_D\), with the following property. Make holes independently with probability \(\pi=m/N_0\), and reconstruct \(A'\) by the kernels, leaving the other wall links unchanged. For all sufficiently large \(N_0\) one can use
\[
   1\le m\le\exp[c(\log N_0)^{1-\alpha}],\qquad
 \boxed{\quad
   \sup_{w_*}\|\mathcal L(A'\mid W_*=w_*)-
                 \mathcal L(A\mid W_*=w_*)\|_{\rm TV}
       \le C\exp[-c(\log N_0)^{1-\alpha}]=:\Delta_{N_0}.
       \quad}                                                       \tag{86}
\]
The supremum uses the Gibbs conditional distributions. The mask is **averaged out** on the left. The estimate does not give the full joint law of the missing links with their locations marked. In contrast, the predictor in (90) below knows which sites were deleted. All constants are independent of the cutoff after the geometric and reference hypotheses hold, with \(\alpha,r,\zeta\) fixed. One can choose \(\zeta\) small for the given \(\alpha\). No change in coupling on a particular plaquette is made.

### 26.2. A local replacement estimate

**Proof.** Work at one site, suppress its index, and first work on the reference torus with law \(P_0\), large enough for these cubes. In the cube of radius \(3r\) retain the tangential boundary \(B\) and the patch of wall inside, including all spatial links in the cube, denoted together by \(H_0\). Any wall links crossing the boundary of the cube are counted outside it. Use \(X,Z\) as above and let \(Y\) contain the boundary \(B\) and the rest of this wall list apart from \(X,Z\). The lists of base points of \(X,Y\) have distance at least \(h_0\). One can include all directions at these base points in applying F.2, testing only the specified links, and using the enlarged read set for \(Z\). At the wall use tangential links in the test. There is no observation of \(Y\) required by the replacement kernel.

For each parameter \(\Lambda\ge1\), draw the tower of F.2 for \(Z\) by its local kernel and draw a new \(X\) from the reference conditional distribution given that tower. Only \(Z^{+h_0/5}\) is read. The tower includes the original common list, so, jointly with the unchanged \(Y,Z\), the output has exactly the projection of the comparison law \(q_N\) of F.2. This is the same use of the kernel as in F.3, Lemma F.4. In particular it is **not** an assertion about the joint law with all the links read to make the tower. If \(Q_0\) denotes its law on \(H_0\) after replacement, we have, for any event \(E\) on this list,
\[
 Q_0(E)\le C\left(P_0(E)+e^{-4\Lambda}\right)^\theta,\qquad
                        \theta\ge c_\alpha(1+\Lambda)^{-\alpha}.    \tag{87}
\]
Here and below the kernel may depend on \(\Lambda\).

For the parameter check use \(h=h_0\) in the cited step. Then \(b(h)\) is large but bounded in terms of \(\zeta\). The index \(m\) of that step (unrelated to the number of holes) has \(b(h)\le b_m\le b(h)+C\log b_m\), hence bounded \(b_m\). Its lattice spacing \(a_m\ge h/(C b_m^{2001})\) bounds the number of coarse links in the whole fixed reference torus, hence also \(C_0\) of F.2. We choose \(b(h)\) large enough that the levels used are available, \(\log\mathcal P\le b_m^2\), and \(\log(1000)/\log l_m<\alpha/2\), using the uniform growth of the block sizes. Since \(b_{m'}\le 2b(h)+C+2g\log\Lambda\) and \(n\le\log(C b_{m'}^{93}\Lambda)/\log l_m\), the reciprocal bound \(C(n+1)1000^n b_{m'}^2\) of F.2 is at most \(C_\alpha(1+\Lambda)^\alpha\), absorbing powers of the logarithm. These estimates also cover a final level with no fine steps. No power of the circumference of the **actual** torus appears.

Pass to the true law in the large cube given any \(w_*\). On the \(3r\) cube, before dropping any links, this law and \(P_0\) have bounded density ratios in both directions by §24.1, since the extra \(r\) of padding is unobserved. Indeed both are mixtures or instances of the same conditional law with pins at \(4r\). This comparison passes through the same local randomization, which reads only inside \(3r\). With \(P_*,Q_*\) the two laws on \(H_0\) before and after substitution, (87) thus holds with \(P_*,Q_*\) and a changed constant uniformly in \(w_*\). Conditioning instead on **the very boundary \(B\)** at this step would not be justified.

Set \(T=e^\Lambda\). Split \(Q_*\) into a submeasure \(R_*P_*\) and a positive remainder, with \(0\le R_*\le T\), by keeping the part of the absolutely continuous density at most \(T\) and discarding the rest and any singular part. The discarded set has \(P_*\)-measure at most \(1/T\). Thus
\[
                1-E_{P_*}R_*\le C e^{-c\Lambda^{1-\alpha}}=:\eta_T,
                  \qquad E_{P_*}R_*^2\le T.                          \tag{88}
\]
The split is only in the proof. No simulator needs the pin \(w_*\), a likelihood ratio or an accept/reject decision.

### 26.3. Summing over the actual deleted locations

Condition on \(W_*\). The largest cubes are independent, including their independent local randomizations. The pre- and post-substitution distributions on the retained lists \(H_{0,i}\) are therefore products, the latter with individual laws \((1-\pi)P_{*,i}+\pi Q_{*,i}\). On the original product retain just the subdensity
\[
       D_*=\prod_i[1-\pi+\pi R_{*,i}].
\]
It has missing mass at most \(m\eta_T\), and \(E D_*^2\le(1+\pi^2 T)^{N_0}\le\exp(m^2 T/N_0)\), using \(E R_{*,i}\le1\) in the first order term. Cauchy–Schwarz bounds total variation by
\[
         m\eta_T+\sqrt{\exp(m^2T/N_0)-1+2m\eta_T}.                   \tag{89}
\]
All the original wall links outside the \(3r\) cubes can be put back at this point, with the same kernel under the two laws. In fact, in each largest cube given \(B_i\), these exterior links are independent of the whole open \(3r\) cube by the plaquette factorization, also with \(W_*\) fixed. \(B_i\) was kept and is unchanged. This explains the extra middle boundary in \(H_{0,i}\). We may then forget these boundaries. With \(\Lambda=(\log N_0)/2\), \(T=\sqrt{N_0}\), the right side of (89) has the form (86) by choosing \(c\) small enough. In particular one must truncate the **local** laws before multiplying. Applying (87) successively to a rare global event would raise its probability to a power approaching zero exponentially in the number of holes.

### 26.4. A direct bound on the neutral prediction

**PROVED, same hypotheses.** Let \(G\) be any square-integrable function of \(W_*\). For \(A\) the full walls put \(Y=E[G\mid A]\) and \(v=E Y^2\). For \(M>0\), write \(Y_M\) for \(Y\) clipped to \([-M,M]\). Then
\[
 \boxed{\quad
 E_D E|E[G\mid O_D]|^2
   \ \ge\ v-\|Y-Y_M\|_2^2-(4M E|G|+2M^2)\Delta_{N_0}.
       \quad}                                                       \tag{90}
\]
Indeed test the conditional mean by the randomized estimator \(Y_M(A')\) in \(2E[G Y_M(A')]-E[Y_M(A')^2]\). Given \(D,O_D\) its private randomness is independent of \(G\). Replacing \(A'\) by \(A\) costs at most the displayed error by (86) for each \(W_*\), since \(\|\cdot\|_{\rm TV}\) denotes the supremum over events. The expression with \(A\) equals \(v-\|Y-Y_M\|_2^2\). This argument compares a signed prediction and recomputes the posterior. A squared error on a simulated sample has not been identified with the conditional variance on the observed links.

For example, normalize \(v=1\) and suppose \(E G^2\le K_0,\ E Y^4\le K_0\) for a fixed \(K_0\). Taking \(M=\Delta_{N_0}^{-1/4}\) bounds the deficit in (90) by \(C(K_0)\sqrt{\Delta_{N_0}}\). This applies to slow signals with that moment control. Alternatively any bounded \(G\) uses \(M=\|G\|_\infty\), without a fourth-moment premise. In the nested setting \(G=f_s,\ Y=f_{s+d}\), **any** observed predictor on the left has squared norm at most \(v_s\). The mean squared error for reproducing \(G\) from it is bounded above by \(v_s-v_{s+d}\) plus the two explicit errors of (90). Thus even when there is essentially no loss between the two walls, a signal needing all the original sites separately cannot be responsible under these hypotheses.

For a fixed count rather than a Bernoulli number, let \(m\to\infty\) in (86). The number lies between \(m/2\) and \(2m\) with probability at least \(1-4/m\). By exchangeability and nonnegativity of the prediction error for \(G\), at **some** count in this interval the same bound on the error for \(G\) holds divided by \(1-4/m\) for uniform holes of this count. No monotonicity in the mask is needed. Adding an erased site also adds a rim, so plain monotonicity would be a mistake here.

**FAILED, scope.** The argument does not show that the extra rim can be replaced by its intersection with the wall. Nor does it allow \(m\) proportional to \(N_0\). Even with an absolute density cap of two the second moment in (89) need not stay bounded at that rate. For instance a product of independent unbiased signs, each tilted to be positive with probability one on replacement, has exactly \((1+\pi^2)^{N_0}\) for that moment. This is a failure of this method of comparing laws, not of optimal prediction for a particular Wilson signal.

## 27. A long cylinder. Repeating the estimate on the same Wilson field

**PROVED under the physical inputs of §26.1.** There is a different use of the common-list comparison. Pay for observations at the sides of a tube **as functions in the ordinary field norm**. A signal sent straight through the tube, after these responses have been removed, is then small in squared prediction norm. The mechanism is a loss at an interior cut whenever the incoming function cannot be reproduced from its side. It is not necessary to make a uniform estimate under fixed side data. Some fixed side data could destroy the loss. Below the cost of a whole run of weak cuts is estimated in the true law.

### 27.1. Statement

Work with a straight time cylinder of spatial maximum radius \(r\) at fixed physical size. Use the usual plaquette specification inside, in a larger periodic Wilson field. Write \(S\) for all data on and outside its long sides, including the rest of the field **outside the time interval** behind two terminal cuts. Leave the terminal spatial sections of the open column random. In lattice terms take a spatial cube, keep free its spatial links except those in its boundary, at times from the first terminal through the last, and its temporal links at interior spatial vertices between the terminals. Everything else goes in \(S\). A face that has one of these links cannot connect two nonadjacent time layers. Conditioned on \(S\), every intermediate spatial section of free links separates the two portions. Integrating the free time links in each step proves the assertion also for the section process alone. Terminal factors involving \(S\) are harmless. Take the period large enough to avoid any identification across the terminals.

Choose \(n\) successive intervals of length \(12r\) (round with slack), with sections \(X_0,\ldots,X_n\) at their endpoints. Around the central section of each interval \(j\), \(0\le j<n\), allow also a thin side observation \(V_j\) as follows. Use \(Z\) of §26.2 for the middle transverse patch of free links, now including in \(Z\) **all fixed links of \(S\)** based within distance \(2h_0\) of that patch. \(V_j\) consists of the additional raw links read within the \(h_0/5\) enlargement of \(Z\), including rounding slack. Only the part inside the spatial cube is additional. It avoids the central half-radius cylinder. It does not include the middle transverse patch as a whole. One may use any larger ring containing this read set. In this geometry \(W_*\) and \(S\) are different. The cubes of radius \(4r\) around the middle sections are disjoint in the underlying **unconditioned** torus.

Let \(H=H(S,X_0)\) be bounded and real. There are real functions \(u_j(S,V_j)\), depending on \(H\), with
\[
 \boxed{\begin{split}
   \left\|E\left[H-\sum_{j<n}u_j\ \middle|\ S,X_n\right]\right\|_2
                     &\le C e^{-c\sqrt n}\|H\|_\infty,\\
               \sum_{j<n}\|u_j\|_2^2&\le C\|H\|_\infty^2 .
 \end{split}}                                                       \tag{91}
\]
The construction below also localizes this budget to the first \(O(\sqrt n)\) positions with an exponential tail in units of \(\sqrt n\). In particular for **any** real \(G=G(S,X_n)\) in \(L^2\),
\[
 |E HG|\le C\|H\|_\infty\left[
 e^{-c\sqrt n}\|G\|_2+
 \left(\sum_{j<n} e^{-c j/\sqrt n}
               \|E[G\mid S,V_j]\|_2^2\right)^{1/2}\right].            \tag{92}
\]
Neither comparison inserts a mass into the action or assumes a rate of physical propagation. Every \(u_j\) uses the common \(S\) but **only one** extra ring. The second bound in (91) is on the sum of the individual squares, not on the squared norm of the sum. In particular (92) allows a signal carried by many weakly informative side readings. If desired one can subtract \(E[G\mid S]\) from \(G\) everywhere in (92) to measure gains over the ordinary sides.

### 27.2. The bad set and the local loss

Here are the details of the proof. At interval \(j\) let \(M_j\) be the middle free spatial section. Apply the replacement of §26.2 to \(M_j\). For sites of the rim where a based list contains both fixed and free links, keep the fixed links at these sites in the common data. More precisely use the entire list based at distance at most \(2h_0\) from the free middle base sites **except for sites allotted to \(X\)** as the possible common region, taking only fixed links as the required common data. At a base site carrying both kinds, include the site in both \(X\) and the common list. In F.2 the common set is arbitrary, allowed to overlap. Only its original fixed links are used by the test. At the full resolution the common list must contain all fixed links in the rim, not all interior links in a transverse plate. Thus choose as its base sites just those with a fixed link there within the indicated distance. This set lies at the long sides, up to one lattice step. Use the all-directions version of the base lists in F.2. The other tested links within the \(3r\) cube are its boundary and those of \(S\) not in the common list. They are separated from the free patch. Include no additional random interior data in the test list. This is the same three-list geometry as §26.2 with a thicker common part.

In the law on that test list, denote the local reference replacement by \(Q_0\) as there. On the actual field we generate a substitute \(M'_j\) from \(S,V_j\) with this kernel, leaving everything else used in the test unchanged. At any prescribed small \(\eta>0\) we can fix a **constant** \(T\) and an event of rejection on the substituted list such that

1. the sublaw without rejection is bounded by \(T\) times the original law on the tested variables, also in tests using the field outside the \(3r\) cube;
2. writing \(b_j\) for the probability of rejection given the original field, \(0\le b_j\le1\) depends only on the field in the \(3r\) cube, and \(E[b_j\mid\text{exterior of the }4r\text{ cube}]\le\eta\).

Indeed take the exceptional set in (88) for the **reference law**, with a sufficiently large fixed \(\Lambda\), so this is one fixed local set. The likelihood bound on its complement transfers to the actual local marginal by the two density comparisons in §26.2, enlarging \(T\) by a constant. Given the tangential boundary of the \(3r\) cube the entire exterior has the same conditional kernel before and after local substitution. This proves 1, including tests depending jointly on the remote fields and on the fixed part of the cylinder. The upper comparison given any \(4r\) boundary transfers the exceptional probability, proving 2. The rejection is only a device in the proof. Its indicator need not be observed. In particular the \(b_j\)'s are independent conditional on the exterior of all the \(4r\) cubes, with means at most \(\eta\). Letting \(I\) be any contiguous set of \(l\) intervals, we obtain
\[
          P\{\textstyle\sum_{j\in I} b_j\ge l/2\}
                     \le e^{-c_0 l}                                  \tag{93}
\]
by \(E e^{b_j}\le1+(e-1)\eta\) conditionally and multiplication. Fix \(\eta\) small enough to have \(c_0>0\).

Let \(w\) be a bounded strictly positive weight, depending on \(S\) and on fields from \(X_{j+1}\) onwards. The only information it uses inside this middle cube comes from \(S\). Write \(E_w\) for \(E[w\,\cdot]\) without normalization, and divide by the conditional mass in conditional expectations with subscript \(w\). Fix \(f=f(S,X_j)\), bounded, and \(0<\lambda\le1/(8T)\), taking \(T\ge1\). Define
\[
    u=E_w[f\mid S,V_j],\qquad
    g=E[f-\lambda u\mid S,X_{j+1}],\qquad
    \bar b=E_w[b_j\mid S,V_j],\qquad \kappa=\lambda/2 .
\]
We have
\[
    E_w g^2+\tfrac{\lambda}{4} E_w u^2
        \le E_w\{[1-\kappa+2\kappa(b_j+\bar b)]f^2\}.                \tag{94}
\]
The factor can be **larger than one**. Paying for this growth is the reason for the fractional subtraction.

**Proof of (94).** Conditioning at \(X_{j+1}\) shows that \(g\) is unchanged under weight \(w\). Hence the loss \(D=E_w(f^2-g^2)\) equals \((2\lambda-\lambda^2)E_w u^2+E_w(f-\lambda u-g)^2\). Put \(a=E[f\mid S,M_j]\), also unchanged by \(w\). Since \(M_j\) separates \(f\) from \(X_{j+1}\), \(E_w(f-a)^2\le E_w(f-g)^2\le2D\). Apply property 1 to \(w(f-a)^2\), replacing just \(M_j\) in \(a\) by the substitute. This bounds by \(2TD\) the integral of \(w(f-a')^2\) over accepted substitutions. In particular we do **not** apply F.2 to a test reading \(V_j\) as well as the substituted \(M_j\).

Take two independent original samples under the tilted probability conditional on \(S,V_j\), and the **same** substitute in both. The law of that substitute before rejection depends only on the common observations. Write \(f_1,f_2,b_1,b_2\) for the two evaluations in this paragraph. On joint acceptance, \((f_1-f_2)^2\le2(f_1-a')^2+2(f_2-a')^2\). The probability of joint acceptance is at least \(1-b_1-b_2\). Integrating first in this coupling and then against the unnormalized tilted marginal gives
\[
    8TD\ \ge\ 2 E_w(f^2-u^2)-4 E_w[(b_j+\bar b)f^2].
\]
Indeed for the error use \((f_1-f_2)^2\le 2f_1^2+2f_2^2\) and conditional independence. The test of acceptance can depend on an unobserved boundary and can be different in the two samples. Now
\(\kappa E_w[(1-2b_j-2\bar b)f^2]\le (2\lambda T+1/2)D\le3D/4\)
since \(D\ge\lambda E_w u^2\). This proves (94).

**FAILED stronger step.** It would be wrong to discard the growth on bad fields from this argument. If a function is constant on the good part but very large and of opposite sign on the small bad part, its conditional mean can vanish. Control of a difference on good pairs and of that mean does not then control even the square on the good part. Nor is \(\bar b\) known to be local. Both difficulties matter in iteration.

### 27.3. The weight calculation

**PROVED.** Use (93) with \(l/32\) in place of \(l/2\), by choosing \((e-1)\eta\le1/128\). We can take \(c_0=1/64\). Set
\[
       l=\lceil\sqrt n\rceil,\qquad
       \kappa=d/l,\quad \lambda=2\kappa,\qquad
       0<d\le\min(1/(16T),c_0/12,1/32),\qquad \gamma=d/16 .
\]
Starting at \(w_n=1\), work **backwards**, using only the field law and the local rejection tests, independently of \(H\). Put
\[
  t_j=e^{-\gamma(n-j)/l},\qquad
  \bar b_j=E_{w_{j+1}}[b_j\mid S,V_j],\qquad
  w_j=\max\{t_j,\ w_{j+1}(1-\kappa+2\kappa(b_j+\bar b_j))\}.            \tag{95}
\]
These are admissible weights at the preceding interval: \(b_j\) uses only the middle cube, and \(\bar b_j\) uses \(S,V_j\). In particular \(w_j\) is measurable on \(S\) and the field from \(X_j\) onwards. We have \(t_j\le w_j\le (1+3\kappa)w_{j+1}\). The essential point is that the **mean** of \(w_{j+1}\bar b_j\) is exactly the mean of \(w_{j+1}b_j\). There is no independence claim about either weight.

Write \(m_j=Ew_j\). The floor in (95) adds at most \(\kappa t_j\), because \(w_{j+1}\ge t_j\). Hence
\[
 m_j\le(1-\kappa)m_{j+1}+4\kappa E[w_{j+1}b_j]+\kappa t_j .
\]
On a full block \(I=[a,a+l)\), use \(w_{j+1}\le e^{3d}w_{a+l}\) and the tightened (93). Since \(\|w_{a+l}\|_\infty\le e^{3\kappa n}\le e^{3dl}\),
\[
 \begin{split}
 m_a &\le e^{-d}m_{a+l}
    +4d e^{3d}\big(m_{a+l}/32+e^{-(c_0-3d)l}\big)+d t_{a+l}\\
     &\le (1-d/4)m_{a+l}+8d e^{-c_0l/2}+d t_{a+l}.                  \tag{96}
 \end{split}
\]
For the last line \(e^{-d}\le1-d/2\), \(e^{3d}\le2\). The block estimate uses the original joint field, so it does not require conditioning (93) on the side links. Since \(t_{a+l}/t_a=e^\gamma\), \(e^{-c_0 l/2}\le t_a\) and \((1-d/4)e^\gamma\le 1-d/8\), iterating (96) for \(m_a/t_a\) gives \(m_0\le C t_0\). A terminal block of fewer than \(l\) steps has \(m_a/t_a\le e^{3d+\gamma}\) by the pointwise upper bound. This is where the physical length is used. A fixed fractional subtraction at every cut would leave an \(e^{C n}\) bound against an \(e^{-c_0 l}\) probability here.

### 27.4. The actual response and the price of the sides

Now run forwards with \(f_0=H\). Use (94) with \(w=w_{j+1}\), \(f=f_j\), set \(u_j=\lambda u\) and \(f_{j+1}=g\). These functions are bounded at fixed \(n\) by repeated conditional averaging and the triangle inequality. By separation, \(f_j\) is exactly the ordinary conditional expectation of \(H-\sum_{i<j}u_i\) given \(S,X_j\). In this induction \(V_i\) lies strictly before \(X_{i+1}\), a reason to have a middle section as well as the two ends. From (94) and (95),
\[
     \|f_n\|_2^2+\frac1{4\lambda}\sum_{j<n} t_{j+1}\|u_j\|_2^2
       \le E[w_0 H^2]\le C e^{-\gamma n/l}\|H\|_\infty^2 .            \tag{97}
\]
Consequently
\[
        \sum_{j<n} e^{\gamma j/l}\|u_j\|_2^2
                   \le (C/l)\|H\|_\infty^2,\qquad
        \sum_{j<n}\|u_j\|_2\le C\|H\|_\infty .                         \tag{98}
\]
Use Cauchy–Schwarz with the reciprocal exponential series for the last estimate. This proves (91) and the stronger form of (92) with a factor \(1/\sqrt l\) before its sum's square root. In particular the **whole side estimator** has uniformly bounded second norm. The construction is linear in \(H\). No growth in the supremum norm of intermediate functions was used in (97).

**PROVED, a consequence with no signs or unobserved tower.** For a bounded \(H\) and any normalized centered \(G(S,X_n)\), the covariance is at most
\[
 C\|H\|_\infty
 \left(e^{-c\sqrt n}+\max_{j<n}\|E[G\mid S,V_j]\|_2\right).           \tag{99}
\]
More precisely, a covariance at least \(\delta\|H\|_\infty\) in absolute value at large enough \(n\) requires at least \(c'\delta^2\sqrt n\) rings to have squared prediction at least \(c'\delta^2\), using (98), the geometric series and the bound by one for each prediction. Thus an isolated high reading cannot account for a signal of that size. If the common \(S\) is first removed from \(G\), the same assertion holds for the centered residual in its own units. \(S\) includes **all** the ordinary sides, so this is a restriction on how signals go through a cylinder. It is not exponential decay of the total Wilson covariance in infinite space.

## Sources and reading boundaries

**CITED, outside primary material read directly at the places listed.** The preprints supplied leads. No main inequality above uses their conclusions as a black box.

* Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6), §§3–5, especially §4 p. 6, statement and requirements. I use the problem as posed, without assuming an existence proof.
* John Wyrwas, [How many channels can light have in a photonic crystal? A bound for every shape: in the mean for all periods, for every plane at short periods](https://doi.org/10.5281/zenodo.25651741), proof of Theorem 1, pp. 3–5, (3), (4), (12). Simultaneous normalized mode and derivative, via two-field-occupancy. The initial trial is the identity \(\langle d f_i,d f_j\rangle/\sqrt{\lambda_i\lambda_j}=\delta_{ij}\) for orthonormal positive eigenmodes. Bessel on a test subspace only gives its dimension, equally for Maxwell.
* Brandon Yates, [Conditioning a Gibbs measure on a typical extensive event changes the low spectrum of the heat bath by an exponentially small amount](https://doi.org/10.5281/zenodo.25555998), Theorem 1, Lemmas 4–5 and 7, Corollary 8, pp. 2, 4–6, 10–11. Conditional tests under low-mode weight, via defect-localization.
* Guy Zyskind, [Reed–Muller Hashing Achieves the Shannon Rate for Bernoulli Sources](https://hexagonmath.org/2612.09654v1), §§4.1–4.2, (4.1)–(4.4). Keeping the original measure while summing over subsets, via slice-filters.
* Yusuke Watanabe, [When Belief Propagation Converges to the Wrong Decision. Face closure and marginal probabilities in Ising graph covers](https://hexagonmath.org/2612.07532v1), §2, Theorem 2.1 and proof, pp. 5–6. Local assembly, via the library's plaquette-pinning extension.
* requirebuzz, [All-direction projections of planar Liouville quantum gravity. Absolute continuity and the sharp Hölder exponent](https://hexagonmath.org/2612.07530v1), §§3 and 5, pp. 4 and 8. Separated tests, via the same extension.
* Shiva Kintali, [A Logarithmic-Seed Pseudorandom Generator for Ordered Width-Three Branching Programs at Constant Error](https://hexagonmath.org/2612.09721v2), §3, Lemma 8, especially the successful-section operator norm argument on pp. 18–19. Ordered signed averages before norms, via signed-packets and spin-memory.
* Kévin Rémondière, [Two plaquettes on a common link. A loss of correlation uniform in the coupling for SU(2), and none for U(1)](https://doi.org/10.5281/zenodo.25690991), (4.5) on p. 5 and §6, (6.1)–(6.2) on p. 7. One-link cap geometry, via sparse-plaquette-paths.
* Kévin Rémondière, [Electric screening in the SU(2) Wilson model with one periodic time step](https://doi.org/10.5281/zenodo.25694870), §6, pp. 11–12. Shared links and screening, via two-slice-angles.

**CITED, local work read directly in the supplied record.** The record supplies job identifiers in lieu of personal author attribution. The following are the places used, with the dependence indicated.

* [Push index](drafts/push/README.md), items 1, 61, 82–87, for the brief's position. [2732](drafts/push/2732.md) §§4.9–4.10 and 5.4 for the hidden sign and tube challenges. [2744](drafts/push/2744.md) §14.3, (B71), for the two-point ambiguity. I know the critical-model and stress claims here only through the record. I use them as challenges, without invoking the external Ising results or any continuum identification.
* [2746](drafts/push/2746.md) §§25–27 and 29–30, for the full posterior response and the open slow part. [2719](drafts/push/2719.md) §§2–3, in particular (11)–(13), §§5–7, (30), §7.2, §§10–14, (43)–(45), (48), (53)–(57), (62), for the gauge cancellation, wall forecasts, two-field control, clock obstruction and the scope of the earlier compression. I have not used a release theorem, the prior proof of (57), or any numerical status of a construction.
* The six [reading lists](work/tools-new/) in order, with the shortlists above. [Library scan](./_math-tools/coverage/scan-2026-12-27.md) §§2 and 12 and the eight tool entries named in [the input inventory](work/sources.sha256), in particular [the pinning extension](./_math-tools/tools/plaquette-pinning-2026-12-25-b32.md). Its static connection problem motivated §6. The projected derivative of the actual force and its slow weighting are derived here. [TRIED.md](TRIED.md) distinguishes trials from ideas that were only shortlisted.


**CITED, continuation.** I checked the local source [2719](drafts/push/2719.md) §§2.1–2.4, (2)–(10), §3.1, §5.1 (21), §§5.3–5.4 (27)–(28), §6.1 (30), §§7.2–7.3 (33)–(36), §§10–11 (43)–(47) and §15, for the opposite-link insertion, the conditional deletion estimate, the two moving walls, the comparison spring and the open upper bound. The calculation of the older SU(2) compression in §14 is not used as a lemma. I also consulted [2746](drafts/push/2746.md) §§29–30 for its stopping point, [2753](drafts/push/2753.md) opening summary for the distinction between bare, wall and bulk coefficients, and the local [signed-packets](_math-tools/tools/signed-packets.md), [defect-localization](_math-tools/tools/defect-localization.md), [two-field-occupancy](_math-tools/tools/two-field-occupancy.md) and [pinning](_math-tools/tools/plaquette-pinning-2026-12-25-b32.md) entries. Primary source reading locations in the list above refer to the first session. The continuation used the local written calculations and local entries. It did not re-read those primary papers, rely on further outside results from the record, or undertake a historical novelty search.
