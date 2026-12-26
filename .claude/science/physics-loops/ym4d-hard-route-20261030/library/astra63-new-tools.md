<!-- Row 2665. Author: gpt-6.3-astra max, one session on the Mac mini, 2026-12-26. Landed as written. -->
> **Status (lead, 2026-12-26): the 2,323 tools added today were screened against the crossover; the author finds none that crosses it.** All were screened by script, 366 had a closer look. NOT CHECKED by another model. No band endpoint moves. New on paper: 7 Z((2s)^4) >= 6 Z(s,(2s)^3)^2 at one size s >= 4 gives Phi(256 s) <= 1/100 (section 4); the discrete tables were run in the Lean kernel by the author, the analytic steps are written arguments. The inequality itself is not proved at any size where it is needed, and the implication holds for U(1) too. Lean files and tables: ym4d-roadmap-1225/new-tools/.

**Expert prompt (my reconstruction, David Brydges).** Start with an exact finite-volume inequality that can tell a nonabelian gauge field from a photon. Test it on the transfer spectrum and on a massless model before investing in estimates. Perturbative flow loses control at order one, direct enumeration loses the cutoff, and a list of promising methods earns its place only through a proof. Find the weakest quantitative input that survives those tests, then prove it or exhibit the obstruction.

# Crossing the order-one interval

## Current summary

**ARGUED — question and aim.** Keep the Clay question, including the whole physical spectrum. For this attack use the SU(2) Wilson measure. Fix a calibrated cutoff family first. Leading exponential growth of D does not pin down a physical size. Ask which comparisons can move a nonvanishing part of the true measure at that size, and how much trace concentration one would actually need. No purchase or account is needed for this work.

**PROVED — principal exclusion, §§5–8 and 10.** The commutator method has the wrong effect in a broad, precisely specified class. Consider three spatial slices, aligned by the true straight time transports. A free central walk can exchange its increments, giving two new midpoints. For the Wilson field a simultaneous exchange on K specified spatial links has overlap at most \(\exp(-c K\log\beta)\) at physical lags, even when testing only spatial plaquette actions. This holds for the relative move between the two orders too. Even choosing the orders and locations after observing the entire field cannot move a positive fraction of links with nonvanishing accepted mass. This latter obstruction survives arbitrary prior spatial Wilson flow on the inputs and target. Under the menu and separation assumptions in §10.2, even repairing the proposal up to gauge requires a macroscopic change. Short flow after the move also fails. The two-rotation proof reaches lags well below order β. A different argument covers one lattice step. No interpolation between the two ranges is assumed.

For arbitrary measurable gauge-equivariant rules acting one edge at a time, appreciable overlap forces proximity in product-Haar mean square to signed copies of inputs, with few disagreements of index across squares. For fixed continuous rules using a fixed neighborhood, preserving flatness forces a single input up to a local gauge change and constant directional center signs **on flat tuples**. These are restrictions on methods. The projection theorem and the commutator obstruction both fail for the circle.

**PROVED — improved positive test, §4.** At any one coupling,
\[
        7 Z((2s)^4)\ge6 Z(s,(2s)^3)^2
             \quad\Longrightarrow\quad \Phi(256s)\le1/100,\qquad s\ge4 .
\]
Resolving the multiplicity forced by spatial reflections improves the entrance threshold in the axis-exchange argument. Section 4.4 separates the old and new fixed-size tests on actual finite Wilson measures. The enlargement is a fixed physical factor. No estimate of the left side on the required family is claimed.

**PROVED — what labels can do, §§2–3 and 9.** For grids with long private portions of each path at sufficiently short spatial flow time, even the optimal nonlinear predictor has essentially the same score as using no label. This includes a polynomial number of observations and some flow times growing like \(\log D\). It does not cover the proposed physical flow time. For general labels a bounded residual event test or an averaged random bit plus tightness of the thermal eigenvalue weights suffices for prediction. Both older costs can fail while the new tests pass. Equation (33) gives a separate budget for label dependence.

**ARGUED — coverage, §11.** All 2,323 new entries were screened by script, with separate dispositions for 366 closer summaries and selected full-card work. This is a search for usable mechanisms, without a completeness or priority claim. Six Lean files check the discrete certificates. The analytic proofs are written arguments.

**FAILED — the crossing.** No proof of a uniform initial purity on calibrated boxes, or of the combination of three estimates in (33). The positive reductions apply also to the circle. The group-specific results obstruct proposed proofs. They do not give the missing decay. Section 12 states where to try next.

## Work

### 1. Choice of question and inputs

**ARGUED.** The full Jaffe–Witten question is coherent. I see no advantage to changing it. A test of a selected scalar field alone could miss other sectors. A periodic partition function also counts sectors that might disappear in a local vacuum representation. I treat a small full trace defect as a sufficient lattice target, with the subsequent phase and continuum work separate. In particular \(\log D/\beta\to3\pi^2/11\) cannot pick a continuum trajectory or even fix a physical size. Multiplying D by \(\exp(\sqrt\beta)\) leaves that ratio unchanged. I use families with fixed physical sizes and \(\beta=O(\log D)\) when interpreting the estimates. See [the target contract, §0 and S1a,b, S3](record/library/cmtev-skeleton-r1.md). No assertion that a named public construction passes its contract enters a proof here.

**CITED — provenance of the tests.** [The previous sweep, §§5, 7, 8.3](drafts/tool-sweep.md) treats special spans of thin paths and proposes all holonomies of a spatially flowed grid. [Row 2300, §5](record/library/cmtek-slow-levels.md) asks for a projection on low states using such a grid. [Row 1642, final annulus test](record/library/gap-direction8-astra62.md) asks for an annulus of a flowed winding product. These are different uses of the same measurement. How much better can one learn the far side given this label than without it, allowing arbitrary measurable postprocessing, all spins and many measurement times?

**ARGUED — tools.** I combined the rotation in [slice-spin-tail](_tools/tools/slice-spin-tail.md) and [electric-trace-cutoff](_tools/tools/electric-trace-cutoff.md) with [line-holonomy](_tools/tools/line-holonomy-2026-12-26-b10.md). The latter card needs independence and linear tilts. Neither survives the flow. The reason for setting aside complex translations in [row 1533, §3 item 3](record/library/gap-mech-selective-fact-fable.md) is that the two signs of the weight survive gauge averaging. Move the translation to the density, average the axis and change coordinates **before** complexifying. This gives exponential suppression even of the first spin. It does not give an area law.

### 2. PROVED — joint Haar law to exponential accuracy after short spatial flow

On a periodic four-dimensional rectangular lattice of sides at least four use exactly the Wilson law in the question. On a spatial slice let \(V=\phi_\tau(U)\), the time-\(\tau\) solution of the negative gradient equation for the sum of spatial \(1-\operatorname{sc} U_p\), with no \(\beta\) factor. Here \(\operatorname{sc}\) is the scalar part of a quaternion, the half trace in \(SU(2)\), and the metric is the product of round unit three-sphere metrics. Use any finite list of words \(W_1,\ldots,W_m\), ordered products of V links and inverses. For each word mark \(n_j\ge1\) distinct links occurring once in it and absent from all the others. All other occurrences, intersections and repetitions are allowed. A word can be open.

There exist absolute \(c,C>0\) such that, writing
\[
 b_j=\frac{c n_j}{(1+\beta)\exp(C\tau)},\qquad
 d(b)=\sum_{\ell\ge1}(\ell+1)^3 e^{-\ell b},
\]
the conditional joint density of the outputs relative to **product** Haar lies between
\[
 \prod_j(1-d(b_j))_+\quad\text{and}\quad \prod_j(1+d(b_j)).             \tag{1}
\]
Condition on **all** unmarked V links and **all** links off the spatial slice, including temporal links. The estimate is uniform in these data. The same bounds apply to the law in an open Wilson slab if the observed slice is internal. One may put lists on any number of distinct internal slices and condition off their union in the corresponding coordinates. Use in (1) all words together, at one flow time per slice bounded by \(\tau\). This does not allow reading the same link at two flow times.

#### 2.1 Proof of the analytic estimate

Use four real coordinates per link. In polynomials extend inversion by quaternion conjugation (a real linear map), then extend the polynomials to complex arguments, with bilinear dot product. Write X for the spatial vector field. The projection formula \(h\mapsto h-(h\cdot u)u\) on the ambient negative gradient makes X polynomial and correct on the real spheres. Its Riemannian divergence J on the product of spheres is a sum of bounded-degree local polynomials. Indeed the contribution of a component is the trace of its ambient derivative in that variable on an orthonormal tangent basis, equivalently the trace against \(I-uu^T\).

Change to V coordinates on the observed slice. With \(Y_s=\phi_{-s}(V)\) the unnormalized log weight becomes
\[
 L(V)=-\beta S_{\rm full}(Y_\tau,\text{outside})-\int_0^\tau J(Y_s)\,ds.  \tag{2}
\]
The real flow is complete by smoothness and compactness. The logarithmic volume derivative for its inverse is \(-J\), by differentiating the volume in a local frame. For multiple slices substitute all the inverse evolutions in the action and add their divergence integrals. Below only one slice at a time is varied.

At real V replace any n links by curves \(a(\cos z+u\sin z)b\), with a,b real unit quaternions and u a real unit imaginary quaternion. The curves start at the links. They include inverse-oriented moves. Constants may differ for each link. There are absolute \(r_0,A,B>0\) such that on \(|z|\le r=r_0e^{-A\tau}\) the inverse trajectory is holomorphic and
\[
                    |L(V(z))-L(V(0))|\le B(1+\beta)n .              \tag{3}
\]
Use the maximum and the sum of Euclidean link norms on complex arrays. On the convex product of balls of radius two the derivative of X has uniformly bounded operator norm for **both** norms. Each block is bounded because there are finitely many local polynomial types, and both the number of blocks per row and per column are bounded by local incidence. The action and J are Lipschitz in the sum norm there, by that same column count. For \(|z|\le1\) the input differences have maximum and sum bounded respectively by \(C_0|z|\) and \(C_0 n |z|\). Up to first exit from these balls the integral equation and Gronwall multiply both bounds by at most \(e^{A_0s}\), \(A_0>0\). Take \(A>A_0\), \(r_0\) small so that the maximum remains below half a unit from the real trajectory. This rules out exit. Holomorphic dependence follows by local Picard iteration on short intervals, uniformly convergent since the derivative is bounded, then composition over the finite time. Apply the sum bound at the endpoint and integrate it over s for the second term. This proves (3), without a factor counting unmarked links.

The linear Taylor coefficient at zero is real. Bound the rest by Cauchy's estimate on the circle and sum the geometric tail. For \(0<s\le r/2\),
\[
 \Re L(V(is))\le L(V(0))+K n s^2,\qquad K=2B(1+\beta)/r^2.            \tag{4}
\]
Increase B so that \(1/(2K)\le r/2\). No global complex inverse of Wilson flow is assumed.


#### 2.2 Proof of the group estimate

Fix one word H and condition on all variables except its n marked links. Absorb intervening fixed products into adjacent factors to write \(H=x_1\cdots x_n\) where each \(x_j\) is a translate of the corresponding marked V link or its inverse. These changes preserve product Haar. In the reference integral put \(p_0=1,\ p_j=x_1\cdots x_j\). The \(p_j\) also have product Haar by successive left invariance. For a unit imaginary u put \(R(z)=\cos z+u\sin z\). For **real** z replace \(p_j\) by \(R(jz)p_j\). This preserves reference measure and sends
\[
   H\mapsto R(nz)H,\qquad x_j\mapsto p_{j-1}^{-1}R(z)p_{j-1}x_j.     \tag{5}
\]
Thus all individual curves cost only z. In (4) the prefixes in the second formula stay at their original real values. The noncommuting product identity, including arbitrary prefixes and suffixes, is kernel checked in [Prefix.lean](work/Prefix.lean), theorem distributed and its corollary ([log](work/Prefix.log)). Haar preservation is the preceding triangular change of variables.

Here is an elementary way to recover all spins. Put \(D_\ell(g)=\sin((\ell+1)v)/\sin v\) where \(\cos v=\operatorname{sc}g\), with continuous endpoint values. It is a polynomial in \(\cos v\) by the sine recurrence and \(|D_\ell|\le\ell+1\) on real inputs by the geometric series. For u uniform on the two-sphere,
\[
 \mathbb E_u D_\ell(R(t)g)=D_\ell(R(t))D_\ell(g)/(\ell+1).
\]
Indeed \(\operatorname{sc}(R(t)g)=\cos t\cos v-X\sin t\sin v\) with X uniform on \([-1,1]\) by area slicing. Integrate the polynomial using primitive \(\cos((\ell+1)\arccos x)/(\ell+1)\). The difference of cosines gives the formula, including singular endpoints by continuity.

For any h, apply (5) only to the density and change variables back on the real axis. Then
\[
 \frac{\int D_\ell(Hh^{-1}) e^{L(V(z))}\,dx}{\int e^L\,dx}
       = E\,D_\ell(R(-nz)Hh^{-1}) .
\]
Continue this identity holomorphically to the disk in (3) by the polynomial formula and uniform bounds on compact subsets. Average in u. The left side at \(is\) is bounded in modulus by \((\ell+1)e^{Kns^2}\) by (4). On the right the average contributes
\(D_\ell(R(-nis))/(\ell+1)=\sum_{a=0}^\ell e^{(\ell-2a)ns}/(\ell+1)\).
All terms have the same sign. For \(s=1/(2K)\), \(\ell\ge1\), it follows that
\[
 \sup_h |E D_\ell(Hh^{-1})|
 \le(\ell+1)^2 e^{Kns^2-\ell ns}\le(\ell+1)^2 e^{-\ell n/(4K)}.      \tag{6}
\]
The expectation is in the true conditional law. The sign pair that obstructs a direct estimate now **increases** the divisor.

To see the pointwise density conclusion directly, for \(0<q<1\) sum
\[
 \sum_{\ell\ge0}(\ell+1)q^\ell D_\ell(g)
 =\frac{1-q^2}{(1-2q\operatorname{sc}g+q^2)^2}.
\]
This follows by differentiating the geometric generating function from the sine recurrence. The kernel is positive, integrates to one by the Haar angle density proportional to \(\sin^2 v\) on \([0,\pi]\) and sine orthogonality, and vanishes uniformly off every identity neighborhood as \(q\uparrow1\). The product H has a continuous density by using it in place of the final translated link. Apply the approximate identity and (6) and let q tend to one. This gives (1) for one word, with \(b=n/(4K)\). For the joint claim apply the conditional bounds successively to indicators of a product of word events. All other word events survive each conditioning. Rectangle bounds pass to arbitrary measurable sets by finite disjoint unions and monotone classes. This proves (1).

**Extension by the same proof.** The only input to (5)–(6) about the pushed action was (4) and analytic continuation. In particular any analytic local invertible evolution with the two derivative bounds used for (3) and local divergence has the same obstruction while its inverse remains that well conditioned. For raw words one can omit the flow proof and use (2) at zero. The estimate does not require a straight path, a Markov property in its path order or independent marked variables.


### 3. PROVED — a class of predictors that cannot supply the missing estimate

Suppose all the \(d(b_j)\) in (1) are less than one. Define
\[
        \eta=\sum_j\log\frac{1+d(b_j)}{1-d(b_j)},\qquad \delta=e^\eta-1.
\]
For example \(\eta\to0\) whenever \(\min b_j-\log m\to+\infty\), since \(d(b)=O(e^{-b})\) for \(b\ge1\). The law of **any** label of these words in any of the allowed exteriors is within multiplicative factors \(e^{\pm\eta}\) of its law in any other exterior or mixture. This follows by integration of (1), also for randomized labels whose channel depends only on the words. The comparison remains uniform for rare labels.

**The actual fourth trace.** Let T be the symmetric positive Wilson transfer with spatial halves included and temporal gauge integrations performed, and \(B=T^t\). For reference, its one-step kernel between spatial slices x,y is
\[
 T(x,y)=w(x)^{1/2}w(y)^{1/2}\int\prod_{e=vw}
   \exp\{\beta(x_e\cdot(g_v y_e g_w^{-1})-1)\}\,dg ,
\]
where w is the spatial Wilson weight and g independent Haar site rotations. The identity follows by writing the temporal squares. The unaveraged central exponential is positive as an operator by expanding in tensor powers of the real dot product. Simultaneous site invariance gives commutation with group averaging, an orthogonal projection. Sandwiching by the spatial factors preserves positivity. The kernel is continuous, strictly positive and Hilbert–Schmidt. Gluing gives \(Z(s)=\operatorname{Tr}T^s\) for the periods used here, by kernel composition and the trace pairing of two Hilbert–Schmidt operators. In particular T is compact and all powers used in traces below have exponent at least two.

On period \(2t\) use the opposite-slice pair X,Y of density \(B(x,y)^2/N\), \(N=\operatorname{Tr}B^2\). Let \(u_x=B(x,\cdot)/\|B(x,\cdot)\|_2\), \(R_x=|u_x\rangle\langle u_x|\), \(R=E R_X=B^2/N\), \(P=\operatorname{Tr}R^2=Z(4t)/Z(2t)^2\). For a finite label i of X with law \(w_i>0\), put \(R_i=E[R_X\mid i]\). In the notation of [the earlier test, §7](drafts/tool-sweep.md), let
\[
 D_{\rm pred}=1-\sum_i w_i\lambda_{\max}(R_i),\qquad
 H=\sum_i w_i\operatorname{Tr}R_i^2/P .
\]
The first quantity is the optimal squared-affinity loss. For a prediction with square-root density v the score given i is \(\langle v,R_i v\rangle\), and a top vector may be replaced by its modulus by kernel nonnegativity.

For the labels of §2,
\[
 1\le H\le 1+\delta^2,\qquad
 \lambda_{\max}(R)\le 1-D_{\rm pred}
 \le e^\eta\lambda_{\max}(R).                                      \tag{7}
\]
Indeed \(w_iR_i(y,y')/R(y,y')\) is the probability of i on the **open** bridge of length \(2t\) with endpoints \(y,y'\). This follows by canceling the squared row norm against the marginal of X. The same conditional specification at X applies, so \(e^{-\eta}R\le R_i\le e^\eta R\) **entrywise**. The upper eigenvalue bound follows by testing with nonnegative vectors. The lower bound follows by using a common predictor. The Hilbert–Schmidt variance identity gives \(P(H-1)=\sum_iw_i\|R_i-R\|_{\rm HS}^2\le\delta^2 P\). There is no factor for alphabet size. One can add these products to a preexisting reading of unmarked flowed links with at most the same multiplicative improvement of the optimal score. Condition both bridge laws first on that reading, then compare the finer label with the coarser one by (1), since those links are exterior to the marks.

Consequently along any family with \(\eta\to0\), vanishing loss is equivalent to \(P\to1\), since \(\lambda_{\max}(R)^2\le P\le\lambda_{\max}(R)\). Small dependence has actually been proved here. The price is that the measurement leaves the full problem in the prediction loss.

**Spectral version.** In the stationary transfer chain set \(\Omega>0\) to be a unit top eigenfunction, \(\lambda>0\) its eigenvalue, \(\mu=\Omega^2dx\), \(S f=T(\Omega f)/(\lambda\Omega)\). Existence follows by compactness and replacement by modulus, then strict kernel positivity. Reversibility follows by symmetry. Given its two neighbors the middle slice has the same open-bridge law, by telescope of the ground-state factors. For centered f measurable in the grid,
\[
                      \|Sf\|_{L^2(\mu)}\le\delta\|f\|_{L^2(\mu)}.    \tag{8}
\]
The conditional density relative to the stationary grid law is within \(\delta\) of one even given the two neighbors. Subtract one and apply Cauchy–Schwarz, then condition on one neighbor. On the orthocomplement of constants the norm of the projection onto grid functions restricted to \(1_{[\rho,1]}(S)\) is at most \(\delta/\rho\), by (8), the spectral theorem and taking adjoints. In particular every unit excitation of bounded physical energy loses its projection in the limit. This includes all degeneracies simultaneously. The same argument for a whole time window gives (8) with \(Sf\) replaced by the conditional expectation of a centered function of the grid history given both outside endpoint slices, using all readings in \(\eta\).

**Range and limits.** Take any of the four rectangles with spatial lengths D or \(2D\). At fixed M the straight grid of the question has disjoint fine links in its coarse edges with \(n_j\ge\lfloor D/M\rfloor\). It is enough that M grow at most like \(D^\alpha\), \(0\le\alpha<1\), and \(\tau\le\gamma\log D\) with \(C\gamma<1-\alpha\). In fact a polynomial number of time slices or words still gives \(\eta\to0\) under the same length bound and private-link condition, since \(\beta=O(\log D)\). Every closed path, arbitrary winding and every commutator **formed from this grid** is allowed in postprocessing. This is a no-go for joint nonlinear measurements, different from restricting a linear span of functions of individual undressed paths. A winding product also tends to Haar in the stationary vacuum. The annulus of row 1642 with fixed positive endpoints times \(B^{-1/3}\) then has arbitrarily small limiting probability for sufficiently large fixed B, since Haar has no atoms at the two central points. This rejects using these shorter flow times for that comparison.

**FAILED at the proposed physical flow time.** For \(\tau=(D/M)^2/8\) at fixed M the guarantee from (3) is useless. There is no conclusion about (24) as written. Quantitatively an inverse having single-link analytic radius r and cost B as in (3) must lose enough regularity for \(n r^2/[B(1+\beta)]\) to stay bounded along a subsequence if a fixed list is to retain a nonvanishing advantage (take \(r\le1,\ B\ge1\)). This leaves open direct estimates on the forward map.

**U(1) check.** With the circle use scalar Fourier modes and (5) without conjugations. Translating the density in either sign gives (6) for the appropriate Fourier sign with no dimension factor. The same analytic argument works. Thus this suppression detects loss of spatial detail, not a mass. It cannot be used as evidence of a gap.


### 4. PROVED — a larger entrance by resolving the signs of momenta

**CITED — starting point, not a proof input.** [Half shifts](_tools/tools/half-shift.md), [sector purity](_tools/tools/half-shift-purity.md), [turned doubling](_tools/tools/turned-doubling.md) and [the 25 December scan, §15](drafts/arxiv-scan-2026-12-25.md) describe the axis exchange and a bound with strict log threshold \(21/200\), attributed there to Boston. The new step here is to weight a parity sector by the reciprocal of its **mandatory reflection multiplicity**, and to take the Fourier transform of those very weights. Its entries are positive. Thus one can use the multiplicities without paying separately for all the signed shift errors. All geometric and analytic steps used below are derived here.

For integer \(s\ge4\) at any one Wilson coupling \(\beta\ge0\), define
\[
 P_*(s)=\frac{Z(2s,2s,2s,2s)}{Z(s,2s,2s,2s)^2},\qquad
 a(s)=P_*(s)^{-1/2}-1,\quad A_0=8020/100000.
\]
The same β is used at every length in this section. Put \(u=a(s)/A_0\). Then
\[
 \boxed{\quad P_*(s)\ge6/7\ \Longrightarrow\ u\le1,\qquad
 0\le u\le1\ \Longrightarrow\
 \frac{a(2s)}{A_0}\le\frac{39}{40}u^2,\qquad \Phi(2s)\le u^2 .\quad}  \tag{9}
\]
In particular \(P_*(s)\ge6/7\) implies \(\Phi(256s)\le1/100\). No shifted partition function has to be estimated as an extra input. The required unshifted test is \(7Z((2s)^4)\ge6Z(s,(2s)^3)^2\).

#### 4.1 Geometry and symmetry

Let \(X_k\) be the s-th power of the transfer on a spatial section with k sides \(4s\), the other \(3-k\) sides \(2s\), for \(0\le k\le3\). For the step from \(Y=X_{k-1}\) to \(X=X_k\) one has
\[
             \operatorname{Tr} X^2=\operatorname{Tr}Y^4,\qquad
             \operatorname{Tr} X\le(\operatorname{Tr}Y)^2.           \tag{10}
\]
The first follows by permuting two axes of the rectangle. For the second use the side being enlarged as time. Its nonnegative transfer weights at length \(2s\) have sum of squares at most the square of the sum. Axis permutations and reversals preserve Haar and the Wilson action, since reversing a link inverts the variable and each plaquette goes to a cyclic rearrangement or inverse up to base point.

A subset v of the k long directions translates the section by \(2s\) in each of those directions. Denote the corresponding unitary by \(U_v\). For \(v\ne0\),
\[
                       \operatorname{Tr}X U_v=\operatorname{Tr}Y^2 U'
                                                                       \tag{11}
\]
for a translation involution \(U'\) on the previous section (permuting equal axes when needed). To prove it, closing the kernel integral with translated final links gives the period lattice with time generator \(w=s e_0+2s\sum_{i\in v}e_i\), spatial generators \(4s e_i\) on long axes and \(2s e_i\) on short ones. Each plaquette is counted once by gluing and translation invariance of the spatial factors. Pick \(j\in v\). Replace \(4s e_j\) by \(2w-\sum_{i\in v}4s e_i=2s e_0\). This is an integral basis change with coefficient \(-1\) on the removed generator. Reading j as time, w gives time \(2s\) and half shifts in the old time direction and the other selected axes. The new section is exactly the Y section. The same plaquette integral in this basis proves (11).

Write \(L_k=X_k/\sqrt{\operatorname{Tr}X_k^2}\), with top \(x_k=1-y_k\), remaining squared mass \(q_k=1-x_k^2\), \(\operatorname{Tr}L_k=1+a_k\). Thus \(a_0=a(s)\) and \(\operatorname{Tr} L_k^2=1\). Here and below one copy of the top is removed, chosen translation invariant by averaging a nonnegative maximizing vector. In fact the top is simple, since another real top vector orthogonal to the positive one would change sign and taking its modulus would strictly increase the quadratic form. The same proof applies on every section.

In a step use \(a,q\) for the previous parameters and \(a',q',x',y'\) for the new ones. For \(q<1/2\), put \(Q=q/(1-q)\). By (10) and the top contribution to \(\operatorname{Tr}L_{k-1}^4\),
\[
   a'\le(1+a)^2/(1-q)-1.
\]
For a nonzero shift let \(s_v=\operatorname{Tr}L_k U_v\). Equation (11) divides the signed sum of the previous **squared** weights by the square root of their sum of squares. The numerator lies in \([1-2q,1]\), the denominator between \(1-q\) and \(\sqrt{(1-q)^2+q^2}\). Hence
\[
  (1-Q)/\sqrt{1+Q^2}\le s_v\le1+Q,\qquad |s_v-1|\le Q+Q^2/2,          \tag{12}
\]
using \((1+t)^{-1/2}\ge1-t/2\) for \(t\ge0\).

#### 4.2 The gain

Resolve the spectrum also by the **unit** translations on the k long axes. These commuting finite-order unitaries preserve the finite-dimensional positive eigenspaces. Momentum labels \(p_i\) are integers modulo \(4s\), and half shifts act by \((-1)^{p_i}\). For each odd \(p_i\), \(p_i\ne-p_i\) modulo \(4s\). Reflection in that axis commutes with the transfer by the kernel formula in §3, and negates precisely that momentum. Consequently in parity sector \(b\in\{0,1\}^k\) each positive eigenvalue has multiplicity at least \(2^{|b|}\) if the sector contains it. This is a statement inside one parity sector, with \(|b|\) the number of odd coordinates. Removing the top from the zero sector only leaves the trivial multiplicity bound there.

Let \(r_b\) be the sum of the remaining weights in sector b. Any one such weight is at most \(2^{-|b|}r_b\). Write \(m=2^k\), \(\chi_b(v)=(-1)^{b\cdot v}\), \(s_0=1+a'\). By orthogonality of signs, obtained by summing each bit separately,
\[
 q'\le\sum_b2^{-|b|}r_b^2,\qquad
 r_b=m^{-1}\sum_v\chi_b(v)(s_v-x').
\]
The right hand quadratic form in the numbers \(s_v-x'\) has entry at \(v,w\)
\[
            m^{-2}\prod_{i=1}^k (1+(-1)^{v_i+w_i}/2)>0.              \tag{13}
\]
Thus it is safe to replace **all** the arguments by upper bounds on their absolute values. If \(a'\le h,\ |s_v-1|\le d\) for \(v\ne0\), replace them by \(h+y'\) at zero and \(d+y'\) elsewhere. Transforming back gives
\[
 2y'-y'^2=q'\le (B+y')^2+\big((3/2)^k-1\big)((h-d)/m)^2,
 \qquad B=(h+(m-1)d)/m.                                            \tag{14}
\]
Only the excess over the top is squared. Using just parity would give \(2^k-1\) in place of \((3/2)^k-1\). Replacing individual sector masses by sums of separate absolute errors would lose the positivity in (13).

#### 4.3 Exact budget and composition

All entries of the next table except k are divided by \(M=100000\). In each row a and q are bounds on the previous \(a_{k-1}/u,\ q_{k-1}/u^2\). The new bounds are \(a_k\le h u,\ |s_v-1|\le d u\) for \(v\ne0,\ y_k\le t u^2,\ q_k\le 2t u^2\). Use these inequalities without divisions at zero.

| k | a | q | d | h | t |
|---|---:|---:|---:|---:|---:|
|1|8020|701|709|17507|656|
|2|17507|1312|1339|39915|1352|
|3|39915|2704|2818|101203|3616|

Initially \(x_0\ge1/(1+a_0)\) since the sum of squares is one, so \(q_0<1/2\). The remaining sum is at least \(\sqrt{q_0}\). Squaring \(x_0+\sqrt{q_0}\le1+a_0\) gives \(4q_0(1-q_0)\le a_0^2(2+a_0)^2\). For \(q=701/M\) the latter is at most \(A_0^2(2+A_0)^2 u^2<4qu^2(1-q)\) for \(u>0\). Monotonicity on the left gives the first bound. At zero the initial remainder vanishes.

For propagation, the majorants \((1+a u)^2/(1-q u^2)-1\) and \(Q(u)+Q(u)^2/2\), \(Q(u)=qu^2/(1-qu^2)\), have positive-degree power series with nonnegative coefficients. Their values at one are at most h and d by the table certificate. Thus each is at most u times its table bound. Apply (14) with \(h u,d u\). Put \(F=B^2+((3/2)^k-1)((h-d)/m)^2\), using the unscaled-by-u bounds h,d. It follows that
\[
          2y'(1-uB-y')\le F u^2,\qquad F<2t(1-B-t).
\]
There is no large-root ambiguity. The top bound \(x'\ge1/(1+a')\) gives \(y'\le h/(1+h)\le2/3\), while \(B+t<1/3\). If \(y'\ge t u^2\), subtract the quadratic at \(tu^2\). The difference \(2(y'-tu^2)(1-uB-y'-tu^2)\) is nonnegative, impossible for \(u>0\). At zero the inequality forces \(y'=0\). This gives the stated bounds by \(q'=2y'-y'^2\).

Now \(L_3^2\) is the next initial list before normalization. With \(q_*=7232/M\),
\[
 a(2s)\le\frac{q_3}{1-q_3}\le\frac{q_*}{1-q_*}u^2\le(39/40)A_0 u^2.
\]
For the cube of side \(2s\) each successive doubling has purity \(\operatorname{Tr} L_k^4\ge(1-q_k)^2\), by reading one remaining \(2s\) side as time. Telescoping and using \(-\log(1-z)\le z/(1-z)\) gives
\[
 0\le\Phi(2s)
 \le\frac{2(8\cdot701+4\cdot1312+2\cdot2704+7232)}{M-7232} u^2
 \le u^2 .
\]
Finally \(7/6\le(1+A_0)^2\) and after j doublings the normalized parameter is bounded by \((39/40)^{2^j-1}\), by substitution. At \(j=7\) this is at most \(1/10\). Apply the cube inequality once. This proves (9) and its consequence. A fixed number of doublings preserves the physical-size quantifier. For a family whose available periods are bounded one must have room for these lengths or use the auxiliary tori at the same coupling.

**Kernel scope.** [Turn.lean](work/Turn.lean) and [its log](work/Turn.log) check the entry, three full rows by cleared integers, exit including seven iterations, the quadratic comparison on a common denominator, the bit-factor signs and weights, and the odd-momentum arithmetic. In Step, h denotes the new trace excess bound, y the column t above, G is \(3^k\) and the integer B stands for \(m M B\) of (14). The kernel does not formalize compact operators, torus gluing, inequalities on real spectra or analytic estimates. These are written arguments. The table and entry and exit decisions use no axioms.


#### 4.4 PROVED — strict improvement at the input size on Wilson data

At every fixed **even** \(s\ge4\) some finite positive Wilson β has \(P_*(s)=20/23\). At this β (9) applies, yet \(\Phi(s)\ge-\log P_*(s)>21/200>1/100\). Indeed \(-\log P_*(s)\) is the last term in the four-axis telescoping of \(\Phi(s)\), all other terms nonnegative by transfer positivity, and \(\log(23/20)\ge3/23\). See the witness arithmetic in [Swaps.lean](work/Swaps.lean).

Here is an argument that avoids weak-coupling saddle asymptotics. At fixed finite volume every subsequential limit of Wilson probability as \(\beta\to\infty\) is supported on flat configurations. For action at least \(\epsilon\), divide the integral bound \(e^{-\beta\epsilon}\) by \(e^{-\beta\epsilon/2}\) times the positive Haar mass of the open set of action below \(\epsilon/2\). Use compactness. On a slice take two spatial winding holonomies U,V based at the same vertex and the statistic
\[
                f=(\operatorname{sc}U,\operatorname{sc}V,\operatorname{sc}(UV)).
\]
On flat configurations U,V commute, and f agrees on opposite slices, by transporting the base point in time. Both statements follow by commuting adjacent path steps using the flat plaquettes, cancelling backtracks and using periodicity. The statistic is never zero there. If U,V have zero scalar parts, their unit imaginary parts must be parallel by commutation, so the third coordinate has modulus one. Flipping the signs of all links crossing one spatial periodic seam preserves Haar and every plaquette, and negates exactly the corresponding winding and the product. Thus the limiting marginal of f has no atom larger than \(1/2\).

In the notation of §3 at \(2t=s\), P is at most the affinity between the opposite-slice joint law and the product of its marginals. To see this, replace the reference measure by the marginal and conjugate \(B/\sqrt N\) by the change of density. The resulting kernel k is the square root of the joint density against the marginal product. Each row and column has norm one, and the operator has norm at most its Hilbert–Schmidt norm one. The fourth trace is the integral of k times the kernel of its third power, the latter at most one by the row and column bound. This proves the assertion.

The affinity is at most the square root of the product probability of \(\|f(X)-f(Y)\|\le r\), plus the square root of the joint probability of its complement, by Cauchy–Schwarz on those two sets. For each \(r>0\) the second term tends to zero on a convergent subsequence. The first has limsup bounded by its limiting closed-set expression, and then \(r\downarrow0\) gives at most \(1/\sqrt2\) by the atom bound. Compactness gives this limsup for the whole family. At zero coupling the purity is one. Continuity of the finite integrals proves the claim.

**Scope.** This separates the fixed-size tests on the true action. It makes no assertion that these witness couplings are on a prescribed trajectory. If one is allowed *any* bounded physical size and fixed enlargements, (9) is a propagation result, not a solution by weakening an existential quantifier. The reflection proof works also for \(U(1)\). It is the missing initial inequality that would have to discriminate.

#### 4.5 PROVED — what exact prediction would imply for actual correlations

The following consequence also gives a falsifier for short-flow variants of (24) without using a low-state ansatz. Suppose the rectangular \(s\times(2s)^3\) test has \(P_*(s)\to1\), for example by (7) with \(D_{\rm pred}\to0\), \(\eta\to0\). On the cube of side \(N=2^j s\), each fixed \(j\ge2\), **all** covariances of unit-bounded functions in opposite quarter-time slabs tend uniformly to zero. The functions may change with the cutoff. There is no shorter-period moment assumption.

Indeed (9) implies \(\Phi(N)\to0\). Normalize the transfer on this cube to top eigenvalue one and write \(Z=\operatorname{Tr}T^N\). Then \(\operatorname{Tr}T^{2N}/Z^2\to1\) by the nonnegative telescoping terms. Since this ratio is at most \(1/Z\), \(Z\to1\). Put \(C=T^{N/4}\), let E project onto the vacuum and \(R=C-E\). The fourth Schatten norms satisfy \(\|C\|_4^4=Z\) and \(\|R\|_4^4=Z-1\). Slab functions give insertion kernels A,B bounded entrywise in modulus by C, by integrating over each slab with fixed ends. Thus \(\|A\|_4^4\le Z\) by bounding the four kernel factors in \(\operatorname{Tr}(A^*A)^2\), and likewise for B. In \(\operatorname{Tr}ACBC\) replace both free C's by E. The error is at most \(2 Z^{3/4}(Z-1)^{1/4}\) by telescoping and four-factor trace Hölder (apply Hilbert–Schmidt Cauchy twice). The new trace is the product of the two vacuum expectations. The same comparison with the other insertion C gives the individual expectations, since \(CEC=E\). Divide by Z. This proves the claim and extends by truncation to pairs with uniformly bounded moments of order strictly above two, using Cauchy–Schwarz for the discarded tails.

In particular **any** nonvanishing limiting pair of this kind on even one of those larger cubes at the same couplings excludes vanishing loss on the starting rectangle for the entire class of §3. This implication does not identify the continuum moments on those cubes. The order of limits matters. At fixed R and M the cutoff is taken first. Taking M large afterwards cannot restore the missing advantage for this class. [Midpoint-wedge](_tools/tools/midpoint-wedge.md) motivated checking the moment hypothesis.


### 5. PROVED — a nonabelian obstruction to making a new midpoint one link at a time

This result concerns **physical time separations** and the **original Wilson law**, including its magnetic term. It is independent of the shorter-flow restriction of §2. It tests the mechanism in [commutator-law](_tools/tools/commutator-law-2026-12-25-b17.md), [bridge-swaps](_tools/tools/bridge-swaps.md) and [lagged-midpoint](_tools/tools/lagged-midpoint.md). The favorable commutator inequality for an independent central walk needs two alternative middle states whose distributions are dominated by the true conditional distribution. A potential problem is the price of enforcing this domination. It persists even if one compares **only the resulting spatial plaquettes** and integrates out all intermediate times.

#### 5.1 Statement

Use the torus of §2. Choose l distinct time slices ordered in a nonwrapping interval, with distances at least n lattice steps between successive chosen slices. Express their spatial links in a common frame by parallel transport on the straight temporal columns to one of the chosen slices. Alternatively use the raw slices directly with no alignment. At each spatial edge e apply any specified measurable map \(f_e:G^l\to G\), \(G=SU(2)\), to the tuple of corresponding links. It may depend on e, β and the mesh. Require
\[
 f_e(a g_1 b^{-1},\ldots,a g_l b^{-1})=a f_e(g)b^{-1}\quad (a,b\in G).   \tag{15}
\]
Use inversion for negative edges. Let \(\mu\) be the law of one real Wilson slice and \(\nu\) the law of this output. For each f define
\[
 c_j(f)=\int f(g)g_j^{-1}\,dg\in\mathbb R,\qquad
 \Delta(f)=1-\max_j |c_j(f)|
  =\tfrac12\min_{\sigma=\pm1,j}\int |f(g)-\sigma g_j|^2\,dg.             \tag{16}
\]
The measure here is product Haar, and the norm is the real quaternion norm. The integral is real because diagonal left multiplication conjugates the integrand. Thus \(0\le\Delta\le1\), with zero precisely for a signed copy of one input up to Haar null sets.

Let \(\mathcal P\) be any set of vertex-disjoint elementary spatial faces, all containing a common direction. Put \(k=|\mathcal P|\) and \(D_p=\max_{e\in p}\Delta(f_e)\). There are absolute positive c,C such that for \(\beta\ge1\), provided
\[
                 n\ge C(1+\beta)\log(2l)                             \tag{17}
\]
in the aligned case, the Hellinger affinity of the two **lists of plaquette actions alone** satisfies
\[
   {\rm Aff}(\mu_{\mathcal P},\nu_{\mathcal P})
       \le \exp\!\left(C k/\beta-c\sum_{p\in\mathcal P} D_p\right).    \tag{18}
\]
Here \({\rm Aff}(P,Q)=\int\sqrt{dP\,dQ}\) with any common dominating measure. For raw slices no separation beyond distinctness is required. If the indices j attaining the maxima in (16), with one choice fixed per edge, differ around a face, one may use **one** for its \(D_p\), reducing c universally. The same bounds apply as upper bounds for full affinity or any comparison retaining these actions.

Consequently, on growing fixed-physical-size boxes with \(\beta\to\infty,\ \beta=O(\log D)\) and fixed physical lags, a rule a fixed positive Haar distance from every signed copy on K links has overlap at most \(\exp(-c' K)\) for all large cutoffs, with \(c'>0\) depending on that distance. To pack the faces, assign to each such link one incident positive face in a plane containing direction 1 (choose direction 2 as partner for links parallel to 1). Each face is assigned at most its number of edges. Greedily retaining one and deleting those sharing a vertex loses only a fixed factor by bounded degree. Conversely, overlap bounded below forces mean squared distance to the nearest signed copies to be \(O(1/\beta+1/V)\) over V spatial sites. For this version pack by repeatedly taking a remaining face of greatest weight. The sum discarded per choice is at most a constant times that weight, and \(\sum_e\Delta(f_e)\) is at most a constant times the sum over assigned faces. A positive fraction of index disagreements is likewise impossible. These are necessary conditions, not a classification of successful rules.

#### 5.2 The rigidity behind (18)

Here is the step that uses the noncommuting group. Write \(H=G^l\). For f as in (15) let
\[
 (\mathcal K_f v)(x)=\int_H f(x^{-1}y)v(y)\,dy
\]
on the real Hilbert space of quaternion-valued functions, with real scalar product \(\int\operatorname{sc}(\bar v w)\). Then
\[
       \|\mathcal K_f\|_{\rm op}\le
       \max\{1/\sqrt2,\ \max_j |c_j(f)|\}.                           \tag{19}
\]

**Proof.** Left multiplication by a unit quaternion is orthogonal on four real coordinates. Thus the squared Hilbert–Schmidt norm is four. Both \(\mathcal K_f\) and its adjoint commute with right multiplication by constant quaternions and with left translations of the argument. Each positive eigenspace of \(\mathcal K_f^*\mathcal K_f\) has real dimension divisible by four. Indeed any unit v spans an orthonormal four-frame \(v,v\mathbf i,v\mathbf j,v\mathbf k\) under right multiplication and its orthogonal complement is stable under the same multiplications. If the top singular value exceeds \(1/\sqrt2\), the corresponding eigenspace therefore has real dimension exactly four.

Choose a unit v generating that eigenspace. It is continuous after taking a representative because translates of an \(L^2\) kernel are continuous in \(L^2\) (approximate by continuous functions), so both integral operators map \(L^2\) into continuous functions. The output of each satisfies \(v(x\,{\rm diag}(a))=a^{-1}v(x)\), by (15) for f and for the reversed kernel \(f^\vee(g)=f(g^{-1})^{-1}\). Hence v does also. Left translation \(v(t^{-1}x)=v(x)\rho(t)\) defines a continuous homomorphism \(\rho:H\to G\) by commutation with right constants and the one-dimensional quaternionic space. More explicitly the coefficient has unit norm by isometry, is continuous by strong continuity of translations, and composition multiplies coefficients in order. Pointwise translation now implies \(|v(x)|\) is constantly one. Normalize on the right so \(v(1)=1\). Then \(v(x)=\rho(x)^{-1}\) and \(\rho({\rm diag}(a))=a\).

The images of the factors commute pairwise and multiply onto G, so each is normal. Some image contains a noncentral element, hence all conjugates of that element. An element commuting with them all must be central. In unit quaternions, commuting with a nonreal quaternion requires the imaginary parts to be parallel or one zero, and conjugation can rotate a nonzero imaginary part to a nonparallel one. Thus every other image lies in \(\{\pm1\}\) and is trivial by connectedness. The diagonal identity makes the remaining factor exactly \(g_j\). Therefore \(v(x)=x_j^{-1}\). Substitution gives \(\mathcal K_f v=c_j(f)v\). This proves (19) including for merely measurable f. The reversed kernel is the adjoint, so its norm obeys the same bound.

**From one link to a plaquette.** Fix arbitrary values of the l input configurations around a square. Apply independent Haar site rotations to each input at its four corners. The expected action \(1-\operatorname{sc}U_p^{\rm out}\) after applying the rules is at least \(c_0 D_p\), uniformly in the fixed inputs. To see this, write the oriented input tuples as \(g_i\in H\) and the independent site variables as \(x_i\in H\), so edge i reads \(x_i^{-1}g_i x_{i+1}\), cyclically. Use \(f_e^\vee\) for a negative edge. In the fourfold integral, fix a corner and bound the two outside factors in \(L^2\) by one, leaving two middle operators. Each is \(\mathcal K_f\) followed in its output by a left translation of the argument, since \(x^{-1}g_i y=(g_i^{-1}x)^{-1}y\). Cauchy–Schwarz bounds the absolute expected scalar part by the product of their norms. Choose the initial corner so a maximizing edge is a middle factor. By (19) the expectation is at most \(\max(1/\sqrt2,1-D_p)\), which proves the claim.

If the chosen indices disagree and \(D_p\le1/128\), replace each output by the corresponding signed copy. The absolute change in the expected scalar part is at most \(\sum_{e\in p}\sqrt{2\Delta(f_e)}\le1/2\), by telescoping products of unit quaternions and the Haar marginal on each oriented tuple. The replaced scalar part has mean zero. For each input index used, its selected edges form a proper subset of the cycle, hence a forest. The rotated variables on a forest are independent Haar by integrating leaf rotations successively. Different inputs have independent rotations. This proves the stronger claim, using the original bound with \(D_p>1/128\) otherwise.


#### 5.3 How the rotations and small original actions are obtained

**Temporal transports.** For raw slices we may insert independent Haar rotations at every vertex on every input slice by gauge invariance of the full law. For straight time alignment, condition on all spatial links. Also fix all temporal links away from the four columns of a selected face. In each of the four columns take the products over the consecutive intervals between observation times. Apply (1) at flow time zero to these \(4(l-1)\) words. This usage in the time direction is legitimate because at zero time (3) uses just the local Wilson action, with bounded incidence in all directions. The intervals have disjoint links. Even though neighboring columns interact, their joint density against independent Haar is at least
\[
                (1-d(c n/(1+\beta)))_+^{4(l-1)} .
\]
For a large enough absolute C in (17) this is at least one half by the exponential series bound and the product inequality. Taking partial products or inverse partial products away from the chosen reference time converts the independent reference law into independent Haar rotations of the other slices at each site, by triangular invariance. One reference slice has identity rotations. Applying an additional common independent rotation at each site does not change the output plaquette action by (15), and produces fully independent rotations including the reference slice. Hence the conditional mean action is at least \(c_0 D_p/2\) by §5.2. This minorization uses no independence assumption on the Wilson path.

Write \(d_p=1-\operatorname{sc}U_p\in[0,2]\), \(S_{\mathcal P}=\sum_{p\in\mathcal P}d_p\). On this interval \(1-e^{-x/2}\ge(1-e^{-1})x/2\). The conditional upper bound for \(e^{-d_p^{\rm out}/2}\) is thus \(1-c_1D_p\). All other selected output plaquettes are fixed in this conditioning because their columns are disjoint. Apply the bound one face at a time under the original law. This gives
\[
                         E_\nu e^{-S_{\mathcal P}/2}
                  \le \exp(-c_1\sum_{p\in\mathcal P}D_p).            \tag{20}
\]

**Opposite bound for the target law.** I use the common-direction argument of [plaquette-moments](_tools/tools/plaquette-moments.md) and [its calculation, §§1–2](_tools/work/2026-12-25/b08/wilson-packets.md), with the following proof for rectangles. For \(b>0\) let \(C_b\) be convolution by \(e^{-b(1-\operatorname{sc}g)}\) and \(a(b)\) its integral. I claim in quadratic-form order
\[
                 0\le C_c\le(b/c)^{3/2}C_b,\qquad 0<c\le b.
\]
Indeed the convolution projections have kernels \(nD_{n-1}(xy^{-1})\), \(n\ge1\). To check the assertion about projections, convolve two of the central polynomials, average the axis of the integration variable as in §2.2 and integrate the angles by sine orthogonality. Their products are zero for unequal n and the same kernel for equal n, and they are self-adjoint. The central expansion of the exponential is complete in radial \(L^2\) by the ordinary sine basis after multiplication by \(\sin v\). Thus the convolution comparison follows coefficientwise.

For detail put \(I_j(b)=\sum_{r\ge0}(b/2)^{2r+j}/(r!(r+j)!)\). This is the j-th complex Fourier coefficient of \(e^{b\cos v}\) by expanding two exponentials. The projection coefficient of \(C_b\) is
\[
 e^{-b}(I_{n-1}-I_{n+1})/n=2e^{-b} I_n/b,
\]
by the sine product and subtraction of the series. The coefficient divided by \(a(b)\) is \(I_n/I_1\), a product of nonnegative increasing adjacent ratios. Indeed \(I_{j+1}/I_j=(\log(b^{-j} I_j))'\) by differentiation. Up to a positive scalar \(b^{-j}I_j\) is \(\int_{-1}^1 e^{bx}(1-x^2)^{j-1/2}\,dx\), as the odd moments vanish and integration by parts gives successive even moment ratio \((2r+1)/(2r+2j+2)\), matching the series after the factorials. The second logarithmic derivative is a variance. Finally \(b^{3/2}a(b)\) increases by substituting \(u=b(1-x)\) into the Haar integral. Its integrand becomes a positive constant times \(e^{-u}\sqrt{u(2-u/b)}\) on \([0,2b]\). This proves the claim.

Read the common spatial direction as time of length r. Lower just the marked couplings from β to \(\beta-1/2\), so each new one-step transfer \(T_i\) uses the corresponding tensor of convolutions, gauge projection and spatial halves of §3. Tensor order follows by replacing one positive factor at a time. The convolutions commute with the gauge projection by left and right invariance. Sandwiching gives \(0\le T_i\le A_i T\), with \(A_i=(1-1/(2\beta))^{-3k_i/2}\) if \(k_i\) faces were changed at that step. One cannot multiply these operator inequalities. Instead
\[
 |\operatorname{Tr}\prod_i T_i|\le \prod_i(\operatorname{Tr} T_i^r)^{1/r}
 \le(\prod_i A_i)\operatorname{Tr} T^r .
\]
The last step is min–max. For the first, in finite dimension the product of the largest j singular values of a product is bounded by the product of the corresponding j-fold products for the factors, by operator norms on exterior powers. Thus the sum of positive parts of the log singular values above any real level is bounded by the analogous sum for the componentwise products (maximize prefix sums after subtracting the level). Integrating these inequalities in the level t against \(e^t dt\) gives trace norm comparison, since \(\int_{-\infty}^x(x-t)e^t dt=e^x\). Zero values contribute zero. Apply scalar Hölder to the componentwise products. Finite rank spectral truncation of each factor converges in Hilbert–Schmidt norm, sufficient for the traces of products by pairing two such factors and bounding the rest in operator norm. Thus the same proof covers these compact operators.

Dividing by the original partition function proves
\[
                    E_\mu e^{S_{\mathcal P}/2}
         \le (1-1/(2\beta))^{-3k/2}\le e^{C k/\beta}.               \tag{21}
\]
Apply Cauchy–Schwarz to the square root of the product of the two densities with weights \(e^{\pm S_{\mathcal P}/2}\). Equations (20)–(21) give (18). Marginalizing can only increase affinity, by conditional Cauchy–Schwarz. This completes the proof.

#### 5.4 What fails in the proposed commutator gain

Put \(l=3\), \(x,y,z\) the three aligned values at one edge, and \(a=x^{-1}y,\ b=y^{-1}z\). The two alternative midpoint rules of the walk are
\[
         F(y)=xy^{-1}z=xb,\qquad
         F^{-1}(y)=zy^{-1}x=xaba^{-1}.
\]
Both preserve the two-step endpoint. For a free walk on the group with two independent identical central increments, the increment pairs \((b,b^{-1}ab)\), \((aba^{-1},a)\) have the original law by centrality and the maps are inverse. In particular this works for the electric factor. The difference between the two outputs contains the commutator \(b^{-1}aba^{-1}\).

**PROVED.** For each of the two rules and **even for \(F^{\pm2}\)**, acting on K specified links and leaving the rest alone, the output plaquette law has exponentially small overlap with the true midpoint on the boxes just described. This allows different choices of these four powers at different links. Each rule satisfies (15) and has a fixed strictly positive \(\Delta\). For a proof, all send the identity input to the identity, so cannot be negative copies by continuity. At \((x,y,z)=(\mathbf i,1,\mathbf j)\) the first two outputs are \(\mathbf k,-\mathbf k\), and their respective iterates are both \(-1\). None is an input. By continuity any disagreement holds on a positive-Haar open set. These evaluations are kernel checked in [Swaps.lean](work/Swaps.lean) ([log](work/Swaps.log)). Apply (18) and the packing argument. This gives a nonabelian effect on the true law in a direction adverse to the comparison.

For endpoint-preserving moves, let a subprobability of the original triples be retained with true conditional midpoint domination both before and after the prescribed move. More precisely use the true endpoint distribution and, given those endpoints, a submeasure of the true midpoint law, with transformed marginal also dominated by that law. Its total mass is bounded by the integral of the minimum of the true and transformed plaquette densities, which is at most their affinity. The implication also holds when the input is a submeasure of the full path law and domination of the output is requested only for the plaquette list. If a deterministic rule is chosen adaptively among N such rules, split the retained measure by choice. Each part still has the two dominations, so the bound becomes \(N e^{-c' K}\) if every choice changes at least K links by the indicated powers. In particular a menu with \(\log N=o(K)\) gives vanishing common mass for \(K\to\infty\). For a bounded probe the integrals of squared differences on those retained triples are at most four times the squared sup norm times this mass. They cannot yield a fixed positive fraction of a variance or endpoint difference bounded away from zero. The argument is about submeasures under these moves. It does not bound all possible couplings between the same endpoints.

**U(1) breaks the theorem.** The rule \(xy^{-1}z\) is itself a homomorphism, equivariant and not a signed coordinate. Three independent pure gauges give another pure gauge. In the circle version the two rules coincide and \(F^2\) is the identity, with overlap exactly one. The normal-subgroup step of (19) has failed. No dimension-specific infrared conclusion is drawn from (18). The same local obstruction can occur in five dimensions.

**Limits.** A gauge choice determined jointly by the spatial links, an interpolation that changes the adjacent links using plaquette information, or a transfer on spatially smoothed variables need not have the Haar comparison of §5.3 or the pointwise form (15). A fixed finite set of local changes might be iterated with a new estimate. The theorem excludes the simultaneous inexpensive rule on a growing set. It does not exclude correcting a proposal by a spatially interacting map.


### 6. PROVED — even choosing where to swap after seeing the field

For the finite alphabet of rules \(I,F,F^{-1},F^2,F^{-2}\) of §5.4 the actual affinity bound can be made \(\exp(-c K\log\beta)\) for a fixed pattern on K changed links at large β. This pays for adaptive choice on a positive fraction of the lattice. It also permits **arbitrarily long spatial Wilson flow on each input and on the target** if K is a positive fraction of the spatial volume. Here the rule acts on the resulting fine links. This is a statement about recombining flowed fields. It does not say that all measurements of those fields lose information.

**Polynomial small values.** For a touched face the output action in the Haar rotation experiment of §5.2 is a nonnegative real polynomial of fixed bounded degree in the coordinates of the site quaternions. Its mean is bounded below by an absolute positive number by (19) and the finite list of nonprojection rules. The input links are arbitrary parameters in a compact set. Uniformly in them,
\[
             \Pr_{\rm rotations}(d_p^{\rm out}\le r)\le C r^a
                       \quad(0<r<1)                                  \tag{22}
\]
for some \(a>0\). To see this, parametrize each three-sphere by ordinary spherical angles on their full intervals. Haar has bounded density relative to angle Lebesgue measure, by the area factors \(\sin^2\theta\sin\varphi\). The polynomial becomes a trigonometric polynomial of bounded degree in a fixed number of angles. Some Fourier coefficient has modulus bounded below by a positive constant, since its sup on the full angle torus dominates its mean on the sphere and the number of coefficients is bounded.

Here is the elementary sublevel argument. For degree at most \(d\ge1\) in one variable with one coefficient of modulus at least h, multiply by \(e^{id\theta}\). On a set of length L where the modulus is at most r choose \(2d+1\) points at mutual circular distance at least \(L/(4(2d+1))\), greedily deleting arcs. The chord distances are bounded below by a constant times that length. Interpolating the degree-\(2d\) polynomial at these points bounds each coefficient by \(C_d r L^{-2d}\), by the product denominators in the interpolation formula. For more variables, use a last-angle coefficient whose polynomial in the other angles contains the specified large Fourier coefficient. Where this polynomial has modulus below \(\sqrt r\) apply induction. Else apply the one-variable estimate with \(h=\sqrt r\). Both bounds have a positive power, proving (22).

The straight-column upper comparison in (1) costs a bounded factor on the four columns under (17), so (22) holds conditionally on all spatial links and all other columns. For the raw version use independent rotations as before. For the flowed version first condition on the original spatial configurations. Spatial flow commutes with gauge changes because its potential and metric are invariant. Thus we can use any resulting flowed fields as the fixed inputs to the same rotation calculation. Using \(r=\beta^{-1/2}\) in (22), the conditional expectation of \(\exp(-\beta d_p^{\rm out}/2)\) is at most \(C\beta^{-a/2}+e^{-\sqrt\beta/2}\). Iteration on disjoint faces gives
\[
                    E_\nu e^{-\beta S_{\mathcal P}/2}
                         \le (C'\beta^{-a/2})^k .                     \tag{23}
\]
By the proof of (21) at coupling reduction \(\beta/2\) the corresponding positive exponential moment on the raw target is at most \(2^{3k/2}\). Cauchy–Schwarz as before proves the asserted stronger bound.

**Flowed target.** Write V for the spatial volume. For the whole original spatial action \(S_{\rm sp}\), separating the three orientations by ordinary Hölder and using the same common-direction bound gives
\[
                     E e^{\beta S_{\rm sp}/6}\le e^{C V}.             \tag{24}
\]
The same holds after arbitrary deterministic spatial flow time since the action decreases with derivative minus the squared gradient norm. In (23) replace the exponent coefficient \(\beta/2\) by \(\beta/6\), which changes only the exponential term in the proof. Now bound the positive exponential moment over the selected output-test faces on the target using (24) for the entire slice. This gives affinity at most \(\exp(C V-c K\log\beta)\). The input and target flow times need not agree.

There are at most \(5^{3V}\) patterns. Fix any \(\epsilon>0\) and allow even randomized field-dependent choices with at least \(\epsilon V\) changed links. Sum the retained-mass bound of §5.4 over the patterns. The mass is at most
\[
                     \exp(C' V-c\epsilon V\log\beta)                 \tag{25}
\]
for all sufficiently large β. In applying this, the initial data must be sampled under the true law or a submeasure of it. The target domination can even be imposed on the joint list of **all** spatial plaquette actions rather than on the fields. The test set of faces may then be selected separately for each deterministic pattern. If the number of changes is unrestricted, (25) bounds the part of the retained measure making at least \(\epsilon V\) changes. In particular a coupling with constant accepted mass cannot change a nonvanishing fraction of links this way as the cutoff is removed.

**Difference from §2.** In §2 the long product itself approaches Haar under a bound on the inverse flow. Here the independent rotations are supplied by actual temporal transports, or by exact gauge invariance. They are available no matter how rough the inverse spatial flow becomes. The failure is under the magnetic plaquette test on the proposed output.


### 7. PROVED — what a fixed spatial neighborhood buys

There is a wider rigidity statement for genuinely spatial rules. It specifies their action **on flat inputs** and quantifies the remainder. Let a fixed continuous translation-equivariant rule of finite radius on the cubic spatial lattice make one \(SU(2)\) connection from l connections. One rule for each positive direction is allowed. Require covariance under simultaneous site gauge transformations, including on nonflat inputs. Use a fixed l. Take growing spatial tori, all side lengths tending to infinity, \(\beta\to\infty\), and the time sampling as in §5 with (17) or with raw slices. Each input and the target may first undergo its own arbitrary spatial Wilson flow. For fixed rules there is the following dichotomy.

* Either the overlap with the target is at most \(e^{-cV}\) at all sufficiently large cutoffs, detected by the spatial plaquette actions alone,
* or there is a **single** input index j, one central sign \(\sigma_i\) per direction, and a local site gauge transformation \(\Gamma\) depending on the input fields, such that on every flat input tuple the output on \(e=(v,w)\) of direction i is
\[
               \sigma_i\Gamma_v^{-1} U^j_e\Gamma_w.                 \tag{26}
\]
Here flat means all elementary plaquettes are the identity. The second conclusion need not exclude the first. If the rule is Lipschitz, in case (26) the expected mean squared chord error from the right hand side on the actual inputs is \(O(1/\beta)\), with a constant depending on the rule. This last statement is per link. It is not an estimate on a macroscopic product.

#### 7.1 Failure to preserve flatness is exponentially visible

Suppose there is a pure-gauge tuple \(U^a_{vw}=(g^a_v)^{-1}g^a_w\) on the infinite lattice at which the rule produces a nonidentity plaquette. Fix a finite cubical patch containing every input read in that plaquette. Continuity gives an open neighborhood on which the output action there exceeds a fixed positive b. With iid Haar frames on the vertices of each input, completely flat inputs on this patch have a fixed positive probability of that neighborhood, since any flat field on a box is a pure gauge. The same lower bound with a smaller constant holds for all inputs with all patch actions sufficiently small. Indeed the product of rotations is an isometry on individual links. Compactness gives uniform proximity to a flat tuple as the maximum face action goes to zero, and smaller open frame neighborhoods have positive Haar measure. For simultaneous rotations of all inputs the output action is unchanged. Therefore the one-fixed-frame argument of §5.3 still works. In the aligned case the lower bound on the product density for the finitely many columns in the patch is positive under (17) with C sufficiently large. Taking C from §5.3 with \(d(c n/(1+\beta))\) bounded strictly below one suffices for fixed patch and l.

Pack at least \(c_R V\) vertex-disjoint translates of the patch, by a rectangular grid with stride larger than its diameter. With probability \(1-e^{-cV}\) at least half the patches have sufficiently small input actions on every face for every input. Otherwise some input has total action at least a fixed multiple of V, ruled out by (24) and Markov, then union over l. Conditional on the spatial configurations the good patches are fixed, since actions are frame invariant. Integrating the column or independent rotation variables patch by patch as in (20) shows that the expected exponential of minus half the sum of the tested output actions is at most \(e^{-c'V}\), including the probability of the bad event. By (24) and concavity the target positive exponential moment with coefficient one half is at most \(e^{C V/\beta}\) for large β. Cauchy–Schwarz proves the first conclusion. This argument costs a constant depending on the fixed radius and neighborhood. It has no uniformity as the spatial radius grows.

#### 7.2 Classification on pure gauges

Assume now that every pure-gauge tuple on \(\mathbb Z^3\) gives a flat output. At the all-identity input the output in direction i is a constant \(\sigma_i\) by translation equivariance, central by applying the same rotation at every site. Divide out these signs. Call the resulting edge variables \(B_{vw}(g)\), where \(g_v\in H=G^l\) are arbitrary site data for the input pure gauges. They are identity at the constant identity configuration.

First let g differ from identity only on a finite set. There is a unique potential \(h_v(g)\in G\), equal to one outside a large box, with \(B_{vw}=h_v^{-1}h_w\). Indeed transport from outside the box is independent of path. A closed lattice path reduces by exchanging neighboring steps along different axes and canceling inverse pairs. The exchanges use only square flatness. The exterior of the box is connected. This also gives uniqueness.

In fact \(h_v\) is local. Changing just one site z changes the edges B only in a fixed-radius cube about z, enlarged once to include both endpoints. If v is outside it, one can join v to infinity avoiding the cube, so \(h_v\) is unchanged. Single-site replacement now shows that \(h_v\) depends only on a fixed cube about v. It is continuous, since for the input truncated to that cube one fixed finite path suffices. It is translation equivariant by uniqueness. Extend by locality to all g. All finite local identities just proved persist, by setting the data to identity sufficiently far away. If b is a site gauge field on the output, then
\[
                 h_v(g\,{\rm diag}(b))=h_v(g)b_v .                   \tag{27}
\]
First prove this for finite supports by covariance and uniqueness with the exterior normalization, then extend by locality.

For constant \(a\in H\), \(g\mapsto ag\) leaves all input edges unchanged. Thus \(h_v(ag)h_v(g)^{-1}\) is the same at every vertex. This value is independent of g, since it is given by local functions in disjoint neighborhoods at two sufficiently distant vertices and those neighborhoods can be specified independently. Write it as \(\rho(a)\). Applying two changes in succession makes \(\rho:H\to G\) a continuous homomorphism. Evaluate (27) at constant data to obtain \(\rho({\rm diag}(b))=b\). Exactly the normal-subgroup argument in §5.2 makes \(\rho(a)=a_j\) for a single j.

Now \(\Gamma_v=(g_v^j)^{-1}h_v(g)\) depends only on local input **edges**. Indeed it is unchanged by constant left multiplication in H. Recover the local site data after setting the value at v to one, by using fixed tree paths within the cube from v to each site. This same prescription defines \(\Gamma_v\) on arbitrary inputs. A simultaneous gauge change sends the tree transports to their left translate by the inverse gauge at v and their right translates by the gauges at their final vertices. The homomorphism law and (27) give \(\Gamma_v\mapsto b_v^{-1}\Gamma_v b_v\). Substituting \(h_v=g_v^j\Gamma_v\) proves (26). Every flat torus patch smaller than the periods lifts to this pure-gauge calculation, even in the presence of nontrivial global holonomies.

#### 7.3 Error and a further conditional exclusion

If the rule is Lipschitz, the construction by finite paths makes \(\Gamma\) Lipschitz as well. For an edge take a box containing both local constructions. In tree gauge each nontree link differs from identity by at most the sum of \(|1-U_p|\) over a fixed filling of its tree loop, counting multiplicity. This follows by the same adjacent exchanges, since conjugation and two-sided translations preserve chord distance. Thus the squared discrepancy from (26) is bounded by a fixed constant times the sum of input actions over that box, by Cauchy–Schwarz and \(|1-U_p|^2=2d_p\). Sum over edges. Each input action is used a bounded number of times. The expectation of each total spatial action is \(O(V/\beta)\) by Jensen in (24), proving the claim.

If the mean action **per spatial site** after the chosen input smoothings is \(o(D^{-2})\) on cubes of spatial size comparable to D, then any fixed collection of deterministic paths of length \(O(D)\) has output products tending in squared mean to those of (26). Indeed the local bound is uniform in position by spatial translation invariance of the input actions. Telescope the product and use \((\sum_e d_e)^2\le L\sum_e d_e^2\) on L chord errors. For contractible closed paths the signs cancel and the site gauge drops out of traces. This is a conditional exclusion of genuinely new macroscopic loop data even after using a fixed spatial neighborhood. I do **not** know the \(o(D^{-2})\) estimate for the proposed physical flow. At the proved \(O(1/\beta)\) level this path argument fails. Also a rule can copy a different input time. Neither case proves vanishing midpoint variance.

**Why the hypothesis on the group matters.** In \(U(1)\), \(h_v(g)=g_v^1(g_v^2)^{-1}g_v^3\) satisfies the same diagonal law, is local and gives a flat output on all flat inputs. Its constant-left homomorphism is not a projection. On a torus its winding is the corresponding mixed winding, which a periodic site gauge cannot change. In \(SU(2)\) the obstruction is the normality and centralizer argument, not an assumption about an infrared flow.


### 8. PROVED — a complementary obstruction at one lattice step

Does restricting the commutator argument to the elementary electric updates avoid the physical-lag result? At this scale the temporal transports can be very far from Haar. The following estimate uses a mixed difference of the **magnetic** action under the actual tilt.

Use three consecutive unflowed slices in the common temporal frame, with time period at least four. Keep the endpoints fixed by the moves. For any fixed pattern of \(F^{\pm1},F^{\pm2}\) from §5.4 on \(K_1,K_2\) links respectively, let P be the full Wilson law and Q the law with this change of the middle slice. For \(\beta\ge1\),
\[
         {\rm Aff}(P,Q)\le \exp[-c K_1-c K_2/(1+\beta)].             \tag{27a}
\]
Here the affinity is **also** the endpoint-average of conditional midpoint affinities on the triples in the common temporal frame. To see this, the frames can be set by a vertex change fixing both intervening temporal layers to identity, retaining the original temporal variables as coordinates. This preserves reference Haar by invariance conditional on those variables. In the new coordinates, only the factor
\[
             \exp\{\beta\sum_e(x_e\cdot y_e+y_e\cdot z_e)
                        +\beta\sum_{p\ {\rm middle}}\operatorname{sc}U_p(y)\}
\]
depends on y. Equivalently one can transport the endpoint slices into the middle frame and transform their other incident links as well. Each rule preserves Haar on y given x,z, and the sum of the two dot products at that link is unchanged. For F this follows by interchanging the two scalar parts of the increments up to conjugation, and hence holds also for inverses and powers. The likelihood ratio thus depends only on the three aligned slices. Their endpoints have the same law under both measures. This proves the affinity assertion by disintegration.

**Independent variables for testing the ratio.** We can use the inverse pattern to express the Q density on the original variables, with the powers still in the same four-element list. Around each chosen changed spatial link e pick an incident middle square and one other link f of that square. Thin the chosen links so their patches and all plaquettes meeting the patches are mutually disjoint in spatial projection, losing a bounded factor by bounded degree. For unequal weights take the largest remaining weight first, with weights one for a single power and \(1/(1+\beta)\) for a double power. This retains a fixed fraction of the sum. In each patch free two variables, an endpoint link on e and the middle link on f. Denote them by X and Y. Use the first endpoint on e for F, its inverse or \(F^2\), and the last for \(F^{-2}\). Condition on everything else. The P density on each pair is a **product**, since no face meets both variables. Each coordinate has density proportional to \(\exp(\kappa u\cdot x)\) on the unit sphere, \(0\le\kappa\le6\beta\), by the six incident faces. The special frame choice changes no such linearity. Under both P and Q the different pairs are conditionally independent of one another by the separation.

Within one pair the only term in the conditional log likelihood ratio involving both X and Y is
\[
                          \beta\, L(X)\cdot OY,                     \tag{28}
\]
where O is orthogonal on \(\mathbb R^4\). Indeed only the marked middle square can contain both spatial edges, and at f every rule with fixed endpoints is orthogonal in the middle variable. Inversion, fixed multiplications and reading the other two edges are orthogonal changes. For a single power L is orthogonal. For \(F^2(y)=x z^{-1} y x^{-1}z\), up to fixed orthogonal changes \(L(X)=X b X^{-1}\), with \(b=z_e^{-1}y_e\). For \(F^{-2}\) exchange x,z. Write \(a=1\) for a single power and \(a=|\operatorname{Im} b|\) for a double power.

**Uniform loss on the pair.** For two iid copies of each variable under this conditional P, with all four draws independent, there is an absolute probability lower bound for
\[
       \beta |(L(X)-L(X'))\cdot O(Y-Y')|\ge c a.                    \tag{29}
\]
For a proof, put \(r=(1+\kappa)^{-1/2}\) at each coordinate and take any maximizer u of its density. Each chord ball of radius \(\epsilon r\) about \(u\cos(r/4)\pm v\sin(r/4)\), with v a unit tangent, has probability bounded below depending only on fixed small \(\epsilon\). Its Haar volume is bounded below by \(c_\epsilon r^3\), the density before normalization after factoring out \(e^\kappa\) is bounded below there, and the integral is at most \(C r^3\) by integrating \(e^{-\kappa(1-\cos t)}\sin^2t\) on \([0,\pi]\).

In the orthogonal case the two tangent spaces after the transformations have a common unit direction, being three-planes in four dimensions. Choose the two tangents to give the same direction. In the conjugation case write the two X centers as \(\exp(\pm w r_X/4)u_X\) with w unit imaginary. Their images have difference \(2\sin(r_X/2)\,w\times \operatorname{Im}(u_X b u_X^{-1})\), up to a fixed isometry. Its direction can be any in a two-plane at magnitude comparable to \(a r_X\), by choosing w perpendicular to that imaginary part. This plane still intersects the Y three-plane in a line. The case \(a=0\) is immediate. At the selected centers the absolute pairing is therefore at least \(c a r_X r_Y\). Perturbing into the balls loses at most \(C\epsilon a r_X r_Y\) since conjugation of b has Lipschitz constant at most \(2a\), the scalar part being constant. Take \(\epsilon\) sufficiently small. Finally \(\beta r_X r_Y\ge\beta/(1+6\beta)\) is bounded below. This proves (29).

The four-corner difference of the log density ratio is exactly the signed expression in (29). All one-coordinate terms and the normalizer cancel. At least one corner therefore has absolute log ratio at least \(ca/4\) with the stated probability. Every corner has the conditional P law by independence. By a union bound and \(0\le a\le1\) the expectation of \((1-\sqrt{dQ_{\rm pair}/dP_{\rm pair}})^2\) is at least \(c'a^2\), since either sign of a log discrepancy of that size costs at least a constant times \(a^2\). The conditional affinity is at most \(1-c''a^2\).

**Averaging the conditioning data.** Multiply these bounds across pairs. Disintegrate the affinity and apply Cauchy–Schwarz against the two exterior laws. This bounds its square by \(E_P\prod_e(1-c''a_e^2)^2\) over the retained patches, reducing \(c''\) below one if necessary. For a double power the middle variable \(y_e\) determining \(a_e\) was not among the freed variables. Under P, given all but this one middle link, it has again a tilt of size at most \(6\beta\). Its conditional expected squared imaginary part after the fixed translation is at least \(c/(1+\beta)\). For example take two opposite tangent displacements as in (29), choosing the translated tangent in the imaginary three-plane. The translated centers differ in imaginary part by at least \(c r\), so one of the two balls supplies the claimed second moment. Integrate one such link at a time. The other \(a\)'s are unchanged. This gives (27a) after restoring the packing factor.

Thus even the pair of alternative orders with the common original midpoint omitted, whose relative map is \(F^2\), loses overlap on \(K_2\gg1+\beta\) links. For \(U(1)\) the conjugation differential is zero, and there is no two-plane in (29). The one-step argument needs no small-plaquette or independence hypothesis on the full Gibbs state. It does not cover intermediate lags by interpolation.


### 9. PROVED — which bounded measurements suffice, with no shorter period

I combined [slice-compression](_tools/tools/slice-compression.md) from the new set with the earlier [return-direction](_tools/tools/return-direction.md) and [event-factorization](_tools/tools/event-factorization.md). The first asks for a norm over **unit variance** tests and charges a trace at half the period. Both costs can diverge or stay large solely because of rare states. Here is a different version with **unit bounded** tests, or one averaged bit, and only periods at least as long as the given one. It gives a necessary and sufficient split for the prediction question under its uniform finite-alphabet quantifier.

Use §3 at \(2t=s\ge4\) with even t, other periods fixed. In this section write \(M=B/\sqrt N,\ R=M^2,\ p_i=a_i^2\) in decreasing order for the squares of the eigenvalues \(a_i\) of M. Denote the marginal law by \(\nu(dx)=r(x)dx,\ r=M^2(x,x)\), the joint law by \(\mathbb P(dx\,dy)=M(x,y)^2 dx\,dy\), and its conditional expectation operator by K. Write \(F_x=R_x\) in the real Hilbert space of symmetric Hilbert–Schmidt operators. For the label of §3 let E be conditional expectation under \(\nu\) onto the label, J projection onto constants, \(Q=I-E,\ L=E-J\). All three \(Q,L,I-J\) are orthogonal projections killing constants. Define
\[
 \begin{split}
 D_A&=E_\nu\|AF\|^2,\qquad
 U_A=\sup_{S\ {\rm measurable}}\langle A1_S,K A1_S\rangle_\nu,\\
 C_A&=\mathbb E_g\langle A s_g,K A s_g\rangle_\nu,\qquad
 s_g(x)=\operatorname{sign}g(F_x)
 \end{split}                                                       \tag{30}
\]
for any of those three A, with a common independent isonormal Gaussian g on the two sides. Thus \(U_Q\) tests an event after subtracting its probability inside each label at each end. \(U_L\) is exactly the largest covariance of a single label event at the two ends. Indeed a conditional probability is the integral of its level-set indicators on the labels. Convexity of the K quadratic form (proved below) gives one direction, and taking the event on the labels gives the other. The variances are
\[
 D_Q=1-PH,\qquad D_L=P(H-1),\qquad D_{I-J}=1-P.
\]
This follows by orthogonal projection since \(\|F_x\|=1\) and \(E_\nu F=R\).

For any d put \(q_d=\sum_{i>d}p_i\),
\[
 W_d=\tfrac12\left((\textstyle\sum_{i\le d} a_i)^2+\sum_{i\le d}p_i\right)
                 -\sum_{i\le d} p_i^2\le (d+1)/2 .
\]
Then
\[
 \boxed{\quad D_A\le 2q_d+\sqrt{W_d(\pi/2) C_A},\qquad
  0\le C_A\le4U_A,\qquad U_Q\le\sqrt{D_Q}.\quad}                       \tag{31}
\]
In the last bound one can also use \(I-J\) for Q. No smaller torus is needed to control the tail. Put
\[
 T_n=\operatorname{Tr}\,R(I-R)^n
  =\sum_{j=0}^n(-1)^j {n\choose j}
             \frac{Z((j+1)s)}{Z(s)^{j+1}},\qquad
 q_{2n-1}\le 2T_n,\qquad T_n\le q_d+d/(n+1) .                        \tag{32}
\]
Here \(n\ge1\), only the time length changes. These follow from the eigenvalue expansion, \(p_i\le 1/(2n)\) for \(i\ge2n\), \((1-p_i)^n\ge1-np_i\), and \(x(1-x)^n\le1/(n+1)\) on \([0,1]\). This alternating sum is an identity, with no assertion that numerical subtraction is a stable way to use it.

#### 9.1 Proof of (31)

For every fixed lattice there are no pointwise integrability problems. Use the continuous kernel of \(T^{t/2}/N^{1/4}\) to represent M as a Gram kernel. In spectral coordinates its feature vector is \(u_i(x)=\sqrt{a_i}\phi_i(x)\), with \(\phi_i\) orthonormal eigenfunctions. Indeed the coefficients of the representing row are obtained by applying that square root to \(\phi_i\), and the null space gives zero almost everywhere by a countable basis. Squared norms are bounded by compactness, and r is bounded away from zero at this cutoff. In the symmetric square put \(z(x)=u(x)\otimes u(x)/r(x)\). Then
\[
 \langle z(x),z(y)\rangle=\frac{M(x,y)^2}{r(x)r(y)},\quad
 w=E_\nu z=\sum_i a_i e_i\otimes e_i,\quad
 \|w\|=1,\quad \langle z(x),w\rangle=1 .
\]
Thus K is positive with quadratic form \(\|E_\nu fz\|^2\). It is a contraction by conditional Jensen. Use an orthonormal basis indexed by \(j=(i,k),\ i\le k\), off-diagonal elements symmetrized with factor \(1/\sqrt2\). In that basis \(F_j(x)=\sqrt{b_j}z_j(x)\), \(b_j=a_i a_k\).

For \(g_j=E_\nu[(A z_j)z]\) one has \(g_j\perp w\) and \((g_j)_j=\|A z_j\|_2^2\) since A is an orthogonal projection. Therefore
\[
 \sum_{i\le k\le d} b_j\|A z_j\|_2^2
 \le\sqrt{\sum_{i\le k\le d} b_j(1-w_j^2)}
        \sqrt{\sum_j b_j\|g_j\|^2}
 =\sqrt{W_d\, E_{\mathbb P}\langle AF_X,AF_Y\rangle}.
\]
The omitted sum costs at most the expected squared norm of the omitted part of F by contraction. If h is the squared norm of the first d coordinates of the normalized row of M, this cost is \(E_\nu(1-h^2)\le2E_\nu(1-h)=2q_d\). Zero modes may be appended freely.

For the Gaussian take a countable independent standard normal series in the Hilbert basis, converging in joint mean square by unit norm. For fixed unit vectors the probability of different signs is their angle divided by \(\pi\), by uniform direction in the plane. Thus their sign correlation is \(2/\pi\) times the arcsine of their inner product. The arcsine power series has nonnegative coefficients and first coefficient one, by expanding its derivative and integrating, with finite sum \(\pi/2\) at one. Each positive integer power of the Gram kernel is the Gram kernel of the corresponding tensor powers of F. After applying A on both sides and integrating against the pair law each such term is nonnegative by positivity of K, coordinate by coordinate. The series interchange follows also from the operator bound one on each quadratic form for unit tensor features, or by uniform convergence and the finite signed conditional averages defining A. Keeping the first term gives the first inequality of (31). Each sign is twice an indicator minus a constant, proving the second.

Finally put \(f=1_S\), so \(Kf(x)=\langle u_x,1_S u_x\rangle\) with the **normalized row of §3**. For two normalized rows v and b the difference of their probabilities of S has modulus at most \(\sqrt{1-|\langle v,b\rangle|^2}\). Indeed their rank-one projector difference has trace zero, rank at most two and squared Hilbert–Schmidt norm \(2(1-|\langle v,b\rangle|^2)\), so its positive and negative parts each have trace equal to that square root. Take X and X' conditionally independent in the same label. The squared difference of the probabilities averages to at most \(D_Q\), since the mean squared row affinity is \(PH\). Thus \(\|QK f\|_2^2\le D_Q/2\). To bound \(\langle Q f,K Q f\rangle\) the second f must also be centered. Apply the same row comparison to the multiplication operator by \(Q f\), which takes values in \([-1,1]\), costing a factor two in the difference. Hence \(\|QK Q f\|_2\le\sqrt{2D_Q}\) and \(\|Q f\|_2\le1/2\). This proves the claimed bound. A single label gives \(I-J\).


#### 9.2 Consequences, strict separations and limits

**PROVED — test for (24).** Fix a physical family. Allow exactly the measurement choices of (24), with the alphabet finite for each choice uniformly in the cutoff. Take accuracy arbitrarily small in the limsup over cutoffs, with the same outer quantifiers on resolutions and partitions as in (24). Then vanishing optimal prediction loss is equivalent to the conjunction of

* \(\lim_{n\to\infty}\limsup_{\rm cutoff}T_n=0\), independent of the labels, and
* vanishing \(U_Q\) in the prediction quantifiers. One can equivalently ask for vanishing \(C_Q\).

Indeed \(D_{\rm pred}\le D_Q\le2D_{\rm pred}\) by the bounds on the top eigenvalue of a density operator used in §3. The span of one optimal vector per label has dimension at most the alphabet size l and captures at least \(1-D_{\rm pred}\) of R by averaging. A rank-l projection captures at most the first l eigenvalues in sum, by weighting each \(p_i\) with its projection diagonal in \([0,1]\) of total l. Hence \(q_l\le D_{\rm pred}\), giving necessity by (31)–(32). For sufficiency choose n first, then make the bit covariance small enough for \(d=2n-1\) fixed. The same argument works on a finite list of shapes. A uniform bound on \((\operatorname{Tr}M)^2\) implies this tail condition by \(q_d\le (\sum_i a_i)^2/(d+1)\) using the decreasing order. Thus under the old smaller-trace hypothesis only bounded, label-centered events need be controlled. They may depend on the cutoff. Smallness for a preselected list of smooth fields alone does not suffice by this argument.

**PROVED — finite seed budget.** On the single rectangle of (9), it suffices for some n and \(d=2n-1\) that
\[
 T_n\le 1/56,\qquad U_Q,\ U_L\le\frac{1}{3136(d+1)}.                 \tag{33}
\]
In fact \(C_{I-J}\le2(C_Q+C_L)\) by K positivity and \(Q+L=I-J\). Hence the retained term in (31) for \(1-P_*(s)\) has square at most \(8(d+1)(U_Q+U_L)\) by \(\pi\le4\). This costs at most \(1/14\), and \(2q_d\le4T_n\) costs at most \(1/14\). Apply (9). The same budget works with \(C_Q/4,C_L/4\) replacing the U's. [Bits.lean](work/Bits.lean) and [log](work/Bits.log) check the discrete cutoff and the budget on clearing denominators. The inequalities over the reals follow directly by the displayed square bound. The Gaussian and spectral arguments are on paper. This test uses larger fixed tori, with no reduction in the cost of evaluating a Gaussian sign of a bridge row implied.

**PROVED — omitting the desired doubled period itself.** The first version of (32) contains the very ratio one is trying to bound. This is avoidable. Replace \(T_n\) everywhere in the asymptotic and finite tests by
\[
 T^{\rm odd}_n=\operatorname{Tr}\,R(I-R^2)^{2n^2}
       =\sum_{j=0}^{2n^2}(-1)^j{2n^2\choose j}
                    \frac{Z((2j+1)s)}{Z(s)^{2j+1}} .
\]
For \(i\ge2n\) one has \(2n^2p_i^2\le1/2\), so again \(q_{2n-1}\le2T^{\rm odd}_n\). For the converse put \(b=2n^2\). Then \(x(1-x^2)^b\le1/\sqrt{2b+1}\) on the unit interval by squaring and using the elementary bound in (32). Thus \(T^{\rm odd}_n\le q_d+d/\sqrt{4n^2+1}\). The same proof and cleared final budget apply. [Odd.lean](work/Odd.lean) checks the scaled inequality and period arithmetic. This uses odd multiples only, at the price of larger periods. It is a sufficient finite test on other data, still with no computational efficiency claim. A tight two-state family with nearly equal weights passes the tail requirement at large fixed n while having purity near one half.

**PROVED — both old costs can fail together.** On \(m+1\) states use a diagonal M proportional to \((1,m^{-3/4},\ldots,m^{-3/4})\), normalized in Hilbert–Schmidt norm. Use counting measure or rescale the kernel for uniform base probability. With the constant label, \(p_1=(1+m^{-1/2})^{-1}\to1\), so \(P\to1\) and (33) eventually holds even at \(n=1\), by (31)–(32) or \(T_1=1-P\). Yet \(K=I,\ \|QKQ\|=1\), and \(\operatorname{Tr}M=(1+m^{1/4})/\sqrt{1+m^{-1/2}}\to\infty\). To have strictly positive one-step entries take the positive diagonal t-th root, add a sufficiently small positive multiple of the all-ones matrix, take its t-th power and renormalize. For each fixed m continuity keeps the purity, trace and norm within \(1/m\) of their displayed values. For the norm use the conjugation by the square root of the positive marginal, a continuous finite matrix operation. This separates the required inputs even for strictly positive transfers.

**PROVED — the tail cannot be dropped.** On m independent uniform signs use the tensor product of one-bit kernels \(M_1(x,y)=(1+bxy)/\sqrt{1+b^2}\), \(b=1/\sqrt m,\ m>1\). Its eigenvalues are \(1,b\) divided by \(\sqrt{1+b^2}\), on constants and the sign. These are positive and taking any fixed root preserves entrywise positivity. Squaring the entries gives the stochastic one-bit kernel \(1+[2b/(1+b^2)]xy\). The product has nonconstant norm at most \(2b/(1+b^2)\to0\) by the product basis. Thus \(U_Q\to0\) with one label, yet \(P=((1+b^4)/(1+b^2)^2)^m\to e^{-2}\) by taking logs. This control is adapted from the two cards cited at the start of §9. Infinitely many small eigenvalues can collectively defeat every event bound without tightness.

**FAILED as an independent source of decay.** A prediction bit and a label bit are different tests. Bounding the first uniformly along a sequence of increasingly fine labels does not bound the second. For the limiting diagonal two-state transfer with equal weights, reading the whole state gives \(Q=0\) while \(U_L=1/4\). Strictly positive transfers approach it. The reduction is group blind and does not exclude photons. Its gain is a strictly weaker set of hypotheses than a bounded shorter trace together with a vanishing compressed operator norm for prediction. I do not count an equivalent description of the gap as an advance on the gap.


### 10. PROVED — a shorter separation, without Haar mixing of the columns

Here is a further gain on §§5–6. The temporal columns need not even be approximately Haar. With three slices in temporal order, let each intervening length be at least n, and work in the frame of the middle time. Take the same five pointwise rules and a fixed pattern with K changed spatial links. Set
\[
 \rho=\min\{1,\sqrt{n/(1+\beta)}\},\qquad
 \Lambda=\beta\rho^4 .
\]
At \(\beta\ge1,\ \Lambda\ge C_0\), for an absolute sufficiently large \(C_0\),
\[
       {\rm Aff}(\text{target},\text{output})
                  \le \exp[-c K\log\Lambda] .                         \tag{34}
\]
This holds for the plaquette lists of the **unflowed target**. The inputs may already have undergone arbitrary (separate) spatial Wilson flows. With a flowed target the bound becomes \(\exp(CV-c K\log\Lambda)\). Thus the adaptive conclusion (25) holds with \(\log\Lambda\) in place of \(\log\beta\). In particular the fixed-pattern obstruction starts at \(n\ge C\sqrt\beta\) for large β. A nonvanishing adaptive fraction is excluded as soon as \(n/\sqrt\beta\to\infty\).

**Two perturbations.** On one selected face take a changed edge oriented positively from v to w, and write its inputs as \(X,Y,Z\). Exchange the names of the outside times if needed so the move is a positive power. Vary the column toward X at w, and that toward Z at v. Left multiplication of their products by \(A^{-1},B\) replaces \(X,Z\) by \(XA,BZ\). Hold all other links of the underlying configuration fixed. Spatial flow, when used, has already been applied to fixed spatial inputs and respects these rotations. The other three output edges in the square are functions of at most one of A,B each. In order from w back to v they depend on A, neither, B respectively. Thus exact flatness for all choices would require the changed edge to have the separated form \(E(A,B)=L(B)R(A)\), by inverting the return path. This would make \(E(1,B)^{-1}E(A,B)\) independent of B. An error h in chord distance on the face gives error at most h from this separated form at that point, by isometry.

In fact on rotations of angles at most \(\theta=2\arctan\rho\) the maximum face chord error is at least \(\sin^2\theta/2\). To see this, put \(W=BZ\), and use \({\rm Ad}_x a=xax^{-1}\) also on unit quaternions. For the single swap the quotient just described is
\[
             {\rm Ad}_{W^{-1}Y} A .
\]
For the double swap the changed edge is \(XW^{-1}YX^{-1}W\) before varying X, and the quotient is
\[
       ({\rm Ad}_{S} A)({\rm Ad}_{T} A^{-1}),\qquad
       S=W^{-1}XY^{-1}W,\quad T=W^{-1}X .
\]
These group identities and separation are kernel checked in [Rectangle.lean](work/Rectangle.lean) ([log](work/Rectangle.log)). Compare \(W=Z\) and \(W=Z R_0\) where \(R_0=\cos\theta+b\sin\theta\) commutes with S at the first value. Such a unit imaginary b is parallel to its imaginary part, arbitrary for central S. The new B has angle \(\theta\). S is unchanged, while T is multiplied by \(R_0^{-1}\) on the left. Thus in both problems a single factor undergoes conjugation by \(R_0^{-1}\). Choose A of angle \(\theta\) making that factor's axis perpendicular to b. Its displacement is \(2\sin^2\theta\), since conjugation rotates that plane by \(2\theta\), or by multiplying \(bu=-ub\) for the perpendicular axis u. Four individual chord errors must sum to at least this displacement. This proves the claim, with \(\sin\theta=2\rho/(1+\rho^2)\ge\rho\). It uses no lower bound on any original angle.

**From a maximum to a probability.** Choose A and B independently by the formula
\[
             A=\frac{1-\rho^2|u|^2+2\rho u}{1+\rho^2|u|^2}
\]
with u uniform on the three-dimensional cube \([-1,1]^3\) of imaginary coordinates, and likewise for B. These cover the required balls. The output face product minus one has coordinates rational in six real variables with degree bounded absolutely. A common denominator and its reciprocal are bounded by absolute constants, since conjugation of unit quaternions gives their inverse and the words have bounded length. Some numerator therefore has sup at least \(c\rho^2\), uniformly in the base configuration. For a real polynomial on a fixed cube of fixed degree, sup at least H, the fraction where its absolute value is at most h is bounded by \(C(h/H)^a\) for \(0<h<H\). In one variable interpolate at degree plus one points separated by a constant times the sublevel length, obtained by greedy interval deletion. The interpolation denominators give the bound. In more variables scale H to one and choose a coefficient in the last variable with sup at least the reciprocal of the number of coefficients. Split at its modulus \(\sqrt{h/H}\) in the scaled polynomial. Apply induction on the small part and one-dimensional interpolation bounding that coefficient on the rest. Enlarging C covers thresholds comparable with one. Consequently for each fixed initial configuration the probability over rotations of face chord error at most h is at most \(C(h/\rho^2)^a\).

**Cost under the actual law.** Condition on the exterior of the two temporal segments used above. For each fixed A,B use (5) with angles divided by the respective segment lengths to implement the left rotations. Denote this change by \(D_1\) and parameterize it by \(D_s\) with angles multiplied by s. It preserves product Haar. Each temporal link travels on an isometric circle at speed at most \(C\rho/n_i\) for its segment of length \(n_i\), with second derivative bounded by the square of the speed. For the conditional log weight \(l\) on those links,
\[
      |(d/ds)^2 l(D_s x)|
          \le C\beta\rho^2\sum_{i=1}^2 1/n_i\le C' .
\]
Indeed the angle of each total rotation is at most \(2\sqrt3\rho\). Each link occurs in boundedly many faces of bounded degree, and mixed velocity products are bounded by half the sum of their squares. This calculation is on the original action, regardless of the subsequent spatial flow.

Write f for the normalized conditional density and dx for reference Haar. Taylor's inequality gives \(2l(D_1x)-l(x)\le l(D_2x)+C'\). Hence
\[
          \int f(D_1x)^2/f(x)\,dx\le e^{C'}.
\]
For any event E, substitute \(D_1x\) in its probability, apply Cauchy–Schwarz, then average over the random rotations. With \(E=\{|1-U_p^{\rm out}|\le h\}\) this gives
\[
                  \Pr(E\mid{\rm exterior})\le C(h/\rho^2)^{a/2}.      \tag{35}
\]
In particular there is no dependence between a deliberately selected favorable axis and the cost under the given law. The favorable axes were used only for the supremum of a polynomial, and the change-of-measure bound holds for each fixed pair.

**Finish.** In (35) take \(h=\rho^2\Lambda^{-1/4}\). On the complement, \(\beta d_p^{\rm out}\ge\sqrt\Lambda/2\). Thus the conditional negative moment with exponent \(-\beta d_p^{\rm out}/6\) is at most \(C\Lambda^{-a'}\) for some \(a'>0\). Pack \(k\ge cK\) disjoint faces in a common direction as in §5.1. Conditioning on one pair of segments fixes all other tested output actions. Iterate and use Cauchy–Schwarz against (21) with reduction \(\beta/6\), or (24) for a flowed target. This proves (34) and the flowed version. The same union over patterns proves the adaptive statement.

**Additional range.** When a changed edge carries a single swap and one of the two adjacent return edges is untouched, one rotation alone suffices if chosen so that the incident untouched edge would have seen it. That edge copies the middle input. The changed edge then travels by an isometry through a whole ball of radius comparable with \(\rho\), with the return path fixed. The same proof uses \(\rho\) in place of \(\rho^2\) in (35) and \(\beta\rho^2\) in place of \(\Lambda\). It applies with K counting only changes with such a witness and a common-direction subfamily selected from the three planes by pigeonhole. In particular isolated single swaps fail already for n above a sufficiently large constant.

**FAILED in the remaining range.** For adjacent changed edges or double swaps the mixed rotation can have only second order displacement at the all-identity configuration. At \(1\ll n\ll\sqrt\beta\) the resulting guaranteed face error is below the target's natural fluctuation scale. Section 8 uses an exact joint density at one time step. Its mixed difference need not persist after integrating out intermediate times. In the circle the two-rotation commutator used here vanishes identically.


#### 10.1 PROVED — which lagged variance comparisons this rules out

A small accepted mass alone need not exclude a comparison of two quantities that both tend to zero. The following rates delimit the application to [lagged-midpoint](_tools/tools/lagged-midpoint.md).

Pass at each fixed finite spatial lattice to the stationary vacuum chain of §3. The bounds of §§5–6 and 10 on any fixed finite window of that lattice survive this passage. Indeed as the length h of the omitted interval tends to infinity the normalized transfer kernel \(T^h/\lambda^h\) tends in Hilbert–Schmidt norm to \(\Omega\otimes\Omega\). Sum the squared eigenvalue ratios, dominated by the summable squares at \(h=1\) and use simplicity. Integrating the absolute kernel error against the kernel of the kept interval costs at most its Hilbert–Schmidt norm times this error by Cauchy–Schwarz, and the normalizer converges to one by the same argument. This is total variation convergence of the finite-window path law including its temporal links, by positive path disintegration at the endpoints. In particular all bounded face tests pass to the limit. The negative and positive exponential tests are bounded for each fixed lattice. Their bounds have no dependence on the omitted length.

Let K now be the stationary transition over one fixed physical time, at least \(C(1+\beta)\) lattice steps. Let \(X,Y,Z\) be three successive observations. Use raw fields or their time-aligned representatives for invariant probes. Write
\[
 A(f)=E\operatorname{Var}(f(Y)\mid X,Z),\qquad
 B(f)=\tfrac12 E|f(X)-f(Z)|^2 .
\]
Take bounded probes \(u_i\) with nonnegative weights and \(\sum w_i\|u_i\|_\infty^2\le1\), all allowed to vary with cutoff. Use \(f_i=K^m u_i\) with \(m\to\infty\). Suppose the aggregate probe spectral measures give mass at least b on \([r,s']\subset(0,1)\) along a subsequence, with \(b>0\) fixed. Such a condition concerns visible states in any fixed nonzero finite energy band, including in a massive theory. Then by reversibility
\[
            \sum_i w_i B(f_i)\ge b(1-(s')^2)\, r^{2m}.              \tag{36}
\]
Suppose one tries to pay a fixed positive fraction of this quantity with a bounded multiple of \(\sum_i w_i\int |f_i(Y')-f_i(Y)|^2\) on accepted moves as in §5.4, allowing separate proposals for each probe. On the part making at least \(\epsilon V\) changes the integral sum is at most \(4\exp(CV-c\epsilon V\log\beta)\) by (25) and Markov contraction. Its ratio to (36) tends to zero for \(m=o(V\log\beta)\). This includes any fixed positive fraction one might need beyond a baseline estimate. The same upper estimate holds for evaluations on flowed data if the evaluated functions there have the same sup bounds. The lower estimate (36) must still apply to the actual probes being compared.

One can even include **all** sparse choices under the following additional regularity assumption on the tested functions in the representation being changed. Suppose a change of j spatial links costs at most \(L_i(j/V)^\alpha\) in absolute value of \(f_i\), for fixed \(\alpha>0,\ \sum_i w_i L_i^2=O(1)\). For example spatial averages of uniformly bounded tests of translated fixed finite patches obey this at \(\alpha=1\), since each link enters boundedly many summands. The bound on propagated functions is a separate hypothesis. In the proof of (25) retain patterns with \(j\ge A_0 V/\log\beta\), now with a sufficiently large constant \(A_0\) unrelated to §4. The unrounded exponent \(CV-cj\log\beta\) after paying for the entire menu is at most \(-V\). On the remaining patterns use regularity and total accepted mass at most one. The total weighted cost is \(O(e^{-V}+(\log\beta)^{-2\alpha})\), negligible against (36) on the physical families here if \(m=o(\log\log\beta)\). This includes total variation domination tests on only the output actions as in §6, understood as domination of measures on that list.

For clarity, a self-coupling of the conditional midpoint law, or a subcoupling with both marginals dominated by it, has one quarter of its squared-difference integral bounded above by A. This follows by subtracting the conditional mean at both ends and using the sum of the two squared deviations times two. A proof by lower bounding this integral would be valid. The estimates above exclude obtaining a nonvanishing fraction by the indicated moves in these ranges. They do not bound A from above by the accepted integral. They do not exclude a different coupling, a proof using cancellations of signed terms, or probe families outside these hypotheses.


#### 10.2 PROVED — repairing a proposal costs a macroscopic change

The notes on [fiber repair](_tools/tools/fiber-repair.md), [weighted thinning](_tools/tools/weighted-thinning.md) and [projective packing](_tools/tools/projective-packing.md) suggested two escapes. One could correct the output a little on every link, or select a correction from a continuum of possible rules. The following test handles both. It also allows **flow after the move**. Only elementary covering and action estimates are needed.

Use §5 at physical lags, more generally under (17), or with raw distinct slices. Fix l, an upper bound on polynomial degree, and positive constants \(\epsilon,\delta\). Each candidate pattern assigns to each spatial link a map satisfying (15) whose four real components are restrictions of real polynomials of that degree or less. On at least \(\epsilon V\) edges require \(\Delta(f_e)\ge\delta\). Give patterns the metric \(\max_e\sup_g |f_e(g)-f'_e(g)|\). Allow any measurable data-dependent or randomized choice from a prescribed menu satisfying, with net centers in the menu,
\[
          \log N(h)\le C V+b_V\log(1/h),\qquad
                    b_V=o(V),\quad 0<h<1.                             \tag{38}
\]
Here \(N(h)\) is the size of a covering at distance h. This includes the entire discrete menu of §6 subject to the change count, and, for example, continuous fitting of a fixed number of common polynomials with completely arbitrary assignment to links. Indeed the restrictions lie in a fixed-dimensional normed space after quotient by polynomials vanishing on the domain, and have sup norm one. Disjoint balls of radius \(h/2\) in the unit ball enlarged by \(h/2\) give covering size at most \((1+2/h)^{\dim}\) for each map. Cover tuples at half tolerance and in each occupied cell keep a feasible representative for that assignment. There are only exponentially many assignments for a fixed number of maps.

Let U denote the proposed output, W a genuine target, both allowed the **prior** spatial flows of §6. There are positive constants a, c and H independent of the cutoff (depending on the fixed bounds and (38)) such that for all sufficiently large V
\[
 \Pr\{S_{\rm sp}(U)\le tV\}\le\exp(HV-cV\log(1/t))
 \quad(0<t<1),                                                       \tag{39}
\]
and, in **every coupling** of proposed and target fields, at all sufficiently large β and V,
\[
 \Pr\left\{\inf_\gamma V^{-1}\sum_{e=vw}
              |U_e-\gamma_v W_e\gamma_w^{-1}|^2\le a\right\}
                              \le e^{-c'V}.                          \tag{40}
\]
The infimum allows arbitrary site gauges. This is a lower bound on the actual size of a field repair, even if no common part of the two laws is retained.

**Proof.** For any fixed eligible pattern pack \(k\ge c_\epsilon V\) test faces as in §5.1. Equations (19) and (22) give a common positive power and constants for every touched test face. The degree is fixed, the lower bound on the mean comes from \(\delta\), and the conditional upper density cost is bounded by (17). The conditional argument applies after any fixed prior flows, as in §6. Use a \(\sqrt t\)-net of patterns. If the event in (39) holds, the nearest representative has, on at least half of **its own** packed faces, chord defect at most \(C_\epsilon\sqrt t\). Indeed the chosen output has sum of squared face chords \(2S_{\rm sp}(U)\), so at least half of any such k faces have squared chord at most \(4tV/k\). Changing the pattern increases each chord by at most \(4\sqrt t\). Sum the small-value probability over all subsets of at least half of the faces, bounding their number by \(2^k\). The product bound on each fixed subset follows by the conditioning of §6. This costs at most \(\exp(C' V-c'' V\log(1/t))\) per net point, with larger constants for t bounded away from zero. By (38) the additional coefficient \(b_V/2\) on \(\log(1/t)\) is absorbed in \(c'' V\), proving (39).

By the triangle inequality for the vector of face chords, telescoping each product and using bounded incidence,
\[
  \big|\sqrt{2S_{\rm sp}(U)}-\sqrt{2S_{\rm sp}(W)}\big|
                        \le C\left(\sum_e|U_e-W_e|^2\right)^{1/2}.
\]
The same holds after any site gauge change on W. Choose small fixed t so (39) is exponentially small in V. By (24) the probability that the target action exceeds \(tV/4\) is at most \(\exp(CV-\beta tV/24)\). Outside these two events the chord inequality gives (40) on taking a sufficiently small. This uses no independence between U and W.

**Postprocessing by spatial flow.** If \(\phi_\tau\) is the §2 spatial flow, then
\[
       S_{\rm sp}(\phi_\tau U)\ge e^{-C_1\tau} S_{\rm sp}(U).
\]
Indeed the gradient of a single plaquette with respect to one edge has norm at most \(|1-U_p|\), since multiplication and inversion act by isometries and the tangent projection kills the radial vector at \(U_p\). Sum squares using bounded incidence to get \(\|\nabla S_{\rm sp}\|^2\le C_1 S_{\rm sp}\), and integrate the energy derivative. Even a data-dependent stopping time with \(C_1\tau\le(\log\beta)/4\) therefore leaves the output and target with affinity at most \(\exp(-c_2 V\log\beta)\). Test whether the postprocessed action is at most \(V/\sqrt\beta\). For the output this would require \(S_{\rm sp}(U)\le V\beta^{-1/4}\), of the asserted small order by (39). For the target the complementary probability is at most \(\exp(CV-V\sqrt\beta/6)\) by (24). Sum the two square roots by Cauchy–Schwarz. This last conclusion concerns detecting the result of the flow, without requiring Lipschitz inversion of the whole flow. It leaves open long postprocessing, corrections of macroscopic size, and genuinely interacting spatial proposals outside (38).


### 11. How the tools were held against the question

**ARGUED — coverage.** I used [the supplied manifest](drafts/new-tools.tsv), checked that it names 2,323 distinct indexed files and found 1,026 other files. I counted entries, without equating them to independent ideas or treating the remaining 1,026 as having been re-refereed. The [first screen](work/screen.py) reads all 2,323 files. It matches five overlapping mechanisms on names, claims and suggested uses, then on the core text before the application notes. The [output](work/screen.tsv) is keyed by file and includes the digest, initial routing word, and the extra hits from the body. The [counts](work/screen.log) on the manifest side are 457 for scale improvement, 508 for uniform estimates, 495 for symmetry, 985 for reduction, 706 for comparison. These are text matches, **not counts of applicable theorems**. The broad routing words denote questions to ask. For example, “bare” asks what persists for physical variables, “initial” asks for the starting estimate, “cost” asks about a uniform dimension or trace budget and “domain” asks for an actual map from this problem. The routing word by itself proves no rejection.

I then judged the advertised mechanism against the missing inputs for [184 closer hits](work/near.tsv) plus the 81 remaining new decay-and-gaps entries, including adverse examples. [The 265 dispositions](work/judgments.tsv) take precedence over any initial route. [Assignment](work/judge.py) and [counts](work/judge.log) distinguish these judgments from the automated pass. They group arguments by missing step. A label there records the use I found, including failures, without ruling out other uses. I then [searched the application notes](work/extra.py) of the other 2,058 for hints about priority, the crossover and the specific mechanisms under test. I judged the [101 further hits](work/extra.tsv) by their claims, with [dispositions](work/extra-judgments.tsv) recorded [separately](work/dispose.py). Three suggested the repair test of §10.2. This makes 366 distinct closer dispositions. I selected full cards for closer reading, including candidates outside this shortlist. I did not independently read all 2,323 papers or manually referee all 2,323 cards. A miss in the broader automated pass is possible. In particular a specialized name can hide a general idea. Repeated line-holonomy entries were treated as variants of one mechanism. Older cards were controls or sources to combine with new ones. [Input digests](work/inputs.sha256) describe the working snapshot.

**ARGUED — shortlist after the mathematical tests.** Order here is by what I learned about crossing, rather than by subject.

| New ideas used together | What would be needed on Wilson data | Outcome |
|---|---|---|
| [Commutator law](_tools/tools/commutator-law-2026-12-25-b17.md), [plaquette moments](_tools/tools/plaquette-moments.md), [lagged midpoint](_tools/tools/lagged-midpoint.md) | For a fixed physical step and some \(1/2<c<1,\ d<1\), make the positive part of \(\sum w_i[cB(K^m u_i)-A(K^m u_i)]\) have limsup of its \(1/(2m)\) power at most d on probes giving a total limiting family, with the phase and spectral convergence hypotheses of that card | **PROVED obstruction** to the exchange mechanism, §§5–8, 10. Neither the comparison for general conditional couplings nor a counterexample to it follows. |
| [Turned doubling](_tools/tools/turned-doubling.md), both half-shift cards, sign multiplicity | \(P_*(s)\ge6/7\) at one fixed physical size through a sequence | **PROVED propagation and strict same-size relaxation**, §4. Initial estimate **FAILED**. |
| [Slice compression](_tools/tools/slice-compression.md), [coarse transfer loss](_tools/tools/coarse-transfer-loss.md), older signs, [loop-axis variance](_tools/tools/loop-axis-variance.md) as a possible falsifier | For example (33), with the odd-multiple option, on that rectangle. Alternatively the two tests in §9.2 for prediction and an independent bound on \(H-1\) | **PROVED** a bounded-test replacement and two separation examples. A few commutators do not test the supremum. |
| [Electric cutoff](_tools/tools/electric-trace-cutoff.md), [slice spin tail](_tools/tools/slice-spin-tail.md), [long products](_tools/tools/line-holonomy-2026-12-26-b10.md) | A measurement retaining an order-one improvement over the best constant predictor when purity stays away from one | **PROVED obstruction** for the words, histories and short flow times of §§2–3, including nonlinear combinations. Physical time for spatial smoothing is open. |

**CITED for the proposed tools, ARGUED for the following dispositions.** I also tested the following possible ways around the missing input. None is used as an unproved step in the results above.

* **Freezing the cutoff.** [Freeze-box, hypotheses 1–3](_tools/tools/freeze-box.md) would allow a preliminary length \(X_K\) with excess exponent \(a=\limsup K^{-1}\log_L(X_K/L^K)\) if the matched defect error on sides m were \(O(m^4 L^{-bK})\) and \(\max(0,a)<b/4\). Indeed one could choose \(m\asymp L^{uK}\) between the exponents, then **fix** one sufficiently large K and its m. The preliminary exponential must beat its polynomial prefactor. No matched pair of estimates was obtained. A bare slope does not estimate the error term. [Fixed-block slack, Statement](_tools/tools/fixed-block-slack.md) would still need strict contraction along every normalized admissible sequence, which pointwise convergence cannot supply.
* **Transfer curvature.** In the notation of [trace-windows, Statement](_tools/tools/trace-windows.md) the seven windows ask for \(4[F(a)-F(b)+(b-a)(F(b)-F(b-1))]\ge 2F(a)-F(2a)\) on each of seven subintervals of \([n,2n]\). Power sums give convexity but do not force that gain. Already a spectrum of two equal top weights gives a linear log trace plus a positive constant, making the left side zero and the right positive. Approximating the tied pair by distinct weights preserves strict failure at fixed endpoints. [Threshold drift, Why it works](_tools/tools/threshold-drift.md) points to a linear loss opposed by a stationary quadratic upper bound. Neither the second relation nor a sign ruling out arbitrarily small margins was found for the Wilson rectangles.
* **Auxiliary Gaussian field.** [Plaquette pinning, Statement and Limits](_tools/tools/plaquette-pinning.md) concerns an adjoint covariant Laplacian on a **repeated** background. It needs a comparison carrying the determinant error to the neutral Wilson transfer and cancelling all remaining terms between two separately sampled volumes. The raw Hessian cannot dominate a positive Laplacian everywhere. At one negative central link with all others identity, a rotation through angle t gives action \(6\beta(1+\cos t)\), with negative curvature. This is an obstruction to pointwise convexity only. [Augmented current, Statement and Limits](_tools/tools/augmented-current.md) would need a physical twist and a surviving squared derivative pairing divided by its variance cost larger than \(v-h\) for a unit test, by a cutoff-independent surplus, followed by a stiffness-to-trace estimate. Pure gauge motion has derivative zero against invariant data. A bracket in a gauge direction cannot supply the surplus.
* **Complex continuation.** [Fisher distance](_tools/tools/fisher-distance-2026-12-26.md) would suffice, for example, with outer radius polynomial in D larger than β and punctured-disk distance from zero at most \((1-\epsilon)\log D\) for fixed \(\epsilon>0\). Indeed \(\tanh(d/2)^D\le\exp(-D e^{-d})\) beats the polynomial losses. I have no such control on the joint zero set. [Slit transfer, Statement](_tools/tools/slit-transfer.md) instead needs an analytic family with a disk bound and a real-interval gain whose propagated size beats the disk cost. Normalized single-link Wilson convolution approaches identity on any fixed continuous matrix coefficient as β grows, by concentration at the unique maximum and uniform continuity. This rules out a fixed strict complement norm from those bare links. Unnormalized bounds exponential in the microscopic volume also exhaust an order-one budget. The analogous test after spatial blocking needs an actual interacting block estimate.
* **Low rank and partial erasure.** The [cycle-closure counterexample](_tools/tools/cycle-closure-2026-12-25-b06.md) targets recovery from proper parts of a slice for general kernels. Here the product-of-bits calculation in §9 independently shows what bounded correlations fail to see even for strictly positive kernels with positive roots. A spin cutoff per link or exact integration on a proper subset still leaves either the discarded trace or a number of coupled variables growing with the cutoff. This is why §9 retains a tail term.

### 12. What is left

**FAILED — first physical input.** Take a calibrated SU(2) family of the kind in [S1a or S1b](record/library/cmtev-skeleton-r1.md) and keep the same coupling across all rectangles at each cutoff. Choose an admissible fixed physical side, represented by \(s=s_k\) divisible by four, before taking a subsequence. If the trajectory uses \(s_k=r L^k\), r is fixed. I have no proof of
\[
        \limsup_k \log\frac{Z(s_k,(2s_k)^3)^2}{Z((2s_k)^4)}
                                      <\log(7/6) .                  \tag{37}
\]
Even the non-strict finite inequality along a cofinal subsequence would do for (9) on that subsequence. For S1b the conclusion would use multiplier \(256r\) on the same infinitely many k and the same construction parameters. For S1a a single diagonal subsequence does **not** establish the quantifiers. One needs cofinally many refined periods P of one witness and arbitrarily fine good meshes for each such P, with \(256s\le X_{N,P}\) and \(256s/d_N\) uniformly bounded. The choice of subsequence still has to meet the phase and continuum interface. Switching the cutoff while doubling or tuning an unrelated sequence of couplings by §4.4 would not give this. I have not rechecked a public continuum construction, phase identification, the earlier Lean doubling result or the extension to other gauge groups.

**ARGUED — next discriminating test.** At a fixed nonzero physical resolution of the flowed grid in the earlier (24), try a **forward** estimate. First bound the ordered thermal tail using independent control of long cylinders, for instance the odd periods in §9. For the residual, a way to falsify the chosen resolution is a bounded gauge-invariant event S with
\[
 E_{\mathbb P}\!\left[(1_S(X)-\nu(S\mid i(X)))(1_S(Y)-\nu(S\mid i(Y)))\right]
\]
bounded below. By (31) this forces \(D_Q\) at least the square of that lower bound, even without a tail estimate. Start with a trace threshold on a loop of the same flow time translated off the observed grid. To disprove the limiting proposal one would need the obstruction uniformly as the resolution improves, allowing the event to change. For a positive result it is enough to bound the single averaged \(C_Q\) and the label interaction at one resolution with budget (33). A nonabelian estimate on those interactions at physical scale is missing. A reduction using just positivity, conjugation invariance and the leading cutoff slope leaves precisely the same missing test for a photon.

**PROVED — scope of the exact checks.** The discrete checks are [Prefix](work/Prefix.lean), [Turn](work/Turn.lean), [Swaps](work/Swaps.lean), [Bits](work/Bits.lean), [Odd](work/Odd.lean) and [Rectangle](work/Rectangle.lean), using the supplied lean1 wrapper. [Odd log](work/Odd.log) covers the cleared tail comparison and exclusion of the doubled period. Each declaration is followed by its axiom report. The numerical tables use integer decisions. No floating value enters a proof. The exploratory [guide](work/guide.py) and [rounding script](work/scales.py) have [guide output](work/guide.log) and [rounding output](work/scales.log). The final kernel logs are the matching .log files. During development a timing wrapper encountered a denied sysctl, and earlier Prefix, Turn and Odd elaborations needed corrections. The earlier logs are retained separately. There is no formalization claim for integration, analysis, continuum limits or the general theorems of the cited cards. No independent referee has checked this attack.


**ARGUED — stopping decision.** The methods I could turn into estimates have now been used through their first genuine loss. Better constants in the propagation proof, more variants of a central walk, or a larger menu of thin measurements would leave an uncontrolled physical input. I see no further step from repeating this sweep that would produce that input. The proposed forward experiment is a separate problem about the interacting law. The coverage files make it possible to challenge the selection without treating my ranking as evidence.

RESULT: PROVED on paper a stronger rectangular entrance criterion, bounded-event and spectral-tail tests, loss of prediction for a class of short-flow readings, and nonabelian obstructions to midpoint exchanges and small repairs under the stated hypotheses. FAILED to prove the order-one crossing or mass gap. The first missing input on the direct route is the 6/7 rectangular purity inequality at one calibrated physical size with the required cutoff quantifiers.

