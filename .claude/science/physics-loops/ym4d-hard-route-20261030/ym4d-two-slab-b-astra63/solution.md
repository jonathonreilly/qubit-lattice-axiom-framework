OpenAI gpt-6.3-astra, reasoning effort persistent (Codex persistent mode), not an audit

# Two slabs and a relative spatial shift

**CITED (problem data).** I use the statement in `../BRIEF.txt` and `../appendix-A-definitions.md`, with priority as in Appendix A line 3. The source revision for this investigation is `c1bb5a5566b2bad9d593980d470439f815895317`. Public source references are to be treated as unrefereed. I do not assume that a reported conclusion of any outside argument holds.

## 1. Precise interpretation and a locality lemma

**CHECKED by this solver (source inspection, no build).** In what follows source paths are relative to [the pinned \(\texttt{lean/YM}\) tree](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM), extracted at `dl/src/lean/YM`. I use definitions and hypotheses, without assuming any mass gap or any theorem constructing a selected history. The pinned repository README lines 5–15 explicitly leave the mass gap outside its advertised conclusions.

**CITED (distinction in the data).** Write \(N=N_*\), \(m=m_*\), \(n=Pd_N\). The periods in Lattice/Scale.lean lines 21–36, 60–74 form a strictly increasing list of multiples of four. The calendar \(b_j\) is defined in RG/History.lean lines 54–82 with Lattice/Scale.lean lines 92–123. In RG/History.lean lines 192–231, the bare coupling is the **actual** \(\beta_{N,p,N}\) of the representation. The band, step drift, bottom value and running condition do not say literally that the top value equals \(b_N\). I allow the top value in the statement, or the actual value with the source's hypotheses. When using the representation at an intermediate level, I require its pointwise identities and bounds for the law under consideration. I do not infer them for a change of the bare coupling. The bare energy and prior are in Wilson/Law.lean lines 24–29, 55–59, 74–87. With \(D\) the representation dimension the cost is \(s(h)=1-\operatorname{Re}\operatorname{Tr}(h)/D=\operatorname{chord}(h)^2/2\in[0,2]\) by unitarity (Gauge/MatrixGroup.lean lines 74–82, 115–148).

**CITED (transition).** RG/History.lean lines 79–125, 195–231 prescribe the patch, symmetry, center gauge equivariance and transfer. RG/Patch.lean lines 22–55, 77–116, 123–179 and RG/Block.lean lines 16–74 specify the actual randomization. In particular one cannot attach an arbitrary extra field to carry a common random shift. Frame and predictor choices are finite, some possibly with zero probability. The full output density is strictly positive because the chosen tags have total mass one and the product noise is strictly positive. The tag normalizations follow by summing over eligible frames (nonempty by Branches), or over all frames, and by summing the probability of the sum of the uniform rolls, or the uniform predictor mass. The group noise integrates to one by right Haar invariance. Thus the pointwise identity in Transfer really pushes the normalized measure, since integrating out the new variables preserves the total integral.

**PROVED (one-slab checks).** The measures at every level are invariant under translations, signed lattice symmetries and gauge transformations. For the bare measure these operations permute plaquettes up to conjugation and inversion, and preserve independent probability Haar by edge permutations, left and right multiplication and inversion. For each step use the corresponding symmetry simultaneously on the two levels and change variables in the integral. Every coarse gauge transformation extends from the embedded sites. The shift \(S\) of physical length \(P/2\) gives an involution at every level. Simultaneous invariance gives the two equal one-slab marginals for \(q\) and \(S_2q\). In fact, under the law of slab one, the mean TV between the conditional second-slab law and its translate equals \(d_{\rm TV}(q,S_2q)\), by integrating the absolute difference of the joint densities with the common first marginal factored out. Here TV is half the \(L^1\) distance. Any common variable that only mixes products with shift-invariant second factors would give zero cost. For instance one can give both slabs the same random constant array taking two distinct values with positive probabilities. This logical example is not a proposed gauge history.

**PROVED (uniform physical buffer).** For a fixed level \(m\) set
\[
 R_m=\sum_{j\ge m}\frac{J(j+1)+5}{d_j}<\infty .
\]
Indeed \(J(j+1)\le J(m)+j+1-m\) by RG/History.lean lines 88–94, and \(d_{j+1}\ge3d_j\). This bound needs no extra condition S. A level \(j\) edge based at \(x\) uses the frames centered at its two endpoints. A frame only uses fine data in the patch of radius \((J(j+1)+3)l_j\) about its center. The coordinate routes in a box stay in it, the score and branch tests use internal paths, and uniqueness on the minimizing branch makes the choice a function of those data alone. The connector uses straight segments between the two copies of the patch. Thus the physical distance in maximum norm of each required finer base from \(x\) is at most \((J(j+1)+5)/d_j\), with a mesh unit to spare. At that step the auxiliary variables can be sampled from independent random seeds at sites and edges (finite inverse distribution sampling and independent translated group noise). Their locations obey the same bound relative to the output base. Iteration and the triangle inequality give the claimed radius also for all seeds. These arguments use the conditional independence in the block definition, not just the range of each one-edge marginal.

In particular one can observe the two outputs by **separate** channels on two enlarged bare time intervals once their time buffers are disjoint. More explicitly set
\[
 h=\left\lceil (P/16+R_m)d_N\right\rceil+1,\qquad
 a=2h,\qquad g=n/2-a .
\]
The intervals have endpoints \((-h,h)\) and \((n/2-h,n/2+h)\) modulo \(n\), and each includes the spatial links on both endpoint slices and temporal links between them. The extra step includes any outgoing link read at the last needed base time. For all sufficiently large \(P\) the gaps \(g\) are positive, uniformly in \(N\ge m\), and \(g/d_N\ge 3P/8-2R_m-4/d_N\). The channels are equivariant for \(S\) by the transition symmetry, or by extending the interval inputs arbitrarily and applying the global symmetry before taking the marginal. The disjoint cones give independent seeds conditional on the two inputs. Applying these channels contracts TV, by the integral triangle inequality. This deals with the growing number of levels without charging any error per observed link.


The orientation and route conventions used here are in Lattice/Box.lean lines 13–18, 33–44 and Lattice/Path.lean lines 18–34, 63–105, 129–146, 179–195, 222–223.

## 2. Isolating exactly the parity that matters

**PROVED (Wilson transfer).** Let \(X\) be the space of spatial link arrays on a bare time slice, with probability Haar \(dx\), and \(\beta\) the bare inverse coupling. Write \(V(x)\) for the spatial plaquette energy. A single time step has kernel
\[
 T(x,y)=e^{-\beta(V(x)+V(y))/2}\int
     \prod_{e=(u,v)}\exp[-\beta s(x_e (h_u y_e h_v^{-1})^{-1})]\,dh .
\]
Here \(h_u\) are the temporal links and \(e\) ranges over positive spatial edges. Expanding each temporal plaquette gives this formula up to inversion and cyclic order, which do not affect \(s\). Gluing time steps reconstructs the bare measure. We write \(T^j(x,y)\) for the kernel of the operator power. The kernel is symmetric and strictly positive, and commutes with the unitary involution \(S\) on functions of \(X\).

It is also positive semidefinite. Without the \(h\)-integration or spatial multipliers, the kernel is a constant times the exponential of a nonnegative multiple of a Euclidean inner product (the concatenated real and imaginary matrix entries). Its power series gives a sum of Gram kernels, with uniform convergence. It commutes with the gauge action by simultaneous invariance. The Haar average on the right is the orthogonal projection onto invariant functions, commuting with that kernel. Multiplication on both sides by the same real function preserves positivity. This also proves a useful strictness statement. On the invariant subspace \(T\) is injective for \(\beta>0\), since a zero quadratic form before spatial multiplication forces orthogonality to all polynomials in the entries by the Gram expansion. These polynomials are uniformly dense in continuous functions by separation of points and the real Stone–Weierstrass theorem. Spatial multiplication is invertible on this finite torus. The kernel is bounded and Hilbert–Schmidt. The compact self-adjoint spectral theorem applies, and for \(j\ge2\)
\[
 Z_j=\operatorname{Tr}T^j,\qquad Z^S_j=\operatorname{Tr}(S T^j)
\]
are respectively ordinary and shifted temporal partition functions with **the same** spatial periods and bare coupling. This follows by splitting \(j\) into two positive powers and using the Hilbert–Schmidt kernel inner product. The largest eigenvalue \(\lambda_0>0\) is simple with a positive, \(S\)-even eigenvector. Indeed replacing a real maximizer of the Rayleigh quotient by its absolute value strictly increases the quotient if both signs occur on sets of positive measure. The eigenequation then gives strict positivity after choice of sign, ruling out orthogonal maximizers.

**PROVED (a one-gap quantity).** Put
\[
 C_j=T^j(1+S)/2,\qquad D_j=T^j(1-S)/2,\qquad
 Z_j^\pm=(Z_j\pm Z^S_j)/2.
\]
Thus \(C_j(x,y)>0,\ |D_j(x,y)|\le C_j(x,y)\). The sign under \(S\) in **either** argument is plus for \(C_j\), minus for \(D_j\). Let \(d_{\rm bare}(a,g)\) be the TV distance in the question for the two enlarged bare intervals of §1 with \(2a+2g=n\), and put
\[
 A_g=\frac{1}{Z_n}\int |D_g(x,y)|\, C_{n-g}(x,y)\,dx\,dy .
\]
Then
\[
 \boxed{\quad Z_n^-/Z_n\ \le\ A_g\ \le\ d_{\rm bare}(a,g)
      \ \le\ 2A_g\ \le\
      \frac{2\sqrt{Z_{2g}^- Z_{2(n-g)}^+}}{Z_n}.\quad}                 \tag{1}
\]
In particular \(d_{\rm TV}(q,S_2q)\le2A_g\). The direction from the bare to the observed law here is only an upper bound.

To prove it, integrate out both gaps. With successive endpoints \(x,y,u,v\), the density on the endpoints is
\[
 Z_n^{-1}T^a(x,y)T^g(y,u)T^a(u,v)T^g(v,x).
\]
Interior interval variables have the same conditional bridge kernels for both comparisons, since translating both endpoints translates the entire bridge. Thus computing TV on the endpoints is exact. Translation of the second interval switches the signs of just the two \(D_g\)'s. Write \(r=D_g/C_g\) pointwise. With respect to the positive measure
\[
 dM=Z_n^{-1}T^a(x,y)T^a(u,v)C_g(y,u)C_g(v,x)\,dx\,dy\,du\,dv
\]
the answer is \(\int|r(y,u)+r(v,x)|\,dM\). Each individual absolute integral is \(A_g\) by commutation and multiplication of the even powers with \(T^a\). For the lower bound split each \(T^a\) into two \(T^{a/2}\)'s, retaining the two middle slices. Conditional on them under normalized \(M\), the two ratios are independent and identically distributed, by symmetry of the kernels. For iid real \(B,B'\),
\(\mathbb E|B+B'|\ge\mathbb E|B|\). In fact the loss from \(|B|+|B'|\) is twice the minimum magnitude on opposite signs. Its expectation is \(4\int_0^\infty \Pr(B>t)\Pr(B<-t)\,dt\), at most \(\int_0^\infty\Pr(|B|>t)\,dt\) since the sum of the two probabilities is at most one. This proves the middle inequalities. The first follows by replacing the integrand in \(A_g\) by \(D_g D_{n-g}\) and taking the trace. The last follows by Cauchy–Schwarz and the orthogonal projections. No enumeration of tests or bound on their number enters.

**PROVED (a second upper bound).** Denote the maximum eigenvalue on the odd space by \(\lambda_-\), using zero if necessary. For an orthonormal basis of real odd eigenvectors \(\psi_i\) with eigenvalues \(\lambda_i\), the absolute value of the \(D_g\) kernel is dominated in integrals against \(C_{n-g}\) by the sum of \(\lambda_i^g|\psi_i(x)\psi_i(y)|\). This follows first for finite sums and then by Hilbert–Schmidt convergence. Each absolute product integrates against \(C_{n-g}\) to at most \(\lambda_0^{n-g}\). Thus for any \(2\le j\le g\),
\[
 d_{\rm TV}(q,S_2q)\le
 2\,\frac{\sum_{i\ {\rm odd}}(\lambda_i/\lambda_0)^g}
          {\sum_{\rm all}(\lambda_i/\lambda_0)^n}
 \le 2(\lambda_-/\lambda_0)^{g-j}\, Z_j^-/\lambda_0^j .             \tag{2}
\]
Unlike a bound involving the whole excited trace, (1) and (2) charge no odd weight for any state invariant under \(S\). For example (2) would suffice if the odd energy \(d_N\log(\lambda_0/\lambda_-)\) were at least a fixed positive constant and the odd normalized trace at \(j=\lfloor n/4\rfloor\) were \(\exp(o(P))\) or less, uniformly in the required limit. These two estimates are **unproved hypotheses**. Smallest positive energy by itself supplies no estimate on the sum over eigenvectors.

**PROVED (monotonicity and a more local criterion).** Absolute values of kernels here mean entrywise absolute values. For positive integers \(j,k\) with \(j+k<n\),
\[
 |D_{j+k}|\le |D_j||D_k|\le |D_j|C_k
\]
where the products on the right integrate the intermediate slice. Hence \(A_{j+k}\le A_j\). In fact, in the positive cycle with kernels \(C\) and total mass \(Z_n^+\), one can bound \(A_g\) by the expectation of a product of \(|D_j|/C_j\) for consecutive subintervals of length \(j\) fitting in the gap, times \(Z_n^+/Z_n\). Use the first inequality repeatedly and dominate a residual factor by \(C\). This identifies the loss as a failure to distinguish the two possible orientations of one endpoint relative to the other. A size-independent one-step contraction for entire macroscopic slices is not assumed.


## 3. Weak levels really have a short-distance signal

**PROVED under the selected representation and schedule S (Appendix A lines 9–30).** For every sufficiently late **fixed** \(m\) there exist \(c_m>0,\ K_m<\infty\) such that for all sufficiently large allowed \(P\), uniformly for \(N\ge m\),
\[
               d_{\rm TV}(q,S_2q)\ \ge\ c_m e^{-K_m P}.             \tag{3}
\]
This is an exponential lower bound, **not** a counterexample. The proof will also identify the local Gaussian limit used to get (3). The order is important. A weak-level asymptotic as \(m\to\infty\) supplies a strict inequality at one chosen \(m\), and positivity propagates that inequality in distance at that same \(m\).

### 3.1. Energy and flags

**CITED (normalizations).** For this section set \(b=b_m,\ H=H_m,\ \tau=H/\sqrt b,\ \beta=\beta_{N,p,m}\in[b/2,2b]\), and \(V=(Pd_m)^4\). Here \(\beta\) denotes the actual coupling of the level being tested. Write \(H^{o(1)}\) for upper bounds uniform in \(N,p\) as in Appendix A line 16. All fixed powers of \(H\) are \(b^{o(1)}\), and any positive power of \(H\) dominates any fixed power of \(\log b\), by taking logarithms. In the following proof \(m\) is sufficiently large for all the stated estimates. There are \(V\) sites, \(O(V)\) edges and \(O(V)\) plaquettes. Colors use the real inner product \(-\operatorname{Tr}(XY)/D\) on the Lie algebra. Gauge/Colors.lean lines 41–76, 91–121, 156–177 and Gauge/Curvature.lean lines 47–94 give the projection used by the slots. In particular the curvature projection has differential the identity in exponential coordinates, since \((e^X-e^{-X})/2=X+O(|X|^3)\) and orthogonal projection fixes \(X\). Its norm is bounded by the chord by the triangle inequality and contraction of orthogonal projection. Adjoint transport is an isometry.

Use the representation \(e^{-F}g\) with the vacuum scalar removed, and write \(\mathcal Z=\int e^{-F}g\,d{\rm Haar}\). RG/History.lean lines 155–174, 204–229 and RG/PathActions.lean lines 24–48, 71–98, 125–173, 197–229 imply the following. The direct clip coefficient satisfies \(0<c_d\le1\), and the constant matrix \(R_0\) of the row sums obeys
\[
                     c_d I+R_0^*R_0=I .                           \tag{4}
\]
This is the metric condition, not an ellipticity assumption on all momenta. We use \(c_d^{-1},c_l^{-1},r_c,\sigma^{-1}\le H^{o(1)}\) from S for the clip coefficients, relaxation and exponential width. The sums of absolute row weights with the exponential weight and the analogous atom sums are \(H^{o(1)}\). The atoms and regular sum together have absolute value at most
\[
       V\left[H^{o(1)}\{\beta(\tau^3+\tau^4)+\tau^2\}+b^{-11/10}\right]
       \le V b^{-1/2+o(1)}.                                      \tag{5}
\]
Indeed a surviving atom reads only plaquettes of chord at most \(\tau\), and for the regular terms use order zero at their anchors. See also RG/Masks.lean lines 30–46, 71–79, 139–167, and RG/Activities.lean lines 62–76, 98–111, 131–132.

**PROVED (discarding the forced gas in one direction).** We have \(0<g(U)\le1\). For a fixed \(U\) consider the sum of absolute products over disjoint labels covering a prescribed inventory exactly, allowing any additional exclusions. For an empty inventory the sum is at most one. Otherwise choose a site of the inventory. Every family has a unique label covering it. The remaining sum is at most one by induction on the number of sites, since inventories are nonempty and disjoint. The chosen label costs at most \(\sum_{i:x\in S_i} k_i\le1\) after summation. Nonnegative summation justifies this for countable addresses. On no flags \(g=1\) since only the empty family contributes. These statements use RG/Activities.lean lines 42–60, 77–85, 102–138 and the budget from RG/History.lean lines 70–77, 204–209. Strict positivity follows from the transfer law in §1. This argument does not lower bound a nonempty signed sum.

**PROVED (an elementary weak-field check).** Every row contribution is nonnegative, and the direct cost summed over plaquettes is unchanged by the signed average. Let \(W\) be \(\beta\) times the sum of these direct clipped costs. We have \(F\ge W-V b^{-1/2+o(1)}\). Putting every link in a ball of radius \(b^{-1/2}/(1+C_{\rm row})\) about the identity gives \(\log\mathcal Z\ge -C V\log b\), where \(C_{\rm row}\) is the maximum absolute row sum. Indeed Haar measure in a smooth exponential chart has a positive smooth density at zero (translate a volume form from the identity and normalize), so that the log cost per link is \(O(\log b)\). There are no flags in that ball product for late \(m\), and after multiplication by \(\beta\) the direct and row costs per site are bounded by the chord triangle inequality and this choice of radius.

Nonnegativity of relative entropy against probability Haar gives \(\mathbb E W\le C V\log b\), since the log density is \(-F+\log g-\log\mathcal Z\). A chord larger than \(\tau\) costs at least \(\beta c_l\tau^2\) in \(W\). Translation invariance, with finitely many plaquette types, thus gives for each plaquette of chord \(a_f\)
\[
 \Pr(a_f>\tau)\le H^{-2+o(1)},\qquad
 \mathbb E[\beta a_f^2\,{\bf1}_{a_f\le\tau}]\le H^{o(1)}.           \tag{6}
\]
The smallness is for curvature. A single open link has Haar law by independent endpoint gauge rotations, so a statement of small link fluctuations without a gauge choice would be incorrect.


### 3.2. A specific relative entropy estimate

**PROVED.** Take \(L=\lfloor H^{1/10}\rfloor\), \(w=\lfloor L^{1/2}\rfloor\). Partition the torus into rectangular vertex boxes \(B\) of sides in \([L,2L]\), so \(S\) pairs separate boxes. This is possible by partitioning the half-period in the shift direction and repeating, and distributing remainders in the other directions. Indeed \(Pd_m\) grows faster than any fixed power of \(H\) as \(m\) increases. Distances to the boundary below are in the level-\(m\) lattice. An internal edge or face has all vertices in \(B\).

In each box use the tree of paths from its lowest corner which increase coordinates in fixed order. The initial portions are again paths of this tree. Gauge transform so that every tree edge is the identity. Under the Haar prior, the internal non-tree links and the transformed links between boxes are still independent Haar variables conditional on the original tree links. The transformations on each such link are left and right multiplication by matrices determined by the trees. A box is good if every internal plaquette has chord \(\le\tau\). Its residual links have chord \(\le C L^2\tau\). Indeed append one positive edge to the tree path to its base and commute it back into coordinate order. Each swap costs a conjugated face or its inverse, and the number of swaps is at most \(C L^2\). All faces used are internal. Chord is subadditive under products by the matrix triangle inequality. Thus on a good box we have unique small logarithms \(X_e/\sqrt\beta\) of the transformed links, with \(X=0\) on the tree and \(\max |X_e|\le C L^2 H\).

Let \(d\) be oriented cellular coboundary on the box, with each increasing pair of directions counted once, so \(Y=dX\) is an array of color-valued two-forms. Write \(\mathcal E_B\) for its possible values. The tree restriction makes \(d\) injective on the remaining edges. The same commutation argument for additive fields gives
\[
             |X_e|\le C L^2\|dX\|_2 .                               \tag{7}
\]
The image is all exact two-forms, since subtracting a gradient can set all tree values to zero.

Construct a real quadratic form \(\langle Y,K_B Y\rangle\) on **all** internal face arrays. Include \(c_d\|Y\|_2^2\). Add the signed-channel average of the sum of the squared linear rows at origins at least \(2w\) inside the box. At such an origin retain just slots of length at most \(w\) and replace transported curvature by the corresponding oriented face of \(Y\), with no transport. Coordinates here are physical box coordinates after undoing the signed permutation of the channel. A negative direction can shift the base of a face by a unit, and a reversed orientation contributes a minus sign. This is precisely the first differential of the slot at the identity. In particular
\[
          c_d I\le K_B\le H^{o(1)} I .                              \tag{8}
\]
For the upper bound each shift of one face type to another, with restriction to the allowed origins, has norm at most one. Sum the absolute row coefficients, square, and sum over the fixed number of types. Equation (8) does not use any lower bound for the rows.

Let \(\gamma_B\) have density proportional to
\(\exp(-\langle dX,K_BdX\rangle/2)\) on the non-tree coordinates with Lebesgue measure. Let \(z_B\) be its normalizing integral multiplied by \((j_0\beta^{-\dim G/2})^{k_B}\), with \(k_B\) the number of internal non-tree edges and \(j_0>0\) the density of Haar at zero in the unscaled exponential coordinates. We have
\[
 |\log z_B|\le C|B|\log b .
\]
For the lower eigenvalue of the precision use (7), summing over \(O(L^4)\) edges, and (8). Its reciprocal is at most \(C L^8/c_d\). For the upper eigenvalue use the bounded norm of \(d\) (bounded incidence) and (8). Integration in an orthogonal eigenbasis proves the log bound. The Gaussian covariance of \(Y=dX\), acting on all faces, is the inverse of the compression of \(K_B\) to \(\mathcal E_B\), extended by zero on \(\mathcal E_B^\perp\). This follows by the linear change of variables from \(X\) onto \(\mathcal E_B\), whose constant Jacobian cancels. It is bounded by \(1/c_d\) in operator norm. In particular each real coordinate of \(X_e\) has variance at most \(C L^4/c_d\) by (7).

We claim, first, two energy comparisons, writing \(Q_B=\langle dX,K_BdX\rangle\).
\[
 \begin{split}
 F &\ge \tfrac12\sum_{B\ {\rm good}} Q_B - V b^{-1/2+o(1)},          \tag{9}\\
 \log\mathcal Z &\ge \sum_B\log z_B - V L^{-1/2+o(1)}.              \tag{10}
 \end{split}
\]
For (9) the direct term on every good box uses the quadratic clip. Rows at retained origins are kept. Within distance \(w\) the plaquettes are healthy, and beyond it \(\tau e^{w/r_c}>2\) for late \(m\). These claims hold in every signed channel. The tails of retained rows beyond length \(w\) cost at most \(2 C_{\rm row,\sigma} e^{-\sigma w}\) in row norm before multiplying by the coupling, where \(C_{\rm row,\sigma}\le H^{o(1)}\) is the weighted bound. Here \(\sigma w\) dominates \(\log b\), so this error times any fixed power of \(b\) tends to zero. On good boxes,
\[
 \sqrt\beta\,\operatorname{curv}(U_f)=(dX)_f+O(b^{-1/2} H^C),\qquad
 \beta\,\operatorname{chord}(U_f)^2=|(dX)_f|^2+O(b^{-1/2} H^C)
\]
in the tree gauge. In a slot of length \(\le w\) the first estimate still holds after transport in this gauge. To see the uniform errors, expand each exponential as \(1+X_e/\sqrt\beta+O(|X_e|^2/\beta)\) with sign for reversal. In a product with sum \(u\) of exponent norms the terms of degree at least two are bounded by \(u^2 e^u\), up to a fixed norm constant. Here \(u\le C(w+1)L^2H/\sqrt\beta\). Alternatively the extra conjugation differs from the identity operator by \(O(u)\). Basing all slots at the row origin makes the original gauge change common to the whole row, with no effect on its norm. Summing errors with the absolute coefficient bounds gives the claimed per-site errors for squares. Discard all other nonnegative base terms and use (5).

For (10) restrict the tree-gauge integral to \(|X_e|\le c H\) internally, and \(|X_e|\le1\) on inter-box links, using the same scaled logarithms. Choose a sufficiently small fixed \(c>0\). Subadditivity of chord and the band on \(\beta\) ensure no flags, including on boundary faces. Thus \(g=1\). The retained interior contributions equal \(\tfrac12\sum Q_B\) to the error of (9). All omitted direct and truncated row contributions are bounded above in total by
\[
        \tfrac{M}{2}\sum_{B}\sum_{e\in\partial_*B}|X_e|^2
           + M\,O(Vw/L) + V b^{-1/2+o(1)},                        \tag{11}
\]
where \(\partial_* B\) consists of the internal non-tree edges within \(5w\) of the boundary and \(1\le M\le H^{o(1)}\). Indeed the omitted terms have origins within \(2w+O(1)\) of boundaries and all truncated reads lie within \(5w\). The scaled chord of a plaquette is bounded by a fixed constant times the sum of its four scaled link norms. The same absolute row operator estimate as in (8) applies to these nonnegative bounds extended by zero elsewhere, including the inter-box variables. Their number is \(O(V/L)\). Row tails and atoms are covered by the indicated error. The log Jacobian relative to the factor at zero is \(O(|X_e|/\sqrt\beta)\) per link on the chart, by smooth positivity, hence negligible on both kinds of good sets above. The log Haar cost of the inter-box restrictions is \(O((V/L)\log b)\).

Adding the internal quadratic penalty of (11) changes the Gaussian normalizing integral by a factor at least
\[
               \exp[-C|\partial_*B|\log(1+C M L^8/c_d)]
\]
per box. In fact conjugating the penalty by the inverse square root of the original precision gives a positive matrix of rank at most \((\dim G)|\partial_*B|\) and norm at most \(CM L^8/c_d\). Use the determinant formula for a Gaussian integral. The penalized covariance only decreases as a quadratic form, so a union bound and Chebyshev's inequality using (7) give probability at most \(C L^8/(c_d H^2)=o(1)\) that any internal edge violates \(|X_e|\le c H\) in a given box. Retain probability at least one half per box. Since \(\sum|\partial_*B|\le C V w/L,\ \log b= L^{o(1)}\), all losses together give (10).

**PROVED (entropy comparison).** Enlarge the actual random variables as follows. Record a bit per box for its goodness, retain its scaled \(X\) if good, and if bad replace \(X\) by a fresh independent \(\gamma_B\) draw. Denote the result by \(\nu\), and compare to \(\Gamma\), the product of fair bits and all the independent \(\gamma_B\)'s. Then
\[
                      D(\nu\Vert\Gamma)\le V L^{-1/2+o(1)}.         \tag{12}
\]
Indeed, for any fixed pattern, use (9), \(g\le1\), and the good-box Jacobian estimate. Integrate out discarded variables at prior cost at most one. The density with respect to \(\Gamma\) is bounded above by
\[
    2^{\#\{B\}} \mathcal Z^{-1}\exp(V b^{-1/2+o(1)})\prod_{B\ {\rm good}}z_B .
\]
The replacement draws have exactly the reference distribution on discarded boxes. Taking logs and expectation, (10) leaves at most the sum of \(|\log z_B|\) times the bad-box probabilities in addition to the displayed error orders. By (6) each such probability is at most \(C L^4 H^{-2+o(1)}\). This proves (12). In particular the use of signed gas bounds has not involved any conditional division by a tiny gas value.


### 3.3. Testing curls well inside a box

**PROVED.** Put \(r=\lfloor L^{1/16}\rfloor\). For \(f\) a fixed real smooth compactly supported two-form on \(\mathbb R^4\), sample its components at the basepoints of the level-\(m\) faces relative to a center \(z\), using
\[
                        f_r(x)=r^{-2}f((x-z)/r).
\]
Inside any box at centers at distance \(\ge 10w\) from its boundary, the \(\gamma_B\) covariance for testing one color of \(Y\) against \(f_r\) satisfies
\[
        {\rm Var}_{\gamma_B}\langle f_r,Y\rangle
             \longrightarrow \|\Pi f\|_{L^2(\mathbb R^4)}^2,\qquad
        \Pi=d_{\mathbb R}\delta_{\mathbb R}(-\Delta)^{-1},           \tag{13}
\]
uniformly in the centers and allowed representations as \(m\to\infty\). Here \(\delta_{\mathbb R}\) is the adjoint of exterior differentiation in the Euclidean inner product on forms. Independent colors stay independent since the rows are scalar combinations on colors. Polarization gives joint covariances. We supply the approximation argument, including why unknown box boundary data in a curl projection can be avoided.

In continuum notation let \(u=(-\Delta)^{-1} f\) component by component using the fundamental solution proportional to \(|x|^{-2}\). This kernel is harmonic away from zero and the multiplicative constant is fixed by flux one for its negative normal derivative on the unit sphere, which proves the fundamental solution identity by integration by parts. Convolution is smooth by moving derivatives onto \(f\). Outside twice the support radius the derivatives of order \(j\) are \(O((1+|x|)^{-2-j})\). The identity \(d_{\mathbb R}\delta_{\mathbb R}+\delta_{\mathbb R}d_{\mathbb R}=-\Delta\) follows by expanding coordinate derivatives. Thus \(f=d_{\mathbb R}a+\delta_{\mathbb R}b'\) with \(a=\delta_{\mathbb R}u,\ b'=d_{\mathbb R}u\); the two summands are orthogonal by integration by parts and \(d_{\mathbb R}^2=0\). Equivalently the multiplier of \(\Pi\) is exterior multiplication by the frequency composed with contraction by that frequency, divided by its squared length, the orthogonal projection onto exact modes off zero.

Cut both potentials off by a smooth function equal to one up to radius \(r\) and zero beyond \(2r\), dilated from a fixed cutoff. Call them \(a^{(r)},b^{(r)}\). The errors for their first derivatives in \(L^2\) are \(O(r^{-2})\) by the bounds at infinity. The cut potentials and their derivatives of order \(j\) remain bounded by \(C_j(1+|x|)^{-3-j}\). Sample them on the box as one- and three-cochains respectively with prefactor \(r^{-1}\), and apply the unscaled lattice \(d\) to the first and its appropriate adjoint \(d^*\) to the second. Call the resulting arrays \(p\) and \(q'\). They and all their \(O(w)\)-neighborhoods lie inside the box for late \(m\) since their supports have radius \(O(r^2)\) in lattice units. In particular \(p\in\mathcal E_B,\ q'\perp\mathcal E_B\), by the cancellation of successive coboundaries.

We have, with counting \(\ell^2\) norms,
\[
       \|f_r-p-q'\|_2=O(r^{-1}),\qquad
       \|p\|_2\to\|\Pi f\|_2,\qquad
       \|p(\cdot+e_i)-p\|_2=O(r^{-1}).                             \tag{14}
\]
For clarity, the first differences and adjoint differences approximate the sampled continuum derivatives with pointwise error bounded by \(C r^{-3}(1+|(x-z)/r|)^{-5}\) from the second derivatives. The sum of the squared weights without \(r^{-3}\) is \(O(r^4)\), by summing in annuli. The discarded continuum derivative tails have size \(O((1+|x|)^{-4})\) outside continuum radius \(r\) with sampled scaled \(\ell^2\) norm \(O(r^{-2})\). These estimates also give the last assertion by another difference, and ordinary Riemann sums on compact sets followed by the tail bound give the middle assertion.

Furthermore
\[
                         \|(K_B-I)p\|_2\le H^{o(1)}r^{-1}.          \tag{15}
\]
To see this, work first in one signed channel. In the interior each linear row map is a sum of shifts between face types with scalar coefficients, including signs. The shift length is bounded by the path length plus a fixed constant. Replacing each shift by zero displacement when applying the row to \(p\) has error at most \(H^{o(1)}/r\) by telescoping (14), because the first absolute moments of the row weights are \(H^{o(1)}\) by the width bound. The same argument on the adjoint row applied to the constant matrix times \(p\), using (8) for the propagated error, gives the estimate for the square. Omitted slots have norm \(O(H^{o(1)} e^{-\sigma w})\). All retained shifts and their adjoints acting here are clear of the boundary restrictions. At zero displacement the matrix of the square is \(R_0^*R_0\) conjugated by a signed permutation of the face coordinates. Adding the direct term gives \(I\) in every channel by (4). This proves (15).

The covariance form on the left in (13) equals
\[
 \sup_{y\in\mathcal E_B}\{2\langle f_r,y\rangle-\langle y,K_B y\rangle\}
\]
by completing the square. Its value at \(p\) differs from the supremum by at most \(c_d^{-1}\|f_r-q'-K_B p\|_2^2=o(1)\) by (14)–(15), since \(q'\perp\mathcal E_B\). The value there tends to the right side of (13). This proves the asserted Gaussian covariance without a claim of uniform convergence over arbitrary test functions.

### 3.4. Passing to actual observables

**PROVED.** Choose real nonzero, nonnegative smooth functions \(\phi,\eta\) supported respectively in \((-1,1)\) and \((-1,1)^3\), with \(\phi\) even. Use time coordinate \(0\) and spatial coordinates \(1,2,3\). Let \(f=\phi(t)\eta(\mathbf x)\,dx_1\wedge dx_2\). At center \(z\) let \(W_z\) be the color vector obtained by summing \(\sqrt\beta\,\operatorname{curv}(U_f)\) on the spatial \(12\)-plaquettes with the sampled scalar weights above, transporting each to \(z\) by the adjoint of the coordinate path from \(z\) to its base. Use a fixed order of the axes with each segment directed towards its destination. Write
\[
                         B_z=\exp(-|W_z|^2).
\]
There is no clash with the use of \(B\) for a box. This is a bounded gauge-invariant observable, even under time reflection about the center slice. Indeed time reflection reverses the time segment as required for the reflected destination, preserves the ordered spatial plaquettes, and the weight is time-even. One can use the actual \(\beta\) in a TV test at each \(P,N\).

On good boxes at interior centers the tree-gauge expansion of §3.2 gives
\[
       B_z=\exp(-|\langle f_r,Y\rangle|^2)+O(b^{-1/2} H^C).
\]
Here the brackets denote all colors, and the adjoint change of frame at the common origin does not affect the norm. The sampled weights have \(\ell^1\) norm \(O(r^2)\), the paths have length \(O(r)\), and \(u\mapsto e^{-|u|^2}\) is globally Lipschitz. This proves the error bound also for products of two such tests.

We detail why the entropy estimate, although extensive, is sufficient. Take time displacements \(s=4r,8r\). Average either \(B_z B_{z+se_0}\) or \(B_z B_{Sz+se_0}\) over all centers at distance at least \(12w\) from their box boundaries, writing \(Sz\) for the translated center. There are \(V(1-o(1))\) such centers and both sites are at least \(10w\) inside their respective boxes. By translation invariance the actual expectation is unchanged by this average. Replace the \(B\)'s by the displayed Gaussian-coordinate functions using the variables of \(\nu\). The expected error is \(o(1)\) by the good-box approximation and the bad-box bound in (12)'s proof. Write \(G_0\) for the resulting averaged function. As a function of all \(Y\)'s with their Euclidean norm, it has Lipschitz constant \(C r^2/\sqrt V\). In fact each convolution from face arrays to center arrays has operator norm at most the sum of absolute weights by the triangle inequality for the shifted arrays, and the subsequent bounded Lipschitz product and spatial averaging cost \(C/\sqrt V\) by Cauchy–Schwarz. The same bound holds with a translated argument. Under \(\Gamma\), \(Y\) is a linear image of standard normal variables of operator norm at most \(1/\sqrt{c_d}\). Consequently
\[
      |\mathbb E_\nu G_0-\mathbb E_\Gamma G_0|
          \le C\frac{r^2}{\sqrt{c_d V}}\sqrt{D(\nu\Vert\Gamma)}
          \le L^{-1/8+o(1)}=o(1).                                \tag{16}
\]

Here is one proof of the Gaussian inequality in (16). For a smooth function \(J\) of a standard normal \(X\), with Lipschitz constant \(K\), use an independent copy \(X'\). Jensen bounds the centered exponential moment by \(\mathbb E e^{t(J(X)-J(X'))}\). Write the difference as the integral of the derivative along \(X'\cos u+X\sin u,\ 0\le u\le\pi/2\). Jensen in \(u\) and independence of the normal position and normal velocity at each \(u\) bound this by \(\exp(t^2(\pi/2)^2 K^2/2)\). For a density \(h=d\nu/d\Gamma\), Jensen applied under \(\nu\) to \(e^{t(G_0-\mathbb E_\Gamma G_0)}/h\) gives the entropy inequality. Optimize over \(t\) with both signs. The fair bits play no role in \(G_0\). This proves (16) directly.

Combining (13) and (16), the first product has the limiting expectation of \(e^{-|Z|^2-|Z'|^2}\) for a centered jointly Gaussian pair with per-color variance \(v=\|\Pi f\|^2\) and per-color cross covariance \(u_d=\langle f,\Pi f(\cdot-de_0)\rangle\), with \(d=4,8\) respectively. The shifted product has the same limit with zero cross covariance by independence of the paired boxes. Convergence of these Gaussian expectations follows, for example, by diagonalizing the two-by-two limiting covariance or by the continuous determinant formula for integrating a Gaussian quadratic weight.

**PROVED (strict sign).** Both \(u_d\)'s are positive. With spatial Fourier transform using \(e^{-ik\cdot x}\), the \(12,12\) entry of \(\Pi\) has multiplier \((k_1^2+k_2^2)/(\omega^2+|k|^2)\). Invert the time part by the elementary Green function \(e^{-|k||t|}/(2|k|)\) of \(-\partial_t^2+|k|^2\) (check the derivative jump). Thus
\[
 u_d=\int_{\mathbb R^3}\frac{dk}{(2\pi)^3}
    |\widehat\eta(k)|^2\,\frac{k_1^2+k_2^2}{2|k|}
    \iint \phi(t)\phi(s)e^{-|k||d+s-t|}\,dt\,ds.
\]
It is finite and strictly positive since \(\widehat\eta(0)>0\). For \(h_G=\dim G\) the difference between the two product limits is
\[
           [(1+2v)^2-4u_d^2]^{-h_G/2}-(1+2v)^{-h_G}>0 .          \tag{17}
\]
Indeed the sum and difference normal coordinates have variances \(v+u_d,v-u_d\) per color, giving this formula by scalar Gaussian integration. All convergence above is uniform in \(N\ge m\) and the allowed periods. It concerns probes of size \(r/d_m\), which tends to zero in physical units.


### 3.5. Propagating the signal through the bare Wilson measure

**PROVED (completion of (3)).** Define the odd variable \(O_z=B_z-B_{Sz}\), with \(|O_z|\le1\). Let \(C(s)=\mathbb E[O_0O_{se_0}]\) for integer level-\(m\) time displacements. By simultaneous translation invariance \(C(s)\) is twice the difference of the product expectations in §3.4. Hence there is a fixed \(c\in(0,1)\) such that \(C(8r)\ge c\) for every sufficiently large \(m\), all \(N\ge m\) and all sufficiently large \(P\). Fix any such \(m\).

Let \(D_*=d_N/d_m\). The insertions can be lifted to functions of the bare field on intervals of half-length
\[
        H_*=\lceil (r/d_m+R_m)d_N\rceil+1 .
\]
Here \(R_m d_m=O(J(m+1)+1)=H^{o(1)}\) by the geometric sum in §1 and S. Thus \(2H_*<4rD_*\) for sufficiently late \(m\). Take the conditional mean of the insertion over its own blocking seeds. For disjoint intervals these means give the correct product expectation by §1. Each conditional mean is even under the time reflection about its center by the channel symmetries and the path convention of §3.4. In particular no reflection positivity of the **blocked action** is needed.

Let \(A\) be the bare interval kernel with this mean inserted, using half spatial energies at the endpoints exactly as for \(T^{2H_*}\). Reflection swaps the endpoints, inverts the appropriate temporal links, and preserves Haar and all plaquette weights. So \(A=A^*\), real, with \(|A(x,y)|\le T^{2H_*}(x,y)\). Gluing, and expanding in a real eigenbasis of \(T\), gives whenever the gaps are positive
\[
 C(s)=Z_n^{-1}\operatorname{Tr}\big(A T^{sD_*-2H_*}A T^{n-sD_*-2H_*}\big)
     = Z_n^{-1}\sum_{i,j}|A_{ij}|^2
        \lambda_i^{sD_*-2H_*}\lambda_j^{n-sD_*-2H_*}.               \tag{18}
\]
The bound on \(A\) gives Hilbert–Schmidt summability. This is a nonnegative sum of exponentials in \(s\), dropping zero eigenvalues. It is log-convex by Hölder, including at noninteger interpolating weights. With \(s_*=Pd_m/2\ge8r\), interpolate \(8r\) between \(4r\) and \(s_*\). Since \(C(4r)\le1\),
\[
                 C(s_*)\ge c^{(s_*-4r)/(4r)} .
\]
Both tests at this separation lie in the requested slabs for sufficiently large \(P\). Their product changes sign under \(S_2\), so its difference of expectations is \(2C(s_*)\), bounded by twice TV. This proves (3), for example with \(c_m=1,\ K_m=(d_m/(8r))\log(1/c)\). The ratio \(d_m/r\) increases without bound in the weak-level limit. This calculation supplies no sequence of rates tending to zero.


## 4. Fixed shift with the spatial thermodynamic limit first

**PROVED (negative result for this order of limits).** There is an important distinction if TV is still for **all** links of both spatial slabs. Here is my precise interpretation of the spatial-first variant. Keep the time period \(P\) and cutoff \(N\) fixed. Use the bare and step parameters of the \(P\)-cube and the same block rules on the rectangle of time side \(P\) and spatial sides \(L_1,L_2,L_3\). Write \(q_{\mathbf L;P,N}\) for the two outputs. Take \(S\) to translate by one physical unit in direction 3. For every sufficiently late fixed \(m\), every sufficiently large allowed \(P\) and **each** \(N\ge m\),
\[
       \boxed{\displaystyle
       \lim_{\min L_i\to\infty}
         d_{\rm TV}(q_{\mathbf L;P,N},S_2 q_{\mathbf L;P,N})=1.}      \tag{19}
\]
In particular taking \(\limsup_{N\to\infty}\) after this spatial limit still gives one for each such \(P\). The argument works for any fixed positive integer shift. The rectangle only requires the Wilson measure and the given local kernels with these parameters. The weak-level representation is used on the **cube only**. The source prescribes cubes, so freezing their parameters in the rectangle is an explicit convention. I do not assume a selected representation on rectangles. Equation (19) does not interchange the spatial and ultraviolet limits or assert a counterexample with all four sides equal.

The mechanism is spatial averaging of a reflection-odd statistic, with strictness from local invertibility of the bare temporal interaction. We give the details since spatial ergodicity and a unique Gibbs phase are unnecessary.

### 4.1. A witness on the matching cube and spatial limits

**PROVED.** Use the observable \(B\) of §3 with \(\eta\) also even in coordinate 3. It is even about its center under reflection in this coordinate, since both axes of its plaquettes are transverse. Let \(u=d_m e_3\) in level-\(m\) sites, and \(t_*=Pd_m/2\). On the cube put \(F^{\rm obs}=B_0-B_{2u}\). In §3.4 the second product comparison also holds if the displacement \(Sz-z\) there is replaced by \(2u\). Indeed \(d_m/L\to\infty\); use the intersection of the good sets of **centers** for the two translated tests (boundary exclusion only), of density \(1-o(1)\), and the two boxes of evaluation are distinct. The shifted products with either sign of \(2u\) therefore give the independent Gaussian limit. Expanding the product of the two differences gives the same strictly positive short-time signal as in §3.5. The proof by (18) applies to the resulting real, time-reflection-even \(F^{\rm obs}\) with no need for an involution in that formula. Thus on the cube
\[
                 \mathbb E[F^{\rm obs}\,F^{\rm obs}_{t_*}]>0 .       \tag{20}
\]
Write \(F\) for the conditional mean of \(F^{\rm obs}\) given the bare variables, and likewise for translates. They are bounded gauge-invariant functions supported on fixed finite windows of the bare field. The product of the conditional means gives the expectation in (20) since the windows have disjoint seeds. Write \(n=Pd_N=4k\). These windows for the two insertions are strictly inside the two halves cut at bare times \(-k,k\); the first is contained in spatial radius \(R\) in bare sites, where \(R\le C_m d_N\). We take \(P\) large enough that \(R+k+10<n/2\) and the same margin holds for the time support. The conditional means, gauge symmetries and reflection properties are unchanged on the larger spatial rectangles. Indeed the entire finite cones of the tests, including endpoints, embed in the matching cube, and one may extend the input on those cones to the cube before using its symmetries. We need no covariance of a nonlocal kernel on an unspecified rectangle.

Fix \(P,N\). From any sequence of rectangles with all spatial sides diverging, extract a subsequence of the bare laws converging on finite sets to a law \(\mu\) on \(\mathbb Z^3\times(\mathbb Z/n)\). This follows by compactness on the countable product, lifting periodic configurations first. Convergence on each fixed finite link set holds in TV. In fact its density is a mixture of the Wilson conditional density on that set, which depends continuously on the finite boundary variables and the set variables, with a uniform positive lower and finite upper bound for this fixed cutoff and set. These conditional densities use just the plaquettes meeting the set, by cancellation. Compactness gives uniform equicontinuity in the set variables, and hence uniform convergence of densities along a weakly convergent sequence (or extract a further subsequence and identify the only possible limit). The conditional law inside any finite link set under \(\mu\), given the rest, is the same Wilson specification. To verify it, pass its finite-volume integral identity against bounded local exterior tests to the limit and use a monotone class argument. We call this the conditional Gibbs property. In particular finite marginals are equivalent to Haar.

Translation, reflection, finite-site gauge invariance and multiplication of all temporal links at any one time by a common central element carry to \(\mu\). The last symmetry holds because the two temporal edges in each affected plaquette have opposite orientations. Generate local output observations on this law using the independent seeds of §1. Every finite output set then also has TV convergence since finite inputs suffice. No continuity of branch choices is needed.

For any bounded local variable \(D\), let \([D]\) denote its spatial average, the \(L^2\) limit of averages over growing spatial cubes of translates by level-\(m\) sites. Here one level-\(m\) step acts by \(d_N/d_m\) bare sites. This is conditional expectation on the invariant sigma field. Indeed on \(L^2\) the averages are contractions, they fix invariants and converge to zero on differences of a function and its translate by a generator by boundary cancellation. The closed span of the differences is the orthogonal complement of the invariants. This proves the assertion without an ergodicity assumption. The same proof holds for the law with seeds. In such an average a local output variable may be replaced by its conditional mean given the bare field. The difference has zero correlation with sufficiently distant translates, by independence of seeds given the field and zero conditional mean, so its average tends to zero in \(L^2\). For a product of the two opposite tests that conditional mean is the product of the individual means.

**PROVED (reflection positivity).** A bare time site reflection \(\Theta\) about slices \(-k,k\) satisfies \(\mathbb E_\mu D\,\Theta D\ge0\) for real functions on either closed half (spatial boundary edges included). On finite rectangles this follows by conditioning on the two spatial slices, since the halves are independent given them and mirror one another. Pass to finite marginals, then to \(L^2\) by approximation. The bilinear form is symmetric with the Cauchy–Schwarz inequality by the quadratic inequality. We use the notation \(\Theta D\) for the reflected test. The two insertions of (20) lift to \(F,\Theta F\).

### 4.2. Observing an average from a time half

**PROVED (compression lemma, fixed cutoff).** If \(D\) is bounded, local and gauge invariant on a proper time arc of the infinite spatial cylinder, its average \([D]\) is measurable, up to null sets, from the variables on any specified adjacent pair of slices and the temporal edges joining them inside that arc. Here a proper arc uses consecutive time steps without closing the circle. We only need arcs omitting at least two steps.

First note a property of the single spatial-edge transfer factor
\[
                  K(a,b)=e^{-\beta_{\rm bare}s(ab^{-1})}.
\]
The linear span of \(K(a,b')\), varying \(b'\), is dense in the real continuous functions of \(a\) on the compact group, in the uniform norm. This holds also for products over any fixed finite set of edges. Indeed a finite signed measure annihilating all translates has zero integrated Gram form against itself. The positive power series from §2 then makes all entry-polynomial moments zero, so the measure is zero. Apply the Riesz representation and Hahn–Banach separation theorems. We use here \(\beta_{\rm bare}>0\) and faithfulness. It follows that a continuous function \(J(a,b,z)\), where \(a,b\) are arrays on those edges and \(z\) ranges over another compact finite product, can be approximated uniformly to any prescribed error by
\[
                      \int K(a,b')\,D_1(b',b,z)\,db' .             \tag{21}
\]
In (21) and below \(K\) denotes the product on the relevant edges. First approximate by sums of products of continuous functions of \(a\) and of \((b,z)\), then use the translates just proved dense, and replace each point mass at \(b'\) by a continuous probability bump, using uniform continuity.

Here are details of eliminating the first slice of an arc with at least two steps. It suffices to do the argument on finite rectangles and pass an \(L^2\) estimate for finite spatial averages to the limit. By a gauge change set all temporal links of the arc to identity, by multiplication along each temporal line from the first slice. Equivalently change spatial variables by those site rotations, leave the original internal temporal links as independent integration variables, and transform temporal links of the complement at the ends by the corresponding endpoint rotations. Haar is preserved conditionally on the original internal temporal links. The internal action uses the product \(K\) between slices and the spatial plaquette Boltzmann factors \(W(x)\) within each slice. The complement uses only the end slices and its own links. A gauge-invariant local \(D\) now depends on finitely many spatial links in the arc, and is invariant under common time-independent site gauge rotations. It may first be approximated in \(L^2\) by a continuous local gauge-invariant function, by density of continuous functions on its finite support and compact gauge averaging. This approximation costs no more for the spatial average since averaging is a contraction.

Use a finite set of spatial edges containing the first-slice reads, with their values \(a,b,c\) at the first three times. Denote all other reads by \(z\), including any further time variables. Approximate \(K(a,b)D(a,b,z)\) by (21), to relative additive error \(\epsilon K(a,b)\), possible by strict positivity on a compact set. Divide by \(K(a,b)\) and call the approximating observable \(D_0\). In the weighted integral, integrating in \(b\) and using \(b'\) as the new second-slice values gives exactly a replacement observable on the shortened arc,
\[
 D_2(b',c,z)=
 \frac{\int D_1(b',b,z)\,W_{\rm loc}(b,z)\,K(b,c)\,db}
      {W_{\rm loc}(b',z)\,K(b',c)} .                              \tag{22}
\]
Here \(W_{\rm loc}\) includes the second-slice spatial plaquettes touching the chosen edges, with any needed neighboring reads added to \(z\); \(z\) excludes \(a,b\). All factors involving the replaced values were included. Equation (22) is bounded for fixed finite data. The exact equality of integrals for \(D_0,D_2\) holds also against every insertion not reading the replaced second-slice edges in this gauge. Average the approximation (21) over common site gauge rotations of all arguments, including \(b'\). It stays within the same error and makes \(D_0,D_2\) invariant in the time-independent gauge. Thus each defines a gauge-invariant local observable in the original variables on its own arc, by undoing temporal gauge there. Using a different initial time for that gauge only changes the common rotation. In particular a distant spatial translate of \(D_0-D_2\) is an allowed extra insertion.

Consequently \(D_0-D_2\) has zero correlation with each sufficiently distant spatial translate of itself, also after passing to \(\mu\). Its spatial average is zero. Thus \([D]\) is approximable to arbitrary \(L^2\) accuracy by averages on the shortened arc. The same operation from the other end follows by reversing time. Iterate finitely often, with arbitrarily small total error, to the specified pair. The space of variables measurable on the pair is closed in \(L^2\), proving the lemma. There is no estimate uniform in \(N\) for the size or norm of this approximation.


### 4.3. Why the averaged signal is strictly positive

**PROVED.** Write \(Y_0=[F\,\Theta F]\). It is reflection invariant, and by §4.2 it is measurable from one half, since the two windows lie together in a proper arc which also contains an adjacent pair in that half. If \(E\) is an event determined by \(Y_0\), use \(1_E F\) in reflection positivity, with \(E\) represented on the first half. We get \(\mathbb E[1_E Y_0]=\mathbb E[1_E F\,\Theta F]\ge0\). Thus \(Y_0\ge0\) almost surely. Suppose \(E=\{Y_0=0\}\) has positive probability and let \(\rho=\mu(\cdot\mid E)\). It has the conditional Gibbs property. Indeed the average defining \(Y_0\) can omit all summands meeting any given finite link set without changing its \(L^2\) limit. Hence \(E\) is measurable modulo null sets outside each such set. Moreover \(\rho\) is invariant under finite gauge transformations and the global temporal center flips. Each \(F\) is invariant under a center flip on any time layer since it is gauge invariant on a proper arc, on which this flip is realized by a central gauge rotation on one side of the layer. Conditional reflection positivity holds using \(1_E\) exactly as above. Since \(\mathbb E_\rho F\,\Theta F=0\), Cauchy–Schwarz gives
\[
       \mathbb E_\rho[F\mid\text{complementary closed half}]=0 .     \tag{23}
\]

We now prove a local continuation fact for (23). It will convert a null identity in an unknown spatial phase to a null identity in a finite cube. Write \(x_{j,e}\) for spatial links at time \(j\), \(h_{j,v}\) for temporal links from time \(j\) at vertex \(v\). The complementary half initially known comprises all variables outside the open interval from \(-k\) to \(k\), including all \(x_{-k},x_k\) but no temporal links inside. Let \(\mathcal A\) be the sigma field of the currently known links, always with \(\mathbb E_\rho[F\mid\mathcal A]=0\).

**PROVED (one extension).** Take a finite set \(I\) of already known spatial edges in one slice, disjoint from the reads of \(F\). Suppose all the other links in plaquettes touching these edges are known, except possibly in the forward time plaquettes. Write \(a=x_{j,I}\) and
\[
             y_e=h_{j,v}x_{j+1,e}h_{j,v'}^{-1},\qquad e=(v,v')\in I .
\]
The unknown forward factors are \(K(a,y)\). All other factors involving \(a\) form a known strictly positive \(W(a,z)\) with \(z\) the remaining known variables. The same description works backwards with inverse temporal links. Delete the factors \(W(a,z)K(a,y)\) by dividing the probability law by them and normalizing. The new probability is equivalent to \(\rho\) and has \(a\) independent Haar, by the finite-set conditional Gibbs property. Under this deleted law, disintegrate given \(z\). The old zero conditional mean gives
\[
                 \int F K(a,y)\,d\rho_{\rm del}(\cdot\mid z)=0
                         \quad\text{for all }a
\]
for almost every \(z\), where the integral is over the remaining hidden variables (the integrand uses the indicated external value of \(a\)). Indeed first it holds for Haar-a.e. \(a\) and then by continuity for all \(a\). By the density used in (21) the conditional signed marginal on \(y\) with multiplier \(F\) is zero. Restoring the factors proves \(\mathbb E_\rho[F\mid\mathcal A,y]=0\).

When entering a previously unknown slice, site gauge rotations at the new vertices leave \(\mathcal A,y,F\) fixed and act freely by independent translations on the connecting \(h\)'s at those vertices. Haar averaging therefore gives the same zero conditional mean after adjoining these temporal links, and hence also the spatial \(x_{j+1,I}\). This holds in reverse time as well. Taking increasing finite sets extends the assertion to a whole countable set by the generating cylinder events.

**PROVED (two fronts and last seam).** Enlarge the spatial support bound \(R\) if needed to include all endpoints of \(F\)'s reads. Use exterior vertex sets \(\{v:\|v\|_\infty>R+i\}\) after \(i\) steps, and all edges with both endpoints in them. Advance from \(-k\) to \(0\) in \(k\) steps, and from \(k\) back to \(1\) in \(k-1\) steps. At each step use the edges with both endpoints in the **new** exterior. The current-slice plaquettes touching them have all vertices in the preceding exterior, since only a unit transverse step is needed. So the known-factor requirement holds, including the time plaquettes behind the front. No chosen edge meets \(F\). The new slice has no known incident links prior to that step. This proves the induction, including all stated temporal links (every exterior vertex is incident to an exterior edge).

Only the connections \(h_{0,v}\) from time 0 to 1 still extend through the spatial exterior. Use the first part of the extension once more on the exterior \(\|v\|_\infty>R+k+1\), varying \(x_{0,e}\). It gives zero conditional mean after adjoining the transported \(y_e\). Now both \(x_{1,e}\) and \(y_e\) on this exterior are known. For \(SU(2)\) they determine the \(h_{0,v}\) there up to a common central sign almost surely. Here are the details. The exterior graph is connected since any two vertices can be joined by going out to a sufficiently large cube surface and using its connected faces, without entering the excluded box. Two solutions differ by a stabilizer of \(x_1\). Its value at a root commutes with every loop holonomy there and determines all its other values by parallel transport. Two simple square loops at a far root in that graph can be chosen with disjoint edges. Under product Haar their holonomies are independent Haar. Almost surely they are noncentral and do not commute. In unit quaternions the centralizer of a nonreal element consists of quaternions with imaginary part parallel to its imaginary part, a circle of Haar measure zero; two nonparallel directions have only \(\{\pm1\}\) in common. Finite marginals of \(\rho\) are equivalent to Haar by its conditional Gibbs property. Hence the claimed stabilizer is exactly the common sign also under \(\rho\).

The sign ambiguity does not invalidate the conditional identity. Flipping the entire time-0 temporal layer preserves \(\rho,\mathcal A,y,F\), and exchanges the two possible exterior assignments. For any bounded function of those assignments its sign average is thus a function of the known data, so inserting it against \(F\) gives zero. More formally the regular conditional distribution of the exterior links given the known data is supported on that two-point fiber and is invariant under the flip. On inserting \(F\) the corresponding signed conditional measure is also flip invariant and has zero mass, hence vanishes. This allows adjoining the last exterior links. All conditional distributions here are on countable products of compact metric spaces.

The set \(D_0\) of links still unknown is now finite, contains all the reads of \(F\), and with its incident plaquettes fits in spatial radius \(R+k+O(1)<n/2\). Formula (23) has become the identity that the Wilson conditional integral of \(F\) over \(D_0\) is zero for almost every boundary configuration. That integral depends only on the finite boundary of \(D_0\) and is given by exactly the same local formula on the matching cube: there is no spatial wrap identification in this set or its incident plaquettes. Both finite boundary laws are equivalent to Haar (the time period is the same). Hence the conditional integral is also zero on the cube. Since the opposite insertion is in the initially known half, this contradicts (20). We conclude
\[
                              [F\,\Theta F]>0\quad\mu\text{-a.s.}   \tag{24}
\]
This use of local inversion requires no quantitative lower bound on an infinite-dimensional transfer eigenvalue.

### 4.4. Separation of the two measures

**PROVED.** Suppress the time coordinate on spatial shifts and put
\[
              M(v)=[B_0\, B_{v+t_* e_0}] .
\]
We have \(M(v)=M(-v)\) almost surely for \(v=u,2u\). To see this, the difference before averaging is odd under reflection in spatial direction 3 about the first center. Replace it by its bare conditional mean as in §4.1. On a finite rectangle, its product expectation with its translate along direction 3 is nonpositive when the corresponding spatial windows in direction 3 do not overlap on either side of the circle. Indeed use this direction as transfer time. The interval insertion kernel is skew-adjoint by reflection, and in (18) the coefficient is now \(-|A_{ij}|^2\). This argument uses only the finite thickness in the transfer direction, allowing arbitrary extent in the transverse directions. It passes to \(\mu\) at every fixed sufficiently large separation. The variance bound for a length-\(M\) average along direction 3 is therefore \(O(1/M)\), by bounding the finitely many short-lag terms and dropping nonpositive ones. Further spatial averaging contracts the \(L^2\) norm, which proves the equality.

For the statistic \(M(u)-M(-u)\) the unshifted value is almost surely zero. With the convention that translation reads the entry at the positive displacement, its value on the shifted pair is \(M(2u)-M(0)\). By translation invariance of spatial averages under the averaging subgroup and the evenness just proved,
\[
           2(M(0)-M(2u))=[F^{\rm obs}\,F^{\rm obs}_{t_*}]
                         =[F\,\Theta F]>0
\]
almost surely. The opposite shift convention changes only the sign of the test. These statements about averages can be implemented by finite observations. For each \(\epsilon>0\) choose a threshold near zero so that the limiting shifted absolute statistic exceeds twice the threshold with probability \(>1-\epsilon\), by (24). Then take a sufficiently large **finite** average, using \(L^2\) convergence under the unshifted law and the translated expression under the shifted law. Its absolute value exceeds the threshold with probability at most \(\epsilon\) under one law and at least \(1-2\epsilon\) under the other. These finite observable laws converge in TV along the extracted subsequence. Thus its liminf of full TV is at least \(1-3\epsilon\). As every spatial sequence admitted such a subsequence, (19) follows.


## 5. A necessary infrared consequence of the proposed bound on cubes

**PROVED (conditional implication, with the rate).** Suppose the target holds for \(m,\kappa\) and an unbounded list. Take any local limit along that list after taking accumulation laws as \(N\to\infty\) at each \(P\). Such extractions are possible by compactness on countable products. Denote by \(\mathcal I\) the invariant sigma field for all spatial translations in this limit, and by \(\theta\) reflection in time about zero. For every real continuous local level-\(m\) observable \(F\) of sup norm at most one let \(F^\circ=F-\mathbb E[F\mid\mathcal I]\). There is an integer \(j_0\) depending on the temporal extent of \(F\) and on the buffer in §1 such that in this limit
\[
  0\le \mathbb E\big[F^\circ\,\tau_j\theta F^\circ\big]
       \le 12\exp[-\alpha(j-j_0)]\qquad(j\ge j_0),
       \qquad \alpha=\frac{8\kappa}{3d_m}.                         \tag{25}
\]
where \(\tau_j\) reads \(j\) level-\(m\) time steps later. In particular the half-period test does not leave arbitrary translation-dependent slow local correlations unconstrained, despite ignoring every even momentum index on a given finite torus.

**Proof.** On a cube write \(L_0=Pd_m,\ b_0=L_0/2\) (here \(b_0\) is just a displacement), and
\[
           C_F(j,z)=\mathbb E[F\,\tau_j\tau_z\theta F]
\]
for a spatial vector \(z\) in level-\(m\) lattice units. Use a symmetric bare interval large enough for \(F\) and its reflection, and \(j_0\) large enough that for \(j_0\le j\le b_0\) both bare gaps are positive, uniformly in \(N\). In place of the second \(A\) in (18) one now has \(A^*\), so that the squared-coefficient formula works even for a nonsymmetric test. The resulting bilinear form on tests in the same time window is positive semidefinite and invariant under simultaneous spatial translations, by the same kernel expansion. It follows too that \(C_F(j,0)\) is log-convex in \(j\).

Fix any spatial axis \(i\), put \(W=b_0e_i\), \(O=F-\tau_W F\), and write \(d_{P,N}\) for the TV in the question. Axis permutation gives the same distance in each spatial direction. Bound the absolute time coordinate of all endpoints of \(F\)'s reads by \(c_F\) in the coarse lattice, and set \(w_P=\lfloor L_0/16\rfloor,\ s_P=b_0-2(w_P-c_F)\). The bounded product test \(F\,\tau_{s_P}\theta F\), translated in time by \(w_P-c_F\), lies in the two slabs for large \(P\). Hence \(C_O(s_P,0)=2(C_F(s_P,0)-C_F(s_P,W))\le4d_{P,N}\). At \(j_0\) the bound is 4. Thus by Cauchy–Schwarz and log-convexity, for \(j_0\le j\le s_P\),
\[
 |C_F(j,z)-C_F(j,z+W)|
    =\tfrac12|C_O(j,z)|
    \le 2\,d_{P,N}^{(j-j_0)/(s_P-j_0)}.                            \tag{26}
\]

There is a separate spatial estimate requiring no shift hypothesis. If \(z_i=0\) and \(|a|\le L_0/4\), then for large \(P\)
\[
 |C_F(j,z+W+ae_i)-C_F(j,z+W)|\le 8 |a|/L_0.                       \tag{27}
\]
In fact transfer now in direction \(i\), enclosing the two supports by intervals of the same bare length \(\ell\) about their spatial centers. We may take \(\ell<n/4\) by §1, for fixed \(F\) at large \(P\). In the eigenbasis the products of insertion coefficients \(A_{uv}B_{vu}\) are multiplied, at the antipode, by \((\lambda_u\lambda_v)^{n/2-\ell}/Z_n\). At offset \(a\) also multiply by \((\lambda_u/\lambda_v)^{a d_N/d_m}\), up to interchanging \(u,v\). At either extremal offset \(\pm L_0/4\) the sum of the absolute values of these weighted terms is at most one. Indeed apply Cauchy–Schwarz to the coefficients with these weights. The two sums of squared coefficients are reflected trace expressions bounded by one since \(|A|,|B|\le T^\ell\) pointwise and the intervening powers have nonnegative kernels. All exponents are positive, so zero eigenvalues can be omitted. For real \(y\) and \(|s|\le1\),
\[
                    |e^{sy}-1|\le |s|(e^y+e^{-y})
\]
by convexity or integration, using both signs. Apply it with \(s=4a/L_0,\ y=(n/4)\log(\lambda_u/\lambda_v)\). This proves (27), uniformly in the number of links.

For fixed \(z\), telescope from 0 to \(z\) one coordinate at a time. For each coordinate use (26) at both endpoints and (27) between their antipodal images. Taking the two limits and using \(s_P/P\to3d_m/8\) gives
\[
           |C_F(j,z)-C_F(j,0)|\le 12 e^{-\alpha(j-j_0)}.
\]
This holds for every fixed spatial vector with the same right side. Average \(z\) in increasing spatial cubes, using the elementary projection argument of §4.1. Time translation and reflection commute with the spatial projection. Subtracting the averaged expression gives (25), with positivity by approximating the projection by finite averages in the same time window.

**PROVED (spectral reading).** The nonnegative sequence on the left of (25), indexed by \(j=j_0+k,\ k\ge0\), is a moment sequence of a finite positive measure supported on \([0,e^{-\alpha}]\). To verify this, first approximate \(F^\circ\) by finite spatial differences from an average as above. For each such local test the bare formula at \(j_0\) assigns the nonnegative weights in (18) with the reflected insertion to the ratios \((\lambda_u/\lambda_v)^{d_N/d_m}\) in the appropriate order. For arbitrarily many subsequent \(k\) their moments are the reflected correlations. All such moments are bounded by four whenever the formula applies. Diagonal extraction over the cutoff, periods and finite approximants gives measures on \([0,\infty)\) with every fixed moment eventually bounded and tending to the desired value. Tightness follows from the first moment, and uniform integrability of each power from the next moment. A weak limit therefore represents the sequence. Any positive mass above the stated endpoint contradicts (25) by taking high powers. This is a necessary gap for the observed sector. It does not by itself identify that sector with a full continuum field algebra.


### 5.1. A gap in each translation phase, including whole half-spaces

**PROVED (still conditional only on the target).** In the same local limit, the invariant sigma field for **any one coordinate translation** equals the invariant sigma field \(\mathcal J\) for all spacetime translations, modulo null sets. In particular \(\mathcal I=\mathcal J\). Almost every conditional law \(\mu_\omega\) given \(\mathcal J\) satisfies, for its own covariances and variances,
\[
 \boxed{\quad |\operatorname{Cov}_{\omega}(F,G)|
    \le e^{-\alpha(j-j_b)}
        \sqrt{\operatorname{Var}_{\omega}(F)\operatorname{Var}_{\omega}(G)}
        \qquad (j\ge j_b).\quad}                                  \tag{25a}
\]
Here \(F,G\) may be arbitrary real square integrable observables on the two half-spaces with all link endpoints in \(t\le0,\ t\ge j\), respectively. The same statement holds with any coordinate as time. A possible buffer is \(j_b=2\lceil d_m R_m\rceil+6\). The rate in physical units is \(8\kappa/3\). In particular a translation-invariant mixture is allowed, but a phase with a gapless observed sector on a set of positive mixing measure is excluded.

First, (25) holds with any coordinate \(i\) as time, by axis permutation. For a transverse coordinate \(k\) and a real continuous local \(D\), put \(H=D-\tau_{e_k}D\), where \(e_k\) now denotes one lattice step. Its projection on the invariants of the transverse translations is zero, as is that of \(\theta_i H\) with \(\theta_i\) reflection in \(i\). Use (25), rescaling and taking the larger common window, for both tests. Cauchy–Schwarz in the reflected form gives
\(\mathbb E[H\,\tau_{je_i}H]\to0\).
By averaging \(j\), the squared norm of the projection of \(H\) on the \(i\)-invariants is zero. Thus every \(i\)-invariant is orthogonal to the differences \(D-\tau_{e_k}D\) and is invariant also in direction \(k\), by density. This proves the assertion on sigma fields.

Each \(\theta_i\) acts trivially on \(\mathcal J\). Indeed average the nonnegative reflected forms \(\mathbb E[D\,\tau_{je_i}\theta_i D]\) from all sufficiently large \(j\) up to a growing upper endpoint. The limit is \(\langle \Pi_{\mathcal J}D,\theta_i\Pi_{\mathcal J}D\rangle\) by the preceding conclusion, where \(\Pi_{\mathcal J}\) is the invariant projection. These projected functions are dense in the invariant subspace. A self-adjoint involution nonnegative there must be the identity, by testing \(H-\theta_i H\). Thus conditional laws given \(\mathcal J\) are invariant under translations and these reflections almost surely. They can be obtained by regular disintegration over a countable generating family modulo null sets, since the underlying \(L^2\) space is separable. For example take a countable dense family of invariant functions. Invariance follows by testing on a countable dense family of continuous local functions against invariant events.

We give some details about reflection positivity in the conditional laws. In the original local limit the reflected form
\[
                    \mathbb E[D\,\tau_j\theta D]
\]
is nonnegative for every continuous local \(D\) with all endpoints at times \(\le0\), \(j\ge j_b\). The temporal interval for the lift can be asymmetric. Its last bare time is at most \(\lceil R_m d_N\rceil+1\), and the reflected interval starts at or after \(j d_N/d_m-\lceil R_m d_N\rceil-1\). The other gap is positive on large enough cubes for fixed \(D,j\). Use (18) with the reflected insertion and pass to the limits. This works also for sums of such observables at different earlier times. For \(E\in\mathcal J\), approximate \(1_E\) in \(L^2\) by continuous local functions bounded by one. Translate each sufficiently far backwards in time that it also lies in this half-space. This leaves the errors unchanged. Multiply \(D\) by these functions and pass to the limit using \(\tau_j\theta 1_E=1_E\). Thus the form conditional on \(\mathcal J\) is nonnegative almost surely. The countable dense test argument and continuity give this simultaneously for all such local tests and integral \(j\ge j_b\). In particular it holds for centered tests, subtracting their conditional means inside each conditional law.

Let \(c_\omega(j)=\operatorname{Cov}_\omega(D,\tau_j\theta D)\). This is nonnegative and log-convex. In fact apply conditional Cauchy–Schwarz in the reflected form at \(j\) to \(D\) and its translate one step earlier, both centered, to get \(c_\omega(j+1)^2\le c_\omega(j)c_\omega(j+2)\). Its expectation is the left side of (25), since \(\mathcal I=\mathcal J\). For each fixed test, (25) implies \(\limsup_j c_\omega(j)^{1/j}\le e^{-\alpha}\) almost surely, by summing the expectations after multiplication by \(e^{(\alpha-\epsilon)j}\) for each positive rational \(\epsilon\). Log-convexity therefore gives
\[
              c_\omega(j)\le c_\omega(j_b)e^{-\alpha(j-j_b)}
                        \le \operatorname{Var}_\omega(D)e^{-\alpha(j-j_b)} .
\]
Indeed any larger consecutive ratio with positive denominator and numerator persists and contradicts the exponential rate, and a zero forces all subsequent entries to vanish. The second inequality uses ordinary Cauchy–Schwarz and conditional symmetries. Apply the countable dense family argument again. Conditional Cauchy–Schwarz in the reflected form for the centered \(F,\theta\tau_{-j}G\) gives (25a) first for real continuous local functions. Such functions are dense in the half-space \(L^2\)'s for each conditional law, proving the full assertion. This derivation uses the target on an unbounded list, with no quantitative convergence assumption on local marginals.

## 6. A local conditional covariance test equivalent in exponential rate

**PROVED.** There is an alternative reduction that costs only a polynomial, in both directions, uses the actual coarse observations, and keeps cancellation of shared shift-invariant information. It specifies small observables one could try to estimate. The price is conditioning, with a precise averaging law.

Take \(N>m\). Order the observed edges \(X_1,\dots,X_M\) in slab one and \(Y_1,\dots,Y_M\) in slab two by any fixed orders. For clarity take the last blocking step **before its independent link noises**. Denote the joint law of its predictions by \(\pi\) and the one-link output densities at prediction \(Q\) by \(K_e(v)\), suppressing the argument \(Q_e\). Explicitly, with \(\alpha=\beta_{N,p,m+1}c_p\),
\[
 K_e(v)=\exp[-\alpha s(vQ_e^{-1})]\big/\int\exp[-\alpha s(h)]\,dh .
\]
The \(K_e\)'s as functions on prediction space are bounded above and below by constants \(C_m,c_m'>0\) independent of \(P,N\), by the band and \(s\in[0,2]\). For the other comparison use the **same** \(\pi\) and replace every second-slab index by its spatial translate; distinguish all quantities in that calculation by a tilde.

For every \(i,j\), take pins \(z=(X_{<i},Y_{<j})\) sampled from their ordinary joint law under \(q\). Let \(\langle\cdot\rangle_z\) mean expectation under \(\pi\) tilted by the product of the corresponding \(K_e(z_e)\), normalized to mass one. In the tilde experiment use the same numerical pins at translated second-slab locations. Define
\[
 U_{ij}(u,v;z)=
 \frac{\operatorname{Cov}_z(K_{X_i}(u),K_{Y_j}(v))}
      {\langle K_{Y_j}(v)\rangle_z},
 \qquad
 B_{ij}=\tfrac12\,\mathbb E_{q}\int
       |U_{ij}(u,Y_j;z)-\widetilde U_{ij}(u,Y_j;z)|\,du .           \tag{28}
\]
Thus \(Y_j\) in the comparison is a fresh revealed value from the actual law conditional on \(z\). Each covariance is between two functions of **one predicted link each**. The pin factors are ordinary positive likelihoods. The two experiments need no independent draws of a large boundary.

Writing \(\delta=d_{\rm TV}(q,S_2q)\), one has
\[
          \boxed{\ \tfrac14\max_{ij} B_{ij}\le \delta
                       \le\sum_{ij}B_{ij}\le M^2\max_{ij} B_{ij}.\ } \tag{29}
\]
Indeed write \(p_{i,j}\) for the conditional density of \(X_i\) given \(X_{<i},Y_{\le j}\). The conditional product noise formula gives
\[
       p_{i,j}(u)-p_{i,j-1}(u)=U_{ij}(u,Y_j;z).
\]
Apply also the translated version. At \(j=0\) both densities agree. Telescope in \(j\) to bound the mean conditional TV for \(X_i\) given all of \(Y\) and \(X_{<i}\) by \(\sum_j B_{ij}\). Now telescope the joint densities in the order \(Y,X_1,\ldots,X_M\), keeping the ordinary factors on the prefix and the tilde factors on the suffix. The \(Y\)-marginals are identical and the suffix integrates to one. This proves the upper bound. Conversely the ordinary expectation of the TV between any two corresponding conditional densities given the same prefix is at most twice \(\delta\). Insert and subtract the tilde joint law in the integral with the ordinary prefix density; the two errors are bounded by the joint and prefix TVs. Both are at most \(\delta\) by projection. Apply this to \(p_{i,j}\) and \(p_{i,j-1}\) to prove the lower bound. Strictly positive densities allow these conditionals at every pin value. All statements hold for arbitrary orders, so the maximum can even include all choices of the two subsets pinned before the two probes, without a union bound.

Since \(M=O_m(P^4)\), exponential decay of the maximum in (29) in the specified limsup is equivalent to the target, allowing any strictly smaller rate to absorb the polynomial. The same is true with \(du\,dv\) in (28) and only \(z\) sampled from \(q\), by the fixed two-sided density bounds. A uniform bound on the unconditioned two-point functions does not supply (28) by this proof. In particular a zero answer for unconditioned open links would follow already by gauge invariance at distinct endpoints.


## 7. A sufficient two-cube test, using an entropy estimate along nearly cubic boxes

**CITED (motivation only).** Positive transfer and purity doubling appear for example in the unrefereed [two-dimensional \(O(3)\) trace argument](https://github.com/openai/math/blob/main/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/build/sections/trace.tex#L110-L260), locally `dl/o3trace/trace.tex` lines 110–260. For higher-dimensional context see [Grover, section III](https://arxiv.org/html/2611.07400v1) (HTML text lines 265, 582–603) and the [total purity preprint, section 4](https://rstation.ai/problems/yang_mills/papers/4) (HTML text lines 166–175 for its recursion), treated as unrefereed. Below I give a self-contained argument using **unit increments** of the sides and the entropy at each increment. No outside estimate is used to certify any value for the Yang–Mills partition functions.

**PROVED (conditional implication).** For a fixed bare coupling write \(Z(\mathbf n)\) for the ordinary Wilson partition function on a rectangle of integer lattice sides. Put
\[
 h(\mathbf n)=\frac{\log Z(\mathbf n)}{\prod_i n_i},
 \qquad h(t)=h(t,t,t,t),\qquad
 x(t)=(2t)^4[h(t)-h(2t)]=16\log Z(t,t,t,t)-\log Z(2t,2t,2t,2t).
\]
In each such comparison the coupling is **frozen**, including if it was selected for a different period. Vacuum terms proportional to volume cancel.

Here is a scalar threshold specified by analytic inequalities. For \(0\le p<\log 2\) put
\[
 R(p)=\frac{1-\sqrt{2e^{-p}-1}}{1+\sqrt{2e^{-p}-1}},\qquad
 J_a(r)=r^a(1+a\log(1/r)),\quad J_a(0)=0 ,
\]
and set
\[
 \Phi(v)=4\int_2^4 (4/a)^4\,J_a(R(a^3v/8))\,\frac{da}{a}.            \tag{30}
\]
Choose any \(x_*>0\) such that \(8(1+2^{-4})x_*<\log 2\),
\[
          R(8(1+2^{-4})x_*)<e^{-1},
          \qquad \Phi((1+2^{-4})x_*)<x_* .                         \tag{31}
\]
Such constants exist by the small-\(v\) estimate below.

**Unproved input (two ordinary cubes).** There is a finite physical length \(T>0\) and an unbounded list of allowed \(P\) such that, at the bare coupling of \((P,N)\),
\[
                    \limsup_{N\to\infty} x(\lceil Td_N\rceil)
                         \le x_*                                    \tag{32}
\]
for every sufficiently large \(P\) on the list. If the bare coupling is literally \(b_N\) independent of \(P\), there is just one limsup in (32). This input suffices for the proposed exponential TV conclusion, for **every fixed** observation level. It is stronger than needed in that it controls all excited states. We prove the implication.

### 7.1. One-direction inequalities

**PROVED.** The transfer representation in §2 works in every direction. With the other three sides fixed, write \(Z(s)=\sum_i\lambda_i^s\), extending to real \(s>2\) for this one coordinate only. The eigenvalues are nonnegative and square summable. Differentiation on compact subsets of \(s>2\) is justified by bounding \(\lambda^s|\log\lambda|^j\) by a constant times \(\lambda^2\) on the bounded spectrum for \(j\le2\), omitting zeros. For \(p_i(s)=\lambda_i^s/Z(s)\),
\[
 \frac{d}{ds}\frac{\log Z(s)}s=-\frac{\mathcal H(s)}{s^2},
 \qquad \mathcal H(s)=-\sum_i p_i(s)\log p_i(s).
\]
Indeed \(\mathcal H=\log Z-s(\log Z)'\), and \(\mathcal H'=-s\,{\rm Var}_{p(s)}(\log\lambda_i)\le0\). Hence \(h\) is decreasing in every coordinate, \(x(t)\ge0\), and increasing a side \(s\) by one at transverse volume \(A\) drops \(h\) by at most \(\mathcal H(s)/(A s(s+1))\).

At time \(t>2\), let \(p=2\log Z(t)-\log Z(2t)\). Then \(\sum p_i(t)^2=e^{-p}\). If \(p<\log 2\), the largest weight exceeds one half since it bounds that sum. The sum is at most the largest weight squared plus the square of the remaining mass, so
\[
               \sum_{i>0}(\lambda_i/\lambda_0)^t\le R(p).            \tag{33}
\]
For \(a\ge2\), if \(R(p)\le e^{-1}\),
\[
                         \mathcal H(at)\le J_a(R(p)).              \tag{34}
\]
In fact putting \(r_i=(\lambda_i/\lambda_0)^t\), expanding the entropy and using \(\log(1+u)\le u\) bounds it by \(\sum_{i>0}J_a(r_i)\). On \([0,e^{-1}]\), \(J_a\) is increasing and convex, since its second derivative in the interior is \(a^2r^{a-2}((a-1)\log(1/r)-1)\). Convexity and vanishing at zero bound the sum by \(J_a(\sum r_i)\). Also \(R\) is convex increasing on its interval: it is the inverse on \([0,1)\) of the increasing concave function \(2\log(1+r)-\log(1+r^2)\), whose derivative is \(2(1-r)/((1+r)(1+r^2))\).

### 7.2. Doubling, without holding the transverse spectrum fixed

**PROVED.** For any sequence \(t\to\infty\) of base lengths, with possibly varying coupling, if \(\limsup x(t)\le u\) and
\[
 v=u+\eta/16,\qquad 8v<\log 2,\qquad R(8v)<e^{-1},
                   \qquad \Phi(v)<\eta,                            \tag{35}
\]
then \(\limsup x(2t)\le\eta\).

Walk from the \(2t\)-cube to the \(4t\)-cube by increasing all four sides by one in succession, starting each round at a cube of side \(s\). At the start of any individual increment, let \(\mathbf n\) be the current sides, \(A\) the transverse volume, and \(y=(4t)^4[h(2t)-h(\mathbf n)]\). For as long as \(y\le\eta\), the directional \(p\) at length \(t\) with those transverse sides satisfies
\[
 \begin{aligned}
 p&=2t A\,[h(t,\text{transverse})-h(2t,\text{transverse})]\\
  &\le 2t(s+1)^3 [h(t)-h(\mathbf n)]\\
  &\le \frac{((s+1)/t)^3}{8}\,[x(t)+\eta/16].
 \end{aligned}                                                     \tag{36}
\]
This uses coordinatewise monotonicity and \(s\ge2t\). Apply (34) with \(a=s/t\). The increment of \(y\) is at most
\[
        \frac{(4t)^4}{s^4(s+1)}
             J_{s/t}\!\left(R\!\left(\frac{((s+1)/t)^3}{8}
                                     [x(t)+\eta/16]\right)\right).
\]
There are four such bounds per round. Their sum through \(4t-1\) has limsup at most \(\Phi(v)\), by Riemann sums, monotonicity and continuity (first majorize \(x(t)\) by \(u+\epsilon\) for small fixed \(\epsilon>0\)). This also bounds a partial sum stopping just after a first crossing of \(\eta\), since the last increment started below the threshold and all bounds are nonnegative. Hence no such crossing is possible eventually. The terminal \(y\) is \(x(2t)\), proving (35).

**PROVED (small input).** We have
\[
                         \Phi(v)\sim 16v^2\qquad(v\downarrow0).      \tag{37}
\]
Indeed \(R(a^3 v/8)=(a^3/16)v(1+O(v))\) uniformly for \(2\le a\le4\). Set \(l=\log(1/v),\ a=2+z/l\) in (30). After division by \(v^2\), the power contributes \(e^{-z}(a^3/16)^a(1+O(v))\), and \((1+a\log(1/R))\,da\) contributes \((a+O(1/l))\,dz\). The prefactor \(4(4/a)^4/a\) is bounded. Extend the integrand by zero beyond \(2l\). Dominated convergence with a constant times \(e^{-z}\) gives \(4(4/2)^4(2^3/16)^2=16\) after integration. This analytic limit is not a numerical computation of a threshold.

To iterate, set \(c=\Phi((1+2^{-4})x_*)/x_*<1\), and take any \(c'\in(c,1)\). Convexity of the integrand on the indicated range and \(\Phi(0)=0\) give \(\Phi((1+2^{-4})u)\le cu\) for \(0<u\le x_*\). Thus (35) applies with \(\eta=c'u\). Once \(u\) is sufficiently small, (37) permits \(\eta=C u^2\) with **any fixed** \(C>16\), since then \(v/u\to1\). After a fixed number of geometric steps we may also ensure \(Cu<1\). Iterating the quadratic bound on \(Cu\) proves that for some \(C_1,c_1>0\) independent of \(P\),
\[
          \limsup_{N\to\infty} x(2^j\lceil Td_N\rceil)
                    \le C_1 e^{-c_1 2^j}\quad (j\ge0) .             \tag{38}
\]
Each application is to a sequence of lattice sizes tending to infinity, and only finitely many applications are required for any fixed \(P\).

### 7.3. From that test to the slab law

**PROVED.** For fixed large \(P\), put \(t=2^j\lceil Td_N\rceil\) with \(2t\le n<4t\), \(n=Pd_N\). In taking limsups \(j\) has only finitely many possible values and \(2^j\) is bounded below by a positive constant times \(P/T\) for large \(N\). The directional \(p\) with temporal length \(n/2\) and cubical transverse side \(n\) is at most
\[
           n^4[h(t)-h(4t)]\le16x(t)+x(2t).
\]
This follows by monotonicity and telescoping. By (33), (38) and \(R(p)=O(p)\) near zero, the entire normalized excited trace at \(n/2\) has limsup \(O(e^{-c_2 P})\) for some \(c_2>0\). In (1) divide every trace by the corresponding power of \(\lambda_0\). Both \(2g\) and \(2(n-g)\) are at least \(n/2\) for sufficiently large \(P\), by §1. The odd trace is bounded by the excited trace just estimated, the even trace by one plus that trace, and the normalized denominator is at least one. This gives the requested inequality on the list with any sufficiently small positive \(\kappa<c_2/2\), discarding finitely many periods.

The missing input (32) is an absolute, order-one accuracy requirement on the log partition functions after cancellation, however large the bare lattice. An extensive error of the kind in (12) does not certify (32).


## 8. Free-field comparison

**PROVED (scalar case, including full slab TV).** Take the nearest-neighbor massless real Gaussian on the periodic \(n^4\) lattice, \(n\) divisible by four, with its constant mode set to zero. Its density on that hyperplane is proportional to the exponential of minus half the sum of squared forward differences. Let \(a=2\lfloor n/16\rfloor\) be the separation of the two boundaries of one slab. Then full two-slab TV for the half-period shift has a limit strictly between zero and one. Here is a formula by finite products with a summable tail.

Use a real orthonormal spatial Fourier basis. A pair of conjugate frequencies contributes two independent real coordinates (sine and cosine) with identical covariance. A self-conjugate frequency contributes one. Thus one can count one real coordinate for each spatial frequency \(k\in[-n/2,n/2)^3\cap\mathbb Z^3\). Only odd \(k_1\) matter, since even \(k_1\) are unchanged under the shift and independent of the odd part, including the sector containing the removed zero mode. For odd \(k_1\) put
\[
 \xi=2\operatorname{arsinh}\sqrt{\sum_{i=1}^3\sin^2(\pi k_i/n)}.
\]
The temporal precision is \(2\cosh\xi\) on the diagonal and \(-1\) between neighbors. This follows by the Fourier difference multipliers. Its normalized covariance at distance \(d\in[0,n]\) is
\[
                R(d)=\frac{\cosh((n/2-d)\xi)}{\cosh(n\xi/2)} .
\]
Indeed \(R\) solves the homogeneous recurrence off zero and is one at zero, so is proportional to the inverse column. In particular for \(k=(1,0,0)\) the opposite-slice correlation tends to \(\operatorname{sech}\pi\). The two paths around the temporal circle both contribute. The sign agreement test at the two centers gives limiting lower bound \((2/\pi)\arcsin(\operatorname{sech}\pi)>0\) on TV. For correlation \(\rho\), write the two standardized normals as projections of a circular normal onto unit vectors meeting at angle \(\arccos\rho\). Their signs disagree with probability \(\arccos(\rho)/\pi\) by the uniform polar angle, and the shift flips just one sign.

For the full law one may retain just the two endpoints of each slab in each odd mode. The conditional interiors are the same Gaussian bridges under the two comparisons by the nearest-neighbor density and simultaneous sign symmetry on a bridge. The standardized endpoint vector in one slab has off-diagonal covariance \(R(a)\), and the cross covariance between slabs has diagonal \(R(n/2)\) and off-diagonal \(R(n/2-a)\). Taking endpoint sums and differences and normalizing their variances gives two independent bivariate standard-normal pairs with correlations
\[
 \rho_+(k,n)=\frac{\cosh(a\xi/2)}{\cosh((n-a)\xi/2)},\qquad
 \rho_-(k,n)=-\frac{\sinh(a\xi/2)}{\sinh((n-a)\xi/2)} .
\]
These formulas follow by adding and subtracting the entries and using the sum and difference formulas for \(\cosh\). We take \(n\) large enough that \(a>0\). The shifted law changes both correlations to their negatives.

Consequently the answer in the limit is the limit as \(K\to\infty\) of the TV between the two finite products of such normal pairs over odd \(k_1,\ |k|\le K\) in \(\mathbb Z^3\), with correlations respectively
\[
 \pm\left(\frac{\cosh(\pi|k|/8)}{\cosh(7\pi|k|/8)},
          -\frac{\sinh(\pi|k|/8)}{\sinh(7\pi|k|/8)}\right),
\]
where the overall sign specifies the comparison. To verify convergence, \(n\xi\to 2\pi |k|\) for fixed \(k\), so every fixed finite product converges in TV by continuous nonsingular Gaussian densities and Gaussian domination. Also \(n\xi\ge c |k|\) with an absolute \(c>0\), by the sine chord inequality and the positive lower bound on \(\operatorname{arsinh}(x)/x\) on \([0,\sqrt 3]\). Hence \(|\rho_\pm|\le C e^{-c'|k|}\) uniformly. For one standardized pair of correlations \(\rho,-\rho\), the affinity \(\int\sqrt{pq}\) is \(\sqrt{1-\rho^2}\) by integrating the product square root (the mixed terms cancel). Affinities multiply, and TV is at most the square root of one minus squared affinity, by Cauchy–Schwarz on \(|\sqrt p-\sqrt q|(\sqrt p+\sqrt q)\). Thus the omitted tail changes TV by at most \(\sqrt{\sum_{\rm tail}\rho_\pm^2}\), summing over both coordinates, uniformly tending to zero. The limiting product of affinities is positive since each term is positive and the squares of the correlations are summable. This proves the strict upper bound below one.

**PROVED (also a linearized gauge version).** Take independent copies of this Gaussian for every link direction and color as a periodic vector potential \(A\), and observe its curl \(dA\). These observations are invariant under adding a gradient. On the spatial frequency along direction 1 with index \(h=1,2\), the spatial \(12\)-curl equals the forward-difference multiplier in direction 1 times \(A_2\). The real cosine component after variance normalization therefore has the same normalized time covariance as above (a fixed phase rotation of the sine and cosine pair). Write the resulting color vectors as \(X_h(t)\). They are independent across \(h\), with covariance \(I\) at a given time and \(\rho_h I\) across the two centers, \(\rho_h\to\operatorname{sech}(\pi h)>0\). All reads use only spatial plaquettes on the specified slice. Even requiring invariance under a common orthogonal color rotation, use
\[
          D(t)=e^{-|X_1(t)+X_2(t)|^2}-e^{-|X_1(t)-X_2(t)|^2}.
\]
It is bounded by one and changes sign under the shift. With \(h_G\) colors, the opposite-slice product expectation is
\[
      2\big[(25-4(\rho_1+\rho_2)^2)^{-h_G/2}
            -(25-4(\rho_1-\rho_2)^2)^{-h_G/2}\big]
\]
by the calculation of (17) with variance two. It has strictly positive limit and lower bounds TV. This comparison is for a free curl field. The test is not asserted gauge invariant for an interacting link field, and this is not a construction satisfying Appendix A.


## 9. An exponential **conditional** separation estimate for the represented law

**PROVED (SU(2), with S).** Here is an estimate in the direction of a local description of the problem at the fixed mesh. Let \(\mu\) denote the law of **all** level-\(m\) links. Split the links into \(A,D,C\), with the minimum maximum-norm torus distance between the endpoint sets of \(A\) and \(C\) at least \(r\), in level-\(m\) sites. Denote the cardinalities of the link sets by \(|A|,|C|\). For every sufficiently late fixed \(m\), uniformly in \(N\ge m\) and the allowed periods,
\[
 \boxed{\quad
    \mathbb E_{\mu_D}\,
    d_{\rm TV}\big(\mu_{A,C\mid D},\,\mu_{A\mid D}\otimes\mu_{C\mid D}\big)
          \le C_m\min(|A|,|C|)\,e^{-c_m r}\quad}                    \tag{39}
\]
with positive constants. Empty sets are harmless. This is an averaged approximate Markov property. The separating links \(D\) are **revealed**. In the question they are integrated out. In particular, even an exact Markov property would leave open the transmission of a spatially varying signal through the separator.

The difficulties for (39) are the exact inventory constraint, signs, and potentially small values of the forced gas. The proof uses reflection positivity for probabilities of many high-curvature cells, extension of small connections over SU(2) cells, and a two-copy expansion. We will only divide by gas values of **real configurations** with a finite link-change bound. In particular we shall not assume positivity or a lower bound for a restricted family sum.

### 9.1. Bounds available before the expansion

**PROVED.** Use the notation of §3, including \(B=\lceil(\log b)^2\rceil\) for the cover radius when it occurs in this section. A bound written \(b^{O(1)}\) is by a fixed power for late \(m\), independent of the period and \(N\). Write the density as \(\rho=e^{-F}g/\mathcal Z\). At \(N=m\) use the bare choice \(g=1\), for which (39) is immediate beyond plaquette range. Take \(N>m\) below.

The explicit exponent has a decomposition \(F=\sum_a\Phi_a\), where \(\Phi_a\) reads links with both endpoints in \(D_a\), with
\[
 \sup_z\sum_{a:z\in D_a}\|\Phi_a\|_\infty e^{\lambda_m\operatorname{diam} D_a}
                    \le b^{O(1)},\qquad \lambda_m^{-1}\le b^{O(1)}. \tag{40}
\]
In fact expand each squared row as a double sum. The selector reads to distance at most \(r_c\log(2/\tau)+O(1)\) by the chord bound. Each pair of slots needs that radius plus at most the sum of its lengths. For the other atoms use their total lengths plus a constant for flags. The exponential width pays for these lengths, using \(\|\operatorname{curv}\|\le 2\) and the absolute coefficient bounds. The regular terms have radius at most \(C B\nu\) about their anchor including flag queries, since the radius-\(B\) balls in a connected cover can be joined by steps of at most \(2B+1\) between centers. For a sufficiently small constant times
\[
         \min\{1,\sigma,B^{-1},(1+r_c\log(2/\tau))^{-1}\}
\]
as \(\lambda_m\), the weighted sum with twice that exponent at each **anchor** is bounded by \(b^{O(1)}\), including the coupling and the finite channel average. To pass to a site \(z\) in the read set retain the penalty \(e^{-\lambda_m\operatorname{dist}(z,\mathrm{anchor})}\), including the anchor in the set. Its sum is \(O((1+\lambda_m^{-1})^4)\). This proves (40). The relevant definitions are RG/PathActions.lean lines 24–48, 71–97, 145–172, 197–229, RG/Activities.lean lines 37–40, 98–111, 131–132, RG/Masks.lean lines 85–111, 145–167 and Lattice/Support.lean lines 44–74.

On changing \(s\) links arbitrarily, the ratio of the **full densities** in either order is at most \(\exp(2s\beta_{N,p,m+1}c_p)\), by comparing the integrands in the last product noise, RG/Block.lean lines 48–68. This coefficient is \(b^{O(1)}\) by S and the band. Thus for such configurations \(U,V\)
\[
                 |\log g(U)-\log g(V)|\le b^{O(1)}s.               \tag{41}
\]
Here we used (40). Also, for two configurations \(U,V\) agreeing on \(D\), let \(U',V'\) exchange their \(A\) variables. Terms in (40) not touching both endpoint sets cancel, whence
\[
       |F(U)+F(V)-F(U')-F(V')|
             \le b^{O(1)}\min(|A|,|C|)e^{-\lambda_m r}.            \tag{42}
\]

### 9.2. Many exceptional plaquettes

**PROVED.** Fix a sufficiently small constant \(\varepsilon>0\) (chosen below). Call a plaquette exceptional if its chord exceeds \(\varepsilon\tau\). Partition each coordinate circle into integer intervals of lengths in \([M,2M]\) with \(M\) of order \(\tau^{-1/2}\). Use the resulting four-dimensional closed cells, permitting shared faces. There is ample room for these intervals since \(Pd_m\) eventually exceeds every fixed power of \(b\). Call a cell marked for a field if any of its contained plaquettes is exceptional. For any \(s\) distinct specified cells,
\[
          \Pr_\mu(\text{all }s\text{ marked})
                   \le \exp[-H^{2-o(1)}s].                         \tag{43}
\]
The \(o(1)\) in this and subsequent probability upper bounds permits absorbing fixed positive constants in the exponent.

To prove this, put \(\ell=l_{m-1}\), \(m\ge1\). By RG/History.lean lines 88–109, \(\log\ell\ge J(m)^2\log 2\) from the columns bound (lines 40–52), while S gives \(\ell=H^{o(1)}\). Thus \(\ell\) dominates \(R_m d_m=O(J(m)+1)\). Tile by cubes of side \(\ell\) with any common integral offset. There are \(P d_{m-1}\) tiles along each axis, an even number. Let \(E_i\) denote existence of an exceptional plaquette with all vertices in the central subcube of tile \(i\), trimming \(\lceil \ell/4\rceil\) from each side. Tile events lift via conditional expectations to nonnegative bare observables strictly inside the tiles, with products lifting to products by the seed independence. Reflections in tile boundaries take them to their reflected partners by the symmetries. The sign or base change of an oriented plaquette has no effect on the property since the whole geometric plaquette is used.

For clarity, the chessboard inequality needed here follows as follows. Write \(p(I)\) for the probability on a subset \(I\) of the \(h\) tiles that all corresponding events occur. By bare site reflection positivity, cutting along two opposite grid hyperplanes gives \(p(I)^2\le p(I_1)p(I_2)\) where the two new patterns each reflect one half to the other. Use §4.1's finite-volume conditional proof in the cut direction. Divide by \(p(\mathrm{all})^{2|I|/h}\), noting \(|I_1|+|I_2|=2|I|\). The full probability is positive by strictly positive output density and disjoint tile interiors. Choose a maximizer of the normalized probability with fewest neighbor disagreements of the tile indicators on the periodic grid. If there is a disagreement, cut there. Both reflections must maximize, and the mean of their disagreement counts is strictly less than the original, since the internal counts are doubled in their respective reflections and both cut seams have no disagreement. This is impossible. Hence the maximum is one, by the constant patterns.

Every exceptional plaquette costs at least \(H^{2-o(1)}\) in \(W\), by either clip branch and S. Use \(g\le1\), (5) and \(\log\mathcal Z\ge-C(Pd_m)^4\log b\) as in §3.1. The full dissemination probability is at most \(\exp[-h H^{2-o(1)}]\), since \((Pd_m)^4=h\ell^4\) and \(\ell^4\log b=H^{o(1)}\). Thus \(p(I)\le\exp[-|I|H^{2-o(1)}]\).

From the specified cells choose a non-neighboring subfamily of size at least a fixed fraction by greedy removal of a cell and its touching neighbors. For each, choose a possible exceptional plaquette. Different choices in this list are separated by at least \(M\gg\ell\). A positive fraction are centrally contained in distinct tiles for some one offset, by averaging the offset uniformly modulo \(\ell\) in the four coordinates. Use the preceding bound for this choice. The cost of taking the union over plaquette choices is at most \((C M^4)^s\), absorbed since \(\log M=O(\log b)=H^{o(1)}\). This proves (43). For the union of the marked cells of any **two** fields with individual law \(\mu\), the same estimate holds. Indeed one field must account for at least half of the prescribed cells, and we may sum over assignments. No independence between the fields is needed.


### 9.3. Local removal of flags

**PROVED (repair lemma).** One can take \(M=\lceil\sqrt{K/\tau}\rceil\) for a fixed sufficiently large \(K\), then \(\varepsilon>0\) fixed sufficiently small. Given a set of marked cells containing all cells marked for \(U\), there is a field \(U^0\) agreeing with \(U\) on every unmarked cell and with no flags anywhere. Its value on a cell can be chosen by a rule reading the marked pattern and input only within a fixed number of cells. In particular divide the marked cells into components \(i\) by joining cells having even a vertex in common. For any subset \(X\) of these components we can use the original field on the components in \(X\), the repaired field on the rest. Denote this field by \(U^X\). Its flags are exactly the original flags belonging to the components in \(X\). It differs from \(U\) on at most
\(C M^4\sum_{i\notin X} k_i\) links, with \(k_i\) the number of cells in component \(i\).

Here is a construction. Use the cubical faces of the partition, in increasing dimension, including the four-cells themselves. Every face contained in an unmarked cell is fixed. Every such face admits a gauge with all its links within \(C/M\) of the identity. Indeed the axial tree argument of §3.2 takes at most \(C M\) swaps for a *single appended edge*, so this follows from \(M^2\varepsilon\tau\le 1\), ensured by choosing \(\varepsilon\) after \(K\). Its plaquette chords are at most \(1/M^2\). Work in unit quaternion coordinates on \(SU(2)\). The chord distance and the ordinary round or extrinsic distances are comparable with fixed constants: the faithful representation has injective differential (otherwise an entire one-parameter subgroup is killed), so compare near the identity by smoothness and elsewhere by compactness. Left and right multiplication are isometries for the round distance.

Inductively fill all unfixed faces of dimension \(j\) leaving their boundaries unchanged, maintaining the existence of a gauge with link distances at most \(C_j/M\) and curvature chords at most \(C_j/M^2\) there. All constants here can be fixed independent of \(K\) under the preceding \(1/M^2\) bound on fixed faces. For dimension one, set free links to the identity. Suppose \(2\le j\le4\). First make a single boundary gauge in which all boundary links are within \(C/M\) of the identity. The faces of dimension below \(j\) already have individual such gauges. Choose new gauge values at corners, then extend successively over the boundary faces of dimensions \(i=1,\ldots,j-1\). On an \(i\)-face compare the gauge already chosen on its boundary with the face's individual gauge. The left quotient of the two gauges is a map to \(SU(2)\) with distances \(O(1/M)\) on adjacent boundary vertices: this follows by writing the two transformed versions of the same link and using the triangle inequality. Extend this quotient over the face with the same type of bound, and multiply the individual gauge on the left. This retains the choices on the boundary.

For \(i=1\) use a shortest arc between endpoint values. For \(i=2,3\), the graph distance on the face boundary is bounded by a constant times ambient distance between its vertices. For points on meeting facets go via their common facet intersection by coordinate steps, and for opposite facets use the side bound and their separation at least \(M\). Thus the quotient map is \(C/M\)-Lipschitz in ambient distance. Its image omits a round ball in the three-sphere of radius bounded below by a positive constant depending only on \(C\). Indeed for fixed small \(\delta>0\) cover the boundary grid by \(O_C(\delta^{-(i-1)})\) patches of image diameter at most \(\delta\), by subdivision at scale a small multiple of \(\delta M/(1+C)\). The \(2\delta\)-balls about representatives have total volume \(O_C(\delta^{3-(i-1)})\), smaller than the sphere volume. We may take \(M\) as large as needed. Stereographic projection from an omitted point is uniformly Lipschitz on the image, and the inverse projection is globally Lipschitz in Euclidean distance by its rational formula. Extend each projected coordinate by the infimum of its values at boundary vertices plus a Lipschitz constant times the distance to that vertex. This agrees on the boundary and has the prescribed Lipschitz bound, proving the extension. The dimension restriction \(i\le3\) is important.

It remains to fill the \(j\)-face with the specified gauged boundary links. On a collar of width \(M/4\) project vertices radially from the center to the boundary, rounding to a nearest boundary grid point, fixing boundary vertices. Adjacent vertices project within bounded distance: after scaling the box to a centered unit cube, radial projection divides by a maximum norm bounded away from zero there, and the original side lengths have bounded ratio. Join adjacent images by boundary paths of bounded length, using the given edge on the boundary and reversing paths on reversal. Assign to a collar edge the product along that path. These links have distances \(O(1/M)\) from the identity. Their plaquette chords are \(O(1/M^2)\). Indeed a projected square is a bounded length boundary loop. For large \(M\) none of the coordinate faces in which its edges lie are opposite to one another. There is a boundary grid vertex within bounded distance on all these facets, by setting each specified coordinate to its facet value and the rest to coordinates of a loop vertex. Join it to all loop vertices by coordinate paths in fixed order. For each boundary edge, both paths to its endpoints lie in a common facet containing that edge. The triangle formed using these paths is reduced by a bounded number of commutations and cancellations there, with each commutation costing \(O(1/M^2)\) by the already assigned curvature. Multiplying the triangles proves the claim. This also covers \(j=2\).

Write the small collar links as \(\exp(Y_e)\) with \(Y_{-e}=-Y_e\) and \(|Y_e|=O(1/M)\). The oriented sum on a collar square is \(O(1/M^2)\) by the first-order product expansion and the plaquette bound. Multiply the \(Y_e\)'s by a scalar cutoff equal to one on the boundary and zero at distance at least \(M/8\) from it, with Lipschitz constant \(O(1/M)\), sampled at edge midpoints. Put identity links farther inside. On a square meeting the nonzero cutoff the change of cutoff across its edges is \(O(1/M)\), so the new oriented sum is still \(O(1/M^2)\). Exponentiating gives the required curvature and link bounds. Undo the boundary gauge using any extension of its vertex values to the interior. This preserves curvature and leaves a gauge with the desired link bound. This proves the induction.

Choose \(K\) above all the resulting curvature constants. The final plaquettes are healthy. The procedure can use fixed choices from the input data at each face. It uses only that face, its boundary data, and the incident-cell tests deciding which lower faces are fixed. Thus its input range in cells is bounded by a dimension-dependent constant. The construction is used pointwise below, so no random choices or measurability of a selector are required. Components of marked cells have disjoint vertex sets, and their boundary links shared with unmarked cells are unchanged. Each plaquette lies in some cell, and any original flag lies in just one marked component because an offending plaquette is exceptional. These observations give all the assertions for \(U^X\).


### 9.4. A partition expansion with controlled total absolute coefficients

**PROVED.** Fix the marked cells as in §9.3. Write \(I\) for the set of their components, \(F_i\) for the original flags in component \(i\), \(F_X=\bigcup_{i\in X}F_i\) and \(k_X=\sum_{i\in X}k_i\). Some \(F_i\)'s may be empty. Put
\[
        Z_U(X)=g(U^X)>0,\qquad
        \frac{Z_U(I\setminus X)}{Z_U(I)}\le e^{b^{O(1)}k_X}.         \tag{44}
\]
The inequality follows from (41) and the repair lemma. These \(Z_U\)'s are gas values, distinct from the bare partition functions in §2.

We give the expansion and its bounds explicitly. It uses RG/Activities.lean lines 42–60, 77–85, 102–138, RG/Masks.lean lines 85–111, and (495) of Appendix A lines 24–29. Label \(a\) has support \(P_a\), nonempty inventory \(J_a\subset P_a\), value \(K_a\), bound \(k(a)\), and \(\nu_a=\nu(P_a)\). Use \(c>0\) for the common positive lower bound on the cover exponent. We have
\[
             \sup_z\sum_{a:z\in P_a} k(a)e^{c\nu_a}
                        \le e^{-H^{1/5}}.
\]
Ignore labels with \(J_a\not\subset F_I\). Let \(L_a\) be the nonempty set of components hit by \(J_a\), and \(T_a\supset L_a\) the components meeting the support enlarged by two sites, enough for all flag queries. On \(X\supset L_a\) the value at \(U^X\) depends on \(X\) only through \(X\cap T_a\), since the repaired field is fixed before any components are restored. Expand on this Boolean cube:
\[
 \begin{split}
       K_a(U^X)&=\sum_{R\subset (X\cap T_a)\setminus L_a} d(a,R),\\
       d(a,R)&=\sum_{Q\subset R}(-1)^{|R|-|Q|}K_a(U^{L_a\cup Q}),
       \qquad |d(a,R)|\le 2^{|R|}k(a).
 \end{split}
\]
This is inclusion-exclusion, and a label used with this summand is attached to the vertices \(L_a\cup R\) of \(I\). Independently of the field,
\[
                  |T_a|\le C(1+B\nu_a/M).                         \tag{45}
\]
Indeed there is a tour through the centers of the connected cover of length \(O(B\nu_a)\), using a tree of adjacent balls. From those centers one reaches representatives of all components met within \(O(B+1)\). Distinct components have mutual separation at least \(M\), since they are unions of non-touching grid cells. Thus representative centers along the tour are separated by at least \(M/2\) for late \(m\), proving (45).

In the exact family sum for \(Z_U(X)\) first require only that the inventories of selected labels partition \(F_X\), and that each attachment lies in \(X\). Enforce disjoint supports by multiplying by
\(\prod_{a<a'}(1-{\bf1}_{P_a\cap P_{a'}\ne\varnothing})\).
This is equivalent to the original requirement because disjoint supports imply disjoint inventories. For a fixed choice of labels and attachments join the vertices of each attachment. This gives initial components in \(X\), with unused vertices as singletons. A label belongs to a unique initial component. An overlap of supports within one initial component gives zero and can be discarded. Between initial components form the simple graph with an edge if any pair of their labels has intersecting supports. Expand the exclusion product over these edges (one exclusion per neighboring pair of components suffices). Group edge subsets by the connected components they form. For each connected group the coefficient is the alternating sum over connected spanning subgraphs of the induced graph on its initial components, with the one-vertex coefficient equal to one.

Consequently \(Z_U(X)\) is a sum over partitions of \(X\), with a product over the blocks of each partition. Each block comes with choices of labels and attachments, the weight being the product of its \(d(a,R)\)'s times the last connected coefficient. We keep these choices as part of the term, calling them its decoration. A singleton with no labels is allowed just when it has no flags, with weight one. All choices inside a block are independent of the partition outside: the inventories there must cover exactly the flags of that block, every attachment is inside it, and exclusion edges to other blocks are absent in this expansion. The numbers \(d(a,R)\) always use the original fixed marked pattern and repair. In particular **the sum on any remaining vertices is exactly \(Z_U\) on that subset**, even if some supports could overlap labels already selected elsewhere. This assertion uses the expansion of the exclusions.

Let \(\nu_{\rm tot}\) be the sum of \(\nu_a\) for all labels used. For a fixed \(\zeta>0\) small enough independently of \(m\), the decorated expansion satisfies
\[
 \sum_{\text{decorated partitions of }X}
       e^{\zeta\nu_{\rm tot}}\,|\text{weight}|
                           \le \exp(|F_X|).                        \tag{46}
\]
Here and below a disconnected graph has connected coefficient zero. We prove this estimate to control the combinatorics and signs.

First the absolute connected coefficient of a finite graph is bounded by its number of spanning trees. Order the edges and scan those present, accepting each edge that joins two components. Connected edge sets yielding a fixed tree consist of the tree and any subset of edges whose endpoints are already joined by earlier tree edges. This follows by running the same scan in order. The alternating sum on such a class has magnitude at most one. For every tree edge choose a witnessing overlap of labels, using a fixed rule. The chosen edges lift to a forest on the labels: contracting their initial components gives the trees without parallel edges, so a cycle is impossible. For the whole partition, given the labels, attachments and lifted forest, the blocks are determined by joining attachments and adding the forest edges. The trees on the initial components are determined as well. We can thus bound the total by summing over forests of overlaps on distinct labels, dropping restrictions, with single-label weights
\[
                    w_a=k(a)e^{\zeta\nu_a}3^{|T_a|}.
\]
This covers all attachment choices by the bound on \(d\). All labels still have to touch \(F_X\). By (45), \(M/B\to\infty\), and the anchored label bound, choosing for example \(\zeta=c/4\) gives
\[
            \sup_z \sum_{a:z\in P_a} w_a e^{\zeta\nu_a}
                                  \le e^{-H^{1/5}/2}
\]
for late \(m\). In particular
\[
       \sum_{a':P_{a'}\cap P_a\ne\varnothing}w_{a'}e^{\zeta\nu_{a'}}
            \le |P_a| e^{-H^{1/5}/2}\le \zeta\nu_a ,
\]
since \(|P_a|\le C B^4\nu_a\).

Root each tree at a label, and bound the sums of rooted tree weights with root \(a\) and height at most \(j\) by the iteration
\[
         t_a^{(0)}=w_a,\qquad
         t_a^{(j+1)}=w_a\exp\!\sum_{a':P_{a'}\cap P_a\ne\varnothing}
                                                    t_{a'}^{(j)} .
\]
Indeed ordering distinct child subtrees compensates for the factorial in the exponential series, and allowing extra choices only increases the bound. The preceding inequality gives \(t_a^{(j)}\le w_a e^{\zeta\nu_a}\) by induction. The analogous exponential over root choices bounds the forest sum by \(\exp(\sum_{a:P_a\cap F_X\ne\varnothing}w_a e^{\zeta\nu_a})\le\exp(|F_X|)\). This proves (46). All expansions may first be performed with finitely many available labels, then passed to the limit by this absolute bound and the original absolute inventory estimate of §3.1.

Finally, a nonzero decorated block uses only the original data in its component cells and an \(O(M)\) neighborhood of those cells and of its label supports. For the inventories use the flags of those components. For each \(d(a,R)\) use the local repair and the bounded flag queries. Information about entire other components in \(T_a\) is not needed for the numerical weight once the common marked pattern is fixed. The geometry of a block is connected by its components and its labels: attachments hit the corresponding cells within two sites and the connecting graph uses actual overlaps. For a connected collection of such blocks (joined also when sharing a vertex of \(I\)), there is a network through all of their cell centers and any two specified points of their read neighborhoods of total length at most
\[
                   C(M k_X+B\nu_{\rm tot})                         \tag{47}
\]
when the collection has vertex union \(X\). To see this, join neighboring marked cell centers inside each component and neighboring ball centers inside each label cover. Connect overlapping label covers along a forest of overlaps, at cost \(O(B)\) per connection, paid by \(B\nu_{\rm tot}\). Contract the resulting label components and the marked-cell components to vertices and take a spanning tree of the bipartite incidence graph. Each incidence can be realized by an edge of length \(O(M+B)\) between a ball center and a cell center. To avoid paying \(M\) separately for many labels at one cell, prune every label component of degree one except ones required to reach the two specified points. Then the number of incidence edges needed is \(O(k_X+1)\), since in a bipartite tree the sum of degrees on the label side is the number of edges, and all but at most two remaining label vertices have degree at least two. The two points cost an additional \(O(M+B)\) to reach. This proves (47) without requiring a visit to unused label centers.


### 9.5. Switching the two copies

**PROVED.** For \(U,V\) agreeing on \(D\) and their exchange \(U',V'\) from (42), take as common pattern the union of the marked cells for \(U,V\). We take \(r\) larger than a sufficiently large multiple of \(M\). No cell touches both \(A\) and \(C\), so the union marked pattern is unchanged by exchange and is valid for all four repairs. In the product \(g(U)g(V)\) use two decorated partitions of the same \(I\). Join their blocks if they share a vertex in \(I\), forming connected components of the pair, each with a vertex set \(X\subset I\). Associate to each such component the union of the \(O(M)\) neighborhoods in §9.4 with a fixed sufficient radius, using both colors of labels. It is called crossing if this union meets both endpoint sets of \(A,C\).

Terms with **no crossing** have the same sum for \(g(U)g(V)\) and \(g(U')g(V')\). Indeed exchange the two decorations, including entire partition blocks, in precisely the components whose neighborhoods meet \(A\). On each such component nothing reads \(C\), so its data after exchange are those of the opposite copy. All other components have unchanged data. This includes the inventories, the repaired-field inputs in the Boolean expansion and the overlap coefficients. Each component's geometry is preserved, giving an involution. In particular, hard exclusions between different components must already have been expanded, as in §9.4.

To bound the sum with at least one crossing, use inclusion-exclusion over nonempty sets of crossing components of the pair. A prescribed selection on disjoint vertex sets \(X_1,\ldots,X_j\) leaves two unrestricted sums on the remaining vertices. These are exactly the positive gas values \(Z_U(I\setminus\bigcup X_i)\) and \(Z_V(I\setminus\bigcup X_i)\). Their product divided by \(g(U)g(V)\) is bounded by \(\prod_i e^{b^{O(1)}k_{X_i}}\) by (44). Thus the absolute contribution with at least one crossing, **after summation**, divided by \(g(U)g(V)\), is at most
\[
                       \exp\Big(\sum_{X\ne\varnothing}a_X\Big)-1,   \tag{48}
\]
where we can use
\[
           a_X=\exp(L_m k_X-\zeta n_X),\qquad L_m\le b^{O(1)}.       \tag{49}
\]
Here \(n_X\) is the least total label cover number of a nonzero connected crossing decorated pair on \(X\), or infinity if none. Indeed the selection of a single such pair costs at most (49) by (46) twice, using \(|F_X|\le C M^4 k_X\) in either field and absorbing also the ratio cost in \(L_m\). For a selection of \(j\) unordered components use \(1/j!\) times the bound over ordered lists and drop the disjointness constraint. Absolute convergence from (46) on a finite set of vertices justifies all manipulations. The same estimate applies separately on the exchanged side.

We now show that the sum in (48) is small on a high probability event. Take two fields sampled independently conditional on \(D\) under \(\mu\), with \(D\) itself sampled under its marginal. Each field has marginal law \(\mu\). Assume \(|A|\le |C|\) by interchanging their roles if necessary. Introduce a coarser grid of integer sides in \([W,2W]\), where \(W\) is a sufficiently large fixed power of \(b\) that
\[
               (M+B(1+L_m))/W\to0\quad(m\to\infty).
\]
Increase the power to cover any fixed constant losses. Again the torus sides are large enough. Call a set of these larger cells connected when using vertex-touching adjacency. For a given larger cell there are at most \(C^s\) connected sets of size \(s\) containing it: record a traversal of a spanning tree of length at most \(2s\) in a graph of bounded degree. Each such set contains at most \(C W^4s\) small cell centers, assigning boundary centers by a fixed convention.

Use the event that every connected set of larger cells touching an endpoint of \(A\), of size \(s\ge r/(C_0W)\), contains at most \(s\) marked small cell centers. Here \(C_0\) is a sufficiently large absolute constant. By (43) for the union, the probability of its complement is at most
\[
                     C |A|\exp[-c r/W].                          \tag{50}
\]
In detail, for a fixed set the cost of selecting \(s\) centers is bounded by \(\binom{\lceil C W^4s\rceil}{s}\le(C' W^4)^s\) (use \(s!\ge(s/e)^s\) by integrating \(\log\)). Multiply by the bound in (43) and sum the resulting geometric series with the connected set count and \(O(|A|)\) possible roots. Here \(\log W=O(\log b)=H^{o(1)}\). This event depends on the common pattern and is preserved by the exchange.

On this event take any \(X\) with \(n_X<\infty\), choosing one minimizing geometry. By (47) there is a connected set of larger cells touching \(A\) and \(C\) and containing all the \(k_X\) centers, with size \(s\) satisfying
\[
      r/(C_0 W)\le s\le C_1(1+(M k_X+B n_X)/W).
\]
Indeed walk twice around a spanning network as in (47) and subdivide at lengths \(W\); each piece meets only boundedly many larger cells, and we can include all cells met, including at boundaries. The lower bound follows from diameter. Thus \(k_X\le s\). Taking \(r\ge C_2 W\) with \(C_2\) sufficiently large, the upper bound gives \(n_X\ge c_3 W s/B\), since \(C_1 M/W\) is small. For any specified such connected set there are at most \(2^s\) possible choices of \(X\), since they are determined by subsets of its marked centers. Equations (48)–(49) therefore use a sum bounded by
\[
       \sum_X a_X\le C |A|\sum_{s\ge r/(C_0 W)}
                 (2C)^s e^{(L_m-\zeta c_3 W/B)s}
                         \le C |A|e^{-c r/W}.                      \tag{51}
\]
This bound holds on both sides of the exchange. In particular it avoids paying \(e^{L_m k_I}\) for all the distant components.

Combining the cancellation, (48)–(51), and (42), on the event in (50) we have
\[
 |\rho(U)\rho(V)-\rho(U')\rho(V')|
   \le C_m |A|e^{-c_m r}
           \{\rho(U)\rho(V)+\rho(U')\rho(V')\}.                   \tag{52}
\]
For the gas alone subtract the identical noncrossing sums and bound the two remainders separately by (48). Then use (42) and the triangle inequality. We may suppose the bounds on the right of (42) and (51) are each at most one when estimating exponentials, since otherwise (52) with sufficiently enlarged constants is trivial. The same convention covers small \(r\).

Conditional on \(D\), the density of the two-copy experiment is proportional to \(\rho(U)\rho(V)\) with normalization the squared marginal density of \(D\). The exchange preserves the product Haar reference for the two free sets in each copy and uses exactly the same normalization. On the good event use (52) to bound their TV, integrating also over the law of \(D\). The complement costs at most (50) because it is exchange invariant. Projecting on the first copy gives precisely the two conditional laws in (39), so contraction proves (39).

**PROVED (consequence for the slab problem).** At the fixed observation level we can replace transmission from a slab to its distant exterior by transmission from a thick layer of its boundary. Precisely, let \(A_0,C_0\) be the two observed sets, and let \(B_1\subset A_0,\ B_2\subset C_0\) be their boundary layers consisting of all links at endpoint distance less than \(r\) from the corresponding complement. They are spatially shift invariant as sets. Apply (39) first with \(A=A_0\setminus B_1,\ D=B_1,\ C=A_0^c\), and then with the roles of the slabs exchanged. In TV the joint slab law is within \(C_m(|A_0|+|C_0|)e^{-c_m r}\) of the result of sampling the joint boundary layers and using **separate** one-slab conditionals for the interiors. For the second application one may marginalize away the first interior and then reapply its conditional channel. This follows by the integral formula for conditional TV and the triangle inequality. The channels commute with shifting the corresponding slab by translation invariance. If \(\delta_{\partial,r}\) denotes the TV problem on these layers only, then
\[
             \delta_{\partial,r}\le\delta\le
             \delta_{\partial,r}+C_m P^4 e^{-c_m r}.              \tag{53}
\]
One may take \(r\) to be an arbitrarily small fixed positive fraction of \(P d_m\) in this reduction. It does not make the boundary layers independent.


## 10. A sufficient one-link entropy inequality at the fixed mesh

**PROVED (conditional implication).** The following single input on the **full** level-\(m\) law would give even exponential independence of the slabs, with the same order of limits as in the question. The implication uses the proof of (39), including the estimates on exceptional configurations. It is not an application of finite-range dynamics to an action assumed to have finite range.

**Unproved hypothesis (entropy tensorization).** At some sufficiently late fixed \(m\), for an unbounded list of periods and for all sufficiently large \(N\) at each of them, with one finite \(K_m\),
\[
 \operatorname{Ent}_\mu(f)
       \le K_m\sum_e \mathbb E_\mu
               \operatorname{Ent}_{\mu(\cdot\mid U_{\ne e})}(f),
 \qquad \operatorname{Ent}_\nu(f)=\nu(f\log f)-\nu(f)\log\nu(f)       \tag{54}
\]
for every bounded measurable \(f\ge0\), with \(0\log0=0\). Here \(\mu\) includes all the layers between the two slabs, and the conditional entropy on the right varies just one link. There is no analogous assumption on tilted or pinned measures. The proof below gives a way to use (54) without a uniform worst-boundary estimate for the signed gas, which (39) did not establish.

### 10.1. Bit coordinates and time mixing

**PROVED.** Put \(n_0=Pd_m,\ V=n_0^4\). Write \(SU(2)\) as the unit sphere in \(\mathbb C^2\). The Haar coordinates
\[
              (\sqrt u\,e^{2\pi i v},\sqrt{1-u}\,e^{2\pi i w})
\]
use three independent uniform numbers in \([0,1]\). Indeed surface measure is Haar by quaternion multiplication, and in these coordinates the three tangent vectors are orthogonal with squared lengths \(1/(4u(1-u)),4\pi^2u,4\pi^2(1-u)\), giving constant volume density. The map is Hölder of exponent \(1/2\). Use the first \(L\) binary digits of each number, ignoring null ambiguities, and write \(\pi\) for the marginal law of all those bits under \(\mu\). We take \(L=L_0(m)+V\) with \(L_0(m)\) sufficiently large. Under prior Haar these are independent fair bits. A representative of a bit string uses interval midpoints.

From the last product noise and smoothness of the price, changing a single link by distance \(h\) changes \(\log\rho\) by at most \(C_m h\), uniformly: compare the integrands, then integrate. The density of \(\pi\) relative to fair bits is the cell average of \(\rho\), and its log differs from the log at the representative by at most \(C_m V 2^{-L/2}\). Conversely the law restored from \(\pi\) by independent uniform tails differs from \(\mu\) in TV by at most \(e^{C_m V2^{-L/2}}-1\). Thus these errors are exponentially small in \(V\). A bit of depth \(h\), conditional on all other bits, has probability of one within \(C_m 2^{-h/2}\) of \(1/2\). In fact flip that bit while coupling the remaining tails identically and use the same linkwise log bound.

Let \(P_j\) be expectation conditional on all bits except bit \(j\). Consider the finite-state stationary reversible chain with independent rate-one clocks at bits, resampling the ringing bit from this conditional probability. Its semigroup is denoted \(Q_t\), with generator \(\sum_j(P_j-1)\) and Dirichlet form \(\mathcal E(h,h)=\sum_j\|(1-P_j)h\|_2^2\). We claim (54) implies
\[
                      \operatorname{Ent}_\pi(h^2)
                           \le D_m\mathcal E(h,h)                  \tag{55}
\]
with \(D_m\) independent of \(L,V,N\). For functions of the bits, conditioning on the other links' bits instead of their full values can only increase the mean conditional entropies in (54), by conditional Jensen. Conditional on the other links' bits the law of one link's bits has density between fixed \(a_m,A_m>0\) relative to their product prior by the one-link ratio in §9.1. For the fair product law on those bits, entropy is bounded by the sum of mean conditional bit entropies. To see this, split entropy into the mean entropy in one factor plus the entropy of the mean, and iterate, using convexity of entropy in its argument (the log-sum inequality, or Jensen with weights proportional to the means). On a single fair bit,
\(\operatorname{Ent}(h^2)\le\operatorname{Var}(h^2)/\mathbb E h^2\le4\operatorname{Var}(h)\)
by \(\log x\le x-1\) and the two values of \(h\), with the zero case immediate. Comparing entropy and each mean conditional variance back to the one-link law loses at most \(A_m/a_m\) in this inequality. Indeed entropy is the infimum over constants \(c>0\) of the expectation of the nonnegative \(f\log(f/c)-f+c\), and a mean conditional variance is an infimum of squared errors over functions omitting that bit. This proves (55).

We use two consequences, recording the short proofs:
\[
 \operatorname{Ent}_\pi(Q_t f)\le e^{-4t/D_m}\operatorname{Ent}_\pi(f),
 \qquad \|Q_t h\|_{1+\exp(4t/D_m)}\le\|h\|_2 .                    \tag{56}
\]
For positive \(f\), entropy dissipation is \(\mathcal E(Q_t f,\log Q_t f)\), at least \(4\mathcal E(\sqrt{Q_t f},\sqrt{Q_t f})\) by Cauchy–Schwarz integrating the derivative of the square root between two values. Use (55) and integrate. For the second inequality take \(p=1+\exp(4t/D_m)\), \(u=Q_t h\) for strictly positive \(h\). The derivative of \(\log\|u\|_p\) times \(\pi u^p\) equals
\[
             \frac{p'}{p^2}\operatorname{Ent}_\pi(u^p)
                         -\mathcal E(u,u^{p-1}) .
\]
The second term being subtracted is at least
\(4(p-1)\mathcal E(u^{p/2},u^{p/2})/p^2\), by integrating the derivative of \(x^{p/2}\) and using Cauchy–Schwarz. The two-value inequalities apply termwise since each bit Dirichlet form is half the expected product of differences after a conditional resampling. Equation (55) makes the derivative nonpositive. Approximation and \(|Q_t h|\le Q_t|h|\) complete (56).

For every fixed time increment \(\Delta>0\) this gives a bound for events of **one stationary chain** at multiple times. Put \(p=1+\exp(4\Delta/D_m)>2,\ \theta=1/2-1/p>0\). Then
\[
       \Pr\{\forall k=0,\ldots,s-1:\ X_{k\Delta}\in E_k\}
                            \le \prod_k\pi(E_k)^\theta.             \tag{57}
\]
Indeed propagate backwards with \(g_k=1_{E_k}Q_\Delta g_{k+1}\), starting from \(g_s=1\). Hölder and (56) give \(\|g_k\|_2\le\pi(E_k)^\theta\|g_{k+1}\|_2\). The desired probability is \(\pi(g_0)\).

### 10.2. Spatial propagation of a discrepancy

**PROVED under (54).** Two copies of the chain with stationary marginals, differing initially on at most one link \(e\), admit a coupling with
\[
  \Pr\{\text{some disagreement at endpoint distance }\ge r
                        \text{ from } e\text{ at time }t\}
       \le C_m e^{-c_m r}\quad(0\le t\le \gamma_m r)               \tag{58}
\]
for some fixed \(\gamma_m>0\). We give details because typical locality at a single time, without a spacetime argument, need not justify a propagation estimate.

Use the larger cells of §9.5, called grid cells below, and their vertex-touching graph distance \(d_{\rm gr}\). Assign each link by its base and each small cell by its center to one grid cell, resolving shared boundaries by a fixed convention. For link locations at endpoint distance \(d\), their grid distance is at most \(C(1+d/W)\) and is at least \(d/(C W)-C\), by the side length bounds. Here and in the geometric arguments below the constants in \(C\) can be chosen absolute. Increase the fixed power specifying \(W\) if needed so that \(\lambda_m W\to\infty\) as well.

We first spell out the deterministic input from §9. At a link \(x\) where the two states agree, let \(d\) be the distance to their nearest differing link. If none differs, identical updates suffice. For \(d\ge C_2 W\), and for any fixed large \(q_0>0\) chosen in advance, the conditional probabilities of one for a bit of \(x\) differ by at most
\[
                          A'_m e^{-q_0 d/W}                        \tag{59}
\]
unless there is a connected set of \(s\ge d/(C_0 W)\) grid cells meeting an endpoint of \(x\) and containing more than \(s\) marked small cell centers. Use the union of the two representative fields' marked patterns and include all small cells incident to \(x\). To see this, apply the deterministic good-event proof (42), (48)–(52) with \(A=\{x\}\), \(C\) the differing links and \(D\) the rest. It works with **any** common pattern containing all required marked cells, in particular the indicated one for assigning the bit either value in either replica. The proof of (51) allows any fixed exponential rate in \(d/W\) for sufficiently late \(m\), since \(W/B\) dominates \(1+L_m\) of (49). The same holds in (42). Apply the four-density comparison to the two opposite bit assignments and their exchange. The difference of bit probabilities is the corresponding absolute difference of products divided by the product of the two normalizing sums, which dominates the sum of the two cross products. For actual bit densities the representative error \(O_m(V 2^{-L/2})\) is absorbed in (59) since \(d\le n_0\). No condition on the number of differing links enters this argument.

Couple by the same clocks, with independent uniform marks \(T\) on \([0,1]\) at the rings. Use maximal coupling at a bit, putting the disagreement interval first so that disagreement occurs only if \(T\) is at most the absolute probability difference. This is achieved by using the common portions of the Bernoulli laws on the remaining interval. In particular a possible disagreement ring at depth \(h\) requires \(T\le b_h=\min(1,C_m 2^{-h/2})\), by §10.1 (enlarging the constant). As there are three bits per depth per link, these rings have bounded total rate per link uniformly in \(L\).


Break time into intervals of length \(\Delta\), allowing a shorter last interval. Use these three nonnegative counts in each grid cell \(z\) in one interval:

* \(B_z^1,B_z^2\) count respectively the small cell centers there marked at the **start** of the interval by each representative field, using the lower threshold \(\varepsilon\tau/2\).
* \(B_z^3\) counts rings at links assigned there on the first \(h_0=h_0(m)\) depths, plus for every possible disagreement ring there the weight
\[
                      R(T)=1+\max(0,\log(A'_m/T))/q_0 .
\]
Take \(A'_m\ge1\). A null mark of zero can be ignored. Choose \(h_0\) so large that changing all deeper bits of the four links of a square, with their first \(h_0\) depths unchanged, changes its chord by less than \(\varepsilon\tau/2\), by the Hölder bound. Take \(L_0(m)\ge h_0\). A cell marked at any time with the original threshold is thus either counted initially or has a link with such a first-\(h_0\) ring. One ring can account for only a bounded number of small cells, whose centers are in the same or a bounded number of neighboring grid cells.

Whenever a link newly disagrees, there was a previously disagreeing link such that their grid cells lie in a connected set \(J\) with
\[
                    \sum_{z\in J}(B_z^1+B_z^2+B_z^3)\ge c |J|.    \tag{60}
\]
The constant \(c>0\) can be fixed independently of \(m,q_0\). Choose a nearest previous disagreement just before the ring. If \(d<C_2 W\), use a bounded length path and the possible disagreement ring itself. If (59) applies, a path of length \(O(1+d/W)\) suffices, paid by \(R(T)\) since \(T\le A'_m e^{-q_0 d/W}\). In the exceptional case use the witnessing connected set of size \(s\), its bounded grid neighborhood and a path to the previous disagreement of length \(O(1+d/W)=O(s)\). The \(s\) marks are covered by the stated counts up to a constant factor, since the extra incident cells at \(x\) are bounded in number and the current ring itself is counted. This proves (60). Previously disagreeing links which still disagree require no step. Tracing back from any disagreement at the end to one at the beginning of an interval uses only finitely many rings for the finite system.

We record why a chain of steps as in (60) cannot reuse a single exceptional set to travel arbitrarily far. If the chain connects distinct grid cells \(z,z'\), there is a connected set \(J'\) containing them with
\[
                \sum_{v\in J'}(B_v^1+B_v^2+B_v^3)\ge c' |J'|      \tag{61}
\]
with a fixed \(c'>0\). Enclose each witnessing \(J\) in a graph ball of radius \(|J|\) about its step endpoint. Select disjoint balls greedily in nonincreasing radii. The balls with tripled radii then cover every original ball, with each original ball contained in one such enlarged ball. Since consecutive steps share a vertex, a simple chain of intersecting enlarged balls connects \(z\) to \(z'\). Join their centers in that order by shortest paths, joining also \(z,z'\) to the end centers, and include the corresponding original witnessing sets of the selected balls. This connected union has size at most a constant times the sum of their original radii, since each radius is paid at most twice in the chain of distances. Those witnessing sets are disjoint and each supplies (60), proving (61). This argument does not sum over the whole volume of the enlarged balls.

For a specified starting cell \(z\) and displacement \(u=d_{\rm gr}(z,z')>0\), (61) implies at least one of three events: for \(i=1,2,3\), there is a connected set of size \(s\ge u\) containing \(z\) with
\(\sum_{v\in J'} B_v^i\ge c's/3\).
Each event has probability at most \(C_m e^{-a_m u}\), \(a_m>0\). For the first two this follows as in (50), selecting at least \(\lceil c's/3\rceil\) centers. The marks of a representative with threshold \(\varepsilon\tau/2\) imply marks with threshold \(\varepsilon\tau/4\) under any completion of the bits, by increasing \(L_0(m)\). Thus (43) applies and beats both the \(C^s\) set count and the \(e^{O(s\log W)}\) choices of centers.

For the third event choose a fixed large \(\lambda\) with \(\lambda c'/3>2+\log C\), where \(C^s\) bounds the set count. Choose \(q_0>2\lambda\) above. For any grid cell,
\[
                      \mathbb E e^{\lambda B_z^3}\le e^{C_m\Delta}.
\]
Indeed for each clock the exponential moment is the exponential of elapsed time times the integral of the exponential of its mark weight minus one, by summing the Poisson series. The first \(h_0\) depths are finite in number and all others together have bounded cost per link since
\(\sum_h\int_0^{b_h} e^{\lambda R(t)}\,dt\le C_m\sum_h b_h^{1-\lambda/q_0}<\infty\).
There are only \(O(W^4)\) links per grid cell. Counts from disjoint grid cells are independent. Choose \(\Delta>0\) sufficiently small depending only on \(m\), so \(C_m\Delta\le1\). Exponential Markov and the set count prove the third bound.

Finally let \(s_0=\lceil t/\Delta\rceil\). A disagreement at time \(t\) implies a sequence of cells \(z_0,\ldots,z_{s_0}\), starting at the cell of \(e\), with every nonzero displacement \(u_k=d_{\rm gr}(z_k,z_{k+1})\) witnessed as above. For a fixed sequence and choice of witness type at each step, group the events into the three types. For each of the first two use (57) in the corresponding marginal chain with unrestricted events at all other times. For the third type use independence over intervals. Hölder with three factors bounds the probability of the intersection by the product of the three bounds to the power \(1/3\), with no independence assumption between the two chains or the clocks and states. Summing over the types gives an upper bound
\[
                    C_m^{s_0}\exp[-a'_m\sum_k u_k],\qquad a'_m>0.
\]
If the last link is at distance at least \(r\), then \(\sum u_k\ge r/(C W)-C\). Keep half of the exponential for this inequality and sum the other half over all sequences, using \(\sup_z\sum_{z'}e^{-a'_m d_{\rm gr}(z,z')/2}\le C'_m\) by polynomial ball growth. The resulting bound is \(C_m\exp(C_m s_0-c_m r)\), which proves (58) for a sufficiently small \(\gamma_m>0\), including the trivial \(t=0\) case.

### 10.3. From time mixing to slab TV

**PROVED under (54).** Write \(\pi_t\) for the joint law of the bits in \(A\) at chain time zero and in \(C\) at chain time \(t\), with stationary initial distribution. Here \(A,C\) are the two slabs. The distance of their endpoint sets is \(r\ge 3Pd_m/8-O(1)\). For \(t\le\gamma_m r\),
\[
                d_{\rm TV}(\pi_t,\pi_0)
                    \le C_m t L |A|e^{-c_m r}.                   \tag{62}
\]
For any test \(0\le H\le1\) of the pair, put \(H_a(x)=H(a,x_C)\). Differentiate
\(\sum_a\pi(1_{\{x_A=a\}} Q_t H_a)\) by applying the generator on the left of \(Q_t\). The terms at bits outside \(A\) vanish by self-adjointness of \(P_j\). For each remaining bit the absolute value after summing \(a\) is at most the mean TV at \(C\) after time \(t\) from a stationary starting state and its conditional resampling of that bit. This follows directly by using the original \(a\) in both tests. These starting states have stationary marginals and differ at most at that link, so (58) bounds the mean TV by the disagreement probability. There are \(3L|A|\) bits. Integrating proves (62) **for tests of the whole pair**, without separating them into products.

On the other hand the relative entropy of \(\pi_t\) with respect to the product of its two marginals is at most \(3L|A|(\log 2)e^{-4t/D_m}\). Indeed the conditional initial density given \(x_A=a\) is \(1_{\{x_A=a\}}/\pi(x_A=a)\), and its density evolves by the same \(Q_t\) by reversibility. Use (56), project to \(C\) by conditional Jensen, and average the initial entropies \(-\log\pi(x_A=a)\), whose mean is bounded by the log of the alphabet size. TV is at most the square root of half the relative entropy: project to an event attaining TV, then the binary relative entropy as a function of the first success probability has second derivative \(1/(x(1-x))\ge4\) and vanishes with its derivative at the second probability. Limits cover the endpoints.

Take \(t=\gamma_m r\) and combine these two bounds. Restoring the omitted independent tails is a separate channel on each slab. By §10.1 this gives exponential TV proximity of the continuous joint law to the product of its marginals, since \(L,|A|=O_m(P^4)\) and the reconstruction error is exponentially small in \(V\). This product is invariant under \(S_2\), giving the target by the triangle inequality with a slightly reduced rate. All constants are uniform in \(N\) in the range specified in (54). This proves the conditional implication.

The unresolved point on this route is (54). The one-link conditional lower bound and rare-flag estimate are insufficient in this argument to control the collective entropy of slowly varying functions of many healthy links. In particular the bit construction establishes no unconditional relaxation rate.


## 11. Exact separation across a boundary in the limit of the tower

**PROVED (SU(2), with S, no entropy hypothesis (54)).** There is a limiting version of §9 that does not need an estimate of the entropy relaxation rate. It applies to the random variables of the blocking construction itself. We do not identify its local sigma fields with a Wightman or other reconstructed field algebra.

At fixed \(P\) take any limit of the joint tower of link configurations as \(N\to\infty\), along subsequences if necessary. One can also take a local limit on \(\mathbb R^4\) as \(P\to\infty\) with \(N\to\infty\). For an open set \(O\) in the physical torus or space let \(\mathcal F(O)\) be generated by the links at **all** finite levels \(j\) whose two endpoints with their closed maximum-norm neighborhoods of radius \(R_j\) from §1 are contained in \(O\). We complete sigma fields for the limiting probability. A finite set of such reads has its whole finer input and seed cones in \(O\) with a positive margin. This follows from §1 with the spare mesh step to include link endpoints. In particular this convention avoids treating the noise at a fixed mesh as a point-local continuum observable. For an open domain \(D\) with compact boundary write \(D'=(\overline D)^c\) and let
\[
     \mathcal B=\bigcap_{\epsilon>0}\mathcal F
                 \big(\{x:\operatorname{dist}(x,\partial D)<\epsilon\}\big).
\]
In \(\mathbb R^4\) take \(D\) bounded. Then
\[
               \boxed{\quad\mathcal F(D)\ \perp\!\!\!\perp\
                           \mathcal F(D')\mid\mathcal B.\quad}       \tag{63}
\]
The boundary sigma field uses arbitrarily fine observations. Specifying the values at a few sites on one fixed mesh would be a different conditioning.

**Proof.** First, all finite-link subsequential limits in this assertion can be taken in TV, even for variables at multiple levels. For a fixed level the last noise gives bounded equicontinuous densities on any fixed set of its links, with constants depending on the level and number of links, by the argument of §10.1. This holds for all sufficiently large \(N\). Compactness and identification of the weak limit thus give TV convergence. Take a diagonal subsequence on which the actual parameters at each fixed level converge as well, using the band. From the finest of finitely many fixed levels, use the finite input cones of all the lower observations. At each intervening step tag choices at fixed input do not involve the coupling, and product noise on a fixed finite set varies uniformly continuously in that parameter on its compact band. The kernels on these finite cones converge uniformly in TV. At diverging periods the cones in question have no accidental wrap. Telescoping the kernels gives the claimed convergence for joint laws. This argument also constructs subsequential limits by consistency on the countable sets of reads. It preserves the conditional law of the coarser observations given a finer level on their cones, with the limiting parameters, and independence of disjoint cones given that finer input. These statements can be checked by integrating against any finite set of extra finer-level reads and then by cylinder approximation.

In (39) we may use \(c_j^{-1}\le b_j^{O(1)}\), \(\log(1+C_j)\le b_j^{O(1)}\) at sufficiently late level \(j\). Indeed \(M,L_j,W\) of (43)–(51) are at most fixed powers of \(b_j\), (50) and (51) use rates at least a fixed constant times \(1/W\), and (40), (42) cost at most powers of \(b_j\) with reciprocal rates also at most such powers. The trivial estimates for \(r<C_2 W\) or upper bounds above one obey the stated budget. Here \(L_j\) refers to the cost in (49), not the bit count of §10. At any fixed \(j\) the inequality (39) passes to the limiting law. On a noncompact space one can use a finite interior and separator at level \(j\), first projecting the exterior onto a finite subset. For precision, the operation sending a joint law of \((A,D,C)\) to the law resampling \(A,C\) independently given \(D\) is continuous in TV. Telescope the marginal and the two conditional kernels, using the mean conditional TV bound in the proof of (29). In the infinite exterior only finite exterior tests will be needed.

Take bounded cylinder functions \(F,G\), of magnitude at most one, supported with the above convention inside \(D,D'\) respectively. For any sufficiently small fixed \(a>0\) and large \(j\) take as separator \(D_{j,a}\) all level-\(j\) links whose bases are within \(a\) of the boundary. The remaining two sets have bases on the respective sides, at endpoint separation at least \(a d_j-O(1)\). Their separation follows by following a shortest path between the bases through the boundary. The finer cones of \(F,G\) lie in the respective two sets. Write
\[
      f_{j,a}=\mathbb E[F\mid U_j|_{D_{j,a}}],\qquad
      f_{\mathcal B}=\mathbb E[F\mid\mathcal B].
\]
For \(H\) bounded by one and measurable for \(\mathcal B\), approximate \(H\) in \(L^2\) by bounded cylinder functions with cones inside the \(a/2\)-neighborhood of the boundary. Given the full \(U_j\), the conditional means of the three cylinder functions have disjoint inputs and their product is the conditional mean of the product, by §1. The mean of the approximating function for \(H\) uses only \(D_{j,a}\). Thus (39), applied at level \(j\), gives
\[
               \lim_{j\to\infty}\mathbb E[(F-f_{j,a})G H]=0.       \tag{64}
\]
Indeed for a fixed approximant the error is bounded by twice (39) with a prefactor in cardinality \(O_{D,P}(d_j^4)\) from the bounded side (use \(O_D\) in \(\mathbb R^4\)). This tends to zero since \(b_j=\bar\beta+g_G\log d_j\). Even if there are many exterior reads, project to those needed for \(G\). The approximation costs at most twice the \(L^2\) error. This proves (64), also with \(G=1\).

For large \(j\), \(f_{j,a}\) is measurable in \(\mathcal F(\{\operatorname{dist}(\cdot,\partial D)<2a\})\), denoted \(\mathcal H_{2a}\), by \(R_j\to0\). Its squared norm is at most \(\|\mathbb E[F\mid\mathcal H_{2a}]\|_2^2\) by nested projection. By (64) with \(G=1,\ H=f_{\mathcal B}\), its inner product with \(f_{\mathcal B}\) tends to \(\|f_{\mathcal B}\|_2^2\) (use real functions). Hence
\[
        \lim_{a\downarrow0}\ \limsup_{j\to\infty}
                     \|f_{j,a}-f_{\mathcal B}\|_2=0 .              \tag{65}
\]
Here the projections onto the decreasing fields \(\mathcal H_{2a}\) converge in \(L^2\) to the intersection projection: the squared norm of a difference equals the difference of the squared norms, so their limit is in every subspace and has the required orthogonality. Equations (64)–(65) prove \(\mathbb E[FG\mid\mathcal B]=\mathbb E[F\mid\mathcal B]\mathbb E[G\mid\mathcal B]\). Bounded cylinder approximation gives (63).

**PROVED (application).** In a fixed-\(P\) limit choose disjoint open temporal intervals, times full space, enclosing the two slabs with room for the outgoing links and their \(R_m\)-neighborhoods. Let their two boundary sigma fields be \(\mathcal B_1,\mathcal B_2\), each including both end surfaces. The joint law of the slabs is obtained by separate conditional channels on these two fields. Indeed \(\mathcal B_2\) lies in the exterior algebra of interval one. Apply (63) first there, then on interval two, testing products also against the boundary data. This gives the joint conditional law as the product of the respective one-slab conditionals. The shift of the second field induces the shifted second conditional by invariance. Thus the TV in the cutoff limit is bounded by the TV of the relative shift **on the boundary fields alone**. Formally use the law on the product of the two sigma-field spaces under the diagonal map, compared to the law under the map with the second coordinate shifted. Conditional distributions of the slab variables can be taken as probability kernels since their ranges are compact metric spaces (alternatively use countable generating families modulo null sets). The contraction follows by testing functions bounded between zero and one. No smallness of that boundary TV has been shown. In particular (63) is exact separation upon conditioning, and does not give exponential propagation through the unobserved portion of the torus.


## 12. A coarser separator suffices for the finer field

**PROVED (SU(2), with S).** There is a stronger version of the screening estimate. One can reveal just the next **coarser** link variables throughout a region. The residual fine fluctuations then transmit exponentially little information across the region, on average over the revealed values. We will give the quantitative proof since this is a way of moving an answer at one fixed mesh *back towards the bare Wilson field*. It uses no assumption (32) or (54).

Write \(X=U_j,\ Y=U_{j-1}\), \(j\) sufficiently late, \(N\ge j\), \(d=d_j,\ b=b_j,\ H=H_j,\ \beta=\beta_{N,p,j},\ l=l_{j-1}\). A pin means observing a specified \(Y\)-link. Let \(E\) be any specified set of pins. Write \(T\) for the set of fine sites consisting of the embedded endpoints of all **unpinned** bonds. Use the distance \(d_\infty\) in the fine lattice. Put \(V=(Pd)^4\). There is a deterministic \(D=H^{o(1)}\), allowed to depend on the schedules, such that for sets \(A,C\) of fine links with
\[
  d_\infty(\mathrm{endpoints}(A),T)\ge r,\qquad
  \mathrm{endpoints}(C)\subset\{x:d_\infty(x,T)\le 10D\},
\]
one has, with constants independent of \(P,j,N\) for large \(j\),
\[
 \boxed{\quad
  \mathbb E_{Y_E}\, d_{\rm TV}\big(
        \mathcal L(X_A,X_C\mid Y_E),\
        \mathcal L(X_A\mid Y_E)\otimes\mathcal L(X_C\mid Y_E)\big)
       \ \le\ C_0 V \exp(-r/b^{C_0}).\quad}                        \tag{66}
\]
If no bonds are unpinned, the displayed statement has empty \(C\). The useful case is a pinned region surrounding \(A\) with \(C\) in the unpinned region. Enlargements of \(D\) by fixed factors are immaterial to the construction, provided the margins below are chosen after the finite ranges have been fixed.

**Proof plan.** In a block tree gauge, the identity on internal edges and the observed bonds on crossing edges give a reference configuration. The quadratic form in the fine fluctuations, **including the pin likelihood**, is elliptic with losses at most \(H^{o(1)}\) in good regions. We use an auxiliary Gaussian variable to implement approximate Gaussian whitening by transformations whose forward and inverse maps both have strictly finite range. For two copies given the same pins we can then exchange variables locally. Only small perturbations, rare large fields and the signed gas can prevent such exchanges. The estimates of §9 handle the gas without termwise positivity. Finally a connected path of obstructions has exponentially small probability. The proof will distinguish sites of the fine lattice, small cells of side comparable to \(M\) from §9.3 and larger cells of side comparable to \(W\) from §9.5.

### 12.1. Block tree gauge and the smooth part of the transition

**PROVED.** Partition fine sites into the disjoint centered blocks of side \(l\), using that \(l\) is odd. Use the coordinate-path tree from each block center, now taking the signs of the coordinates of the destination, and set its links to the identity by a gauge transformation equal to one at each center. Keep the tree variables separately. Under product Haar they are independent of the transformed non-tree variables by the change of variables in §3.2. They stay independent Haar under the posterior, by gauge invariance and the center covariance of the transition in §1. The original links are recovered using just the gauge at their endpoints. One can store each relative gauge rotation at its own site, since the triangular change from tree links to site rotations is also a product Haar change. All subsequent action estimates use the tree gauge.

Fill in unpinned \(Y\)'s by identity for the purpose of defining reference links \(V_e^0\). Set \(V_e^0=1\) within a block and \(V_e^0=Y_{(v,\mu)}\) on every positive edge crossing from the block of coarse center \(v\) to the next one in direction \(\mu\). Thus a reference plaquette is identity or a coarse plaquette up to transport, since opposite crossing links coincide unless the plaquette crosses both block boundaries. For each non-tree edge write
\[
                 X_e=\exp(x_e/\sqrt\beta)\,V_e^0 .                 \tag{67}
\]
Here \(X\) in a gauge-fixed formula denotes the transformed field. Use the principal ball for the exponential map of \(SU(2)\) (in quaternions the radius is \(\pi\) before scaling, with the corresponding fixed rescaling for the chosen color norm). Only a null set is lost. Denote the Haar Jacobian in these unscaled exponential coordinates by \(J\). It is positive inside the ball, smooth near zero, with \(J(0)>0\). For inputs outside the principal ball we may still use the **formula** (67) to produce a group field, but the chart density there is zero.

Here are uniform smoothness facts used below. All patch sizes, path lengths in the transition and numbers of sites in one such enlarged patch are \(H^{o(1)}\), by S. On a fine box of any such fixed prescribed size, with plaquette chords at most \(b^{-1/2}H^{O(1)}\), an axial gauge makes all links \(b^{-1/2}H^{O(1)}\) from identity, by commuting the coordinate paths. We work with boxes containing the required patches, which embed for late levels. On them the minimizing frame and best predictor branches apply. In this gauge all derivatives of the maps needed up to order three in link increments have bounds \(H^{o(1)}\) on these neighborhoods. The assertion also holds after undoing the gauge in translated local charts. We detail the reasons.

* In a near-identity gauge, with maximum link chord \(h\), every route product in a frame test is within \(H^{o(1)}h\) of identity, so the strict frame test holds. The value of the score at the identity frame is at most \(H^{o(1)}h^2\). The terms from the center to each point in this nonnegative average then put any minimizing frame within \(H^{o(1)}h\) of identity coordinatewise. The averaging denominators are at most polynomial in the patch size, as the axis orders have fixed cardinality. At identity, on frame variations \(v\) zero at the center, the score Hessian is the mean of \(|v_x-v_y|^2\) over the point pairs (the cost has Hessian the color metric). Its lower bound in Euclidean coordinates is at least the reciprocal square of the number of points by using just pairs with one point at the center.
* Derivatives through order four of the score in these charts have bounds polynomial in the number of points and route lengths. Indeed derivatives of the fixed smooth group coordinates are bounded on the small chart, unvaried group factors are unitary, and the product rule for any fixed number of derivatives gives polynomially many terms, also when converting entry bounds to operator norms. The Hessian remains invertible with inverse norm \(H^{o(1)}\). Differentiate the stationarity equations up to order three, solving at each order by this same inverse. This gives the stated bounds by the implicit function theorem. The branch picks this smooth solution: the minimizer is unique by the hypotheses, continuous by compactness and uniqueness, and lies in the indicated chart.
* The connectors of RG/Block.lean lines 31–40 are now within \(H^{o(1)}h\) of identity. For the best predictor the weights are nonnegative and sum to one. The minimum cost is \(O(H^{o(1)}h^2)\), the minimizer is within \(H^{o(1)}h\) of identity by the triangle inequality and the mean square bound, and the Hessian at the flat data is the identity. The same proof gives the predictor bounds and the strict branch. No inverse of a tiny roll probability occurs.
* Under a gauge change with values \(g_x\), route products transform at their endpoints. The minimizing frame at point \(x\) transforms to \(g_{\rm center}h_x g_x^{-1}\) by its defining score, center constraint and uniqueness. The branch test is unchanged by conjugation of the tested loops. Consequently each connector and the best predictor transform by the two coarse endpoint rotations. This proves the gauge versions of the estimates and gives the straight parallel transport on flat data. The formulas used here are RG/Patch.lean lines 79–116, 123–149, 151–179. The positivity of the fixed two branch thresholds is in that file lines 30–39.

In particular, on a box with maximum chord \(a\le b^{-1/2}H^{O(1)}\) of plaquettes, the prediction on a bond with its patches in that box differs from its straight fine path by at most \(H^{o(1)}a\), by passing to the axial gauge. For the same reason a crossing link in the block tree gauge differs from that straight product by at most \(H^{o(1)}a\). Indeed it is the open path consisting of two tree segments and the crossing edge, with the same coarse endpoints. Internal links differ from identity by that bound.

### 12.2. The local positive quadratic form

**PROVED.** We use the following scales of truncation. The explicit \(F\) of (40) can be split into terms of range \(D_0=H^{o(1)}\) and a tail, with
\[
       \sup_v\sum_{\text{tail anchored at }v}
                   \|\Phi_a\|_\infty e^{\lambda\operatorname{diam}D_a}
                         \le b^{-20},\qquad \lambda^{-1}=H^{o(1)}. \tag{67a}
\]
Take half a sufficiently small exponent from the proof of (40), whose reciprocal by that proof is \(H^{o(1)}\), and take a cutoff at a sufficiently large multiple of its reciprocal times \(\log b\). For rows truncate each slot sum before squaring, including the selector in the retained range. The terms with at least one long slot obey the same tail estimate by the product of the two weighted sums. One may use a still smaller exponent and the sum of the slot lengths to set the cutoff. For the other atoms and regular terms retain those of bounded total length and cover radius respectively. Enlarge \(D_0\) for all transition patches. In the bare case \(N=j\) use the Wilson quadratic cost on all faces and no rows, other atoms, regular terms, or gas. All arguments below include this case.

For a reference origin call the needed patch regular for the following construction if within a large fixed multiple of \(D_0+l\) in the fine lattice all coarse bonds needed there are pinned and all contained coarse plaquettes have chord at most \(H^{1/4}/\sqrt b\). Include a margin of a few blocks, testing all coarse bonds and plaquettes incident to the box as well. The fixed multiple is chosen large enough that all terms at that origin and the boxes of §12.1 fit. On such origins define a positive quadratic form on the array \(x\) by adding the following squares, with differentials taken at \(V^0\) in **unscaled** left-link increments, zero on block trees.

* For the direct term take \(c_d\) times the squared norm of the differential of the plaquette, translated to the identity. Use coefficient one in the bare case. For the rows take the squared norm of the differential of each truncated row before masking. Use the signed channel average, with origins in physical coordinates. A signed face may be rebased by a lattice unit.
* For pinned bonds with regular patch add \(c_p\) times the squared norm of the differential of the smooth prediction, translated to the identity. This is the coefficient because the step uses the same actual \(\beta\) as (67).
* For each non-tree link lacking a fully regular neighborhood for the following reconstruction, add \(|x_e|^2\). In detail require regularity of all origins within a further sufficiently large fixed multiple of \(D_0+l\) of that link to omit this last square. This ensures the presence of all the nearby direct squares and any required prediction square.

Write the form as \(x^*Kx\). Its entries depend only on the pins, with finite range \(H^{o(1)}\) for the matrix and its reads. There are numbers \(a_0,A_0>0\), \(a_0^{-1},A_0=H^{o(1)}\), such that
\[
                       a_0 I\le K\le A_0 I .                      \tag{68}
\]
The upper bound follows from bounded local multiplicities, §12.1 and the row bounds, with at worst polynomial losses in the above ranges. For the lower bound consider a link for which no identity square was added. On a flat neighborhood in a gauge making its links identity, a variation \(v\) is controlled as follows. Each internal link variation is a sum of linearized plaquettes \(dv\) along a loop closed by tree edges where the variations vanish. For a crossing link the same argument subtracts the variation of the straight center-to-center path. The straight-path and predicted variations differ by at most \(H^{o(1)}\|dv\|_{2,\rm loc}\). Indeed their difference is zero on gradients by gauge covariance. Subtract a gradient obtained by coordinate path sums in a box around the patches. The remaining edge values are bounded by \(H^{o(1)}\|dv\|_{2,\rm loc}\) by commuting those paths, and the two differentials have norm \(H^{o(1)}\). Thus each link is controlled by the local direct differentials and the corresponding prediction differential if needed. All boxes and sums used here are within the regularity margins.

For the actual regular reference, go to an axial gauge on that same box. Its links are within \(b^{-1/2}H^{O(1)}\) of identity by the reference plaquette observation and §12.1. Variations are rotated isometrically and tree zeros are retained. Replacing the identity differentials by these actual differentials costs an additional \(b^{-1/2}H^{O(1)}\|v\|_{2,\rm loc}\) for each link, by smoothness. Squaring, summing and using bounded local multiplicities of order \(H^{o(1)}\), this error can be absorbed in the left side for late levels. The direct coefficient reciprocal is \(H^{o(1)}\) and \(c_p>0\) is fixed. Together with the added identity squares this proves (68).


There is a useful local Taylor statement. At regular origins with all the needed \(x\)'s of norm at most \(H^{1/4+o(1)}\), all plaquettes and slot reads in the retained ranges have chord \(\le b^{-1/2}H^{1/4+o(1)}<\tau\), including the sites queried by the selector. The row is kept and the direct clip is quadratic. Also the smooth branches apply to the relevant pinned bonds. In these conditions the corresponding explicit short-range costs of \(F\), the negative log pin likelihood where the prediction is deterministic, and the negative log chart Jacobians equal constants plus linear terms in \(x\) plus the indicated contributions to \(\tfrac12 x^*Kx\), with residual terms bounded in total absolute value per origin by
\[
                             b^{-1/2}H^{O(1)}.                    \tag{69}
\]
For the artificial identity squares the assertion is used only where they are absent. For clarity, in a direct or pin cost the group element being priced at \(V^0\) differs from identity by \(b^{-1/2}H^{O(1)}\), by §12.1 and the exact straight transport of the reference along that bond. The Hessian of the cost therefore differs from the indicated differential square by that order, by the chain rule. The same statement for a truncated squared row follows since the row itself is small there, and its differentiated terms have \(H^{o(1)}\) bounds. Third derivatives of the unscaled smooth costs are bounded by \(H^{o(1)}\). Taylor with the scaling \(1/\sqrt\beta\) and prefactor \(\beta\) gives (69). Jacobian variations cost \(O(b^{-1/2}H^{O(1)})\) directly. Remaining short masked atoms and regular terms have the absolute bound per anchor from (5); no Taylor expansion of a mask through a discontinuity is used. The count of frame or predictor choices is not a factor in (69): in the smooth region their respective outputs are independent of the choices.

### 12.3. A strictly local change of Gaussian variables

**PROVED.** Introduce an independent auxiliary vector \(y\) given the pins, of the same dimension as \(x\), with centered Gaussian precision \(K'\) to be chosen. There is an invertible linear map
\[
                   (x,y)=L z,\qquad
     L^*\begin{pmatrix}K&0\\0&K'\end{pmatrix}L=I+R,\qquad
                             \|R\|\le b^{-20},                    \tag{70}
\]
where \(K',L,L^{-1},R\) have finite range \(H^{o(1)}\), their norms and the inverse norms of \(K',L\) are \(H^{o(1)}\), and \(L\) has determinant one. The construction does not require any spatial decay estimate on a determinant of a pinned theory. We are using the same pin values in both copies.

For a proof, the desired exact map for \(K'=K^{-1}\) is diagonal with entries \(P=K^{-1/2},P^{-1}\). Polynomial approximations to \(K^{-1},P,P^{-1}\) of operator error \(b^{-40}\) are available with degree \(H^{o(1)}\). Indeed use the geometric and binomial series in \(I-K/A_0\), with coefficients of \((1-z)^{-1/2}\) at most one (by their successive ratios), and multiply by \(K\) for \(K^{1/2}\). The tail is bounded by \(H^{o(1)}(1-a_0/A_0)^k\) after degree \(k\), so a sufficiently large multiple of \((A_0/a_0)\log b\) suffices by (68), enlarging \(A_0\) if needed. Take \(K'\) to be that positive approximation to \(K^{-1}\). Use the identity
\[
 \begin{pmatrix}P&0\\0&P^{-1}\end{pmatrix}
   =\begin{pmatrix}I&P\\0&I\end{pmatrix}
    \begin{pmatrix}I&0\\-P^{-1}&I\end{pmatrix}
    \begin{pmatrix}I&P\\0&I\end{pmatrix}
    \begin{pmatrix}0&-I\\ I&0\end{pmatrix}.
\]
Replace the two distinct off-diagonal entries by their polynomial approximations. The three shears are exactly invertible by negating the off-diagonal entries, so both directions have finite range of order at most degree times the original range times a constant. The determinants are one. The errors in the quadratic identity are at most \(b^{-40}H^{o(1)}\), proving (70). In particular row sums in absolute value of the matrices of bounded norm used here are \(H^{o(1)}\) by the range and fixed dimensions per site. The auxiliary Gaussian has covariance bounded by \(H^{o(1)}I\).

Store \(z\) by fine site using the bases of the non-tree edges for both halves of its coordinates. Choose the integer \(D=H^{o(1)}\) large enough to exceed by a fixed large factor all the short ranges used so far, including their sums under (67) and (70), tree blocks, pin patches and regularity tests. Finite-range terms will be anchored at fine sites, using the embedded center for a coarse pin. We can take every such term to read within \(D\) of its anchor after the change of variables. A long term of (67a) needs only its original read set enlarged by \(D\). The hard domain for the chart of \(x_e\) after the change uses just its \(D\)-neighborhood. No bounded-support restriction is needed on the auxiliary Gaussian.

### 12.4. Bad regions for a pair with common pins

**PROVED.** Sample \(Y_E\) with its actual marginal, and independently conditional on these pins sample two copies of \(X\) with their site gauges and the auxiliaries just defined. Label the copies 1 and 2. For a site store the transformed \(z\)'s and the relative gauge variable there. An exchange at a site interchanges all these data between the copies. Use one common sign, called the terminal sign, for the set
\[
                         T_*=\{x:d_\infty(x,T)\le 100D\}.
\]
Thus all sites of \(T_*\) are exchanged together or left alone. The other sites can initially be assigned signs separately. For any assignment use (70) and the group map (67) to define the two group fields, including when a chart restriction would fail.

Use the small cells of §9.3, with \(M\asymp\tau^{-1/2}\gg D\). Make the following common marked pattern. All tests in its definition are unchanged by the site exchanges with one terminal sign.

1. Monitor sites at distance \(>20D\) from \(T\). Mark a defect there if a coordinate block of either \(z\) at that site has norm \(>H^{1/4}\), or a coarse plaquette based there has chord \(>H^{1/4}/\sqrt b\). Use embedded coarse sites for the second test. Include as marked every small cell within \(10D\) of a defect. Norms may use the whole vector at a site, with uniformly bounded dimension.
2. For fine plaquettes based within \(50D\) of \(T\), mark all their containing cells if either copy's original chord exceeds \(\varepsilon\tau\) of §9.3. The data for such a plaquette are wholly within \(T_*\), hence its two values are only permuted.

Every exceptional cell of either group field for **any assignment** is marked. For a plaquette not covered by the second test, if no defect lies within \(10D\), (70) gives \(|x_e|\le H^{1/4+o(1)}\) on its edges, the local reference is regular, and the plaquette has chord \(<\varepsilon\tau\) by (67). A defect close enough to invalidate this bound includes the cell in the first test. In choosing \(D\) take all the read ranges in this assertion strictly inside the indicated margins. Each marked cell may thus be used in the repair lemma for any of the group fields. In particular, a chart indicator lost under an arbitrary exchange does not enter comparisons of the gas **as a function on group fields**.

There is a fixed \(\eta>0\) such that, for any \(s\) specified distinct small cells, this common pattern satisfies
\[
              \Pr\{\text{all }s\text{ marked}\}
                                \le \exp(-H^\eta s).               \tag{71}
\]
We prove this for the original experiment, before exchanges. Put \(h=H^{1/16}\). The following events in a neighborhood of radius \(O(D)\) suffice as witnesses to a mark, using one of the two copies:

* an original fine plaquette of chord \(>h/\sqrt b\);
* a group noise of a pinned bond of chord \(>h/\sqrt b\);
* an auxiliary coordinate in \(y\) of absolute value \(>h\).

Indeed, for each copy the joint law with \(Y_E\) is obtained by the ordinary forward experiment, with extra tags and noises if needed. In the absence of the first two kinds of witnesses on the required patch, the prediction, the straight transport, the crossing link in tree gauge and the corresponding pin all agree within \(H^{o(1)}h/\sqrt b\) by §12.1. Internal links are as close to identity. The coarse plaquettes on the patch have chord at most \(H^{o(1)}h/\sqrt b\), by comparing straight loops with products of the fine plaquettes. All required bonds in this argument for monitored sites are pinned. The coordinates \(x\) used by the inverse in (70) are then of size \(H^{o(1)}h\). In the absence also of the third witness, (70) gives the same order for \(z\), well below \(H^{1/4}\). The second marking rule is covered already by the first kind of witness.

For separated specified fine plaquettes, the proof of (43) with the smaller threshold \(h/\sqrt b\) gives a cost \(\exp(-H^{1/8-o(1)})\) per plaquette in the exponentiated product bound. Indeed below the clip the cost in \(W\) is at least \(c_d h^2/4\), above it at least \(H^{2-o(1)}\), and the same chessboard proof applies. At \(N=j\) use the bare cost instead, with the same conclusion. The independent group noises satisfy this bound as well by integrating their density: the normalizing integral is bounded below by \(b^{-O(1)}\) on a ball of radius \(b^{-1/2}\). For \(s'\) specified distinct auxiliary coordinates, the sum of their squared values is stochastically bounded by \(H^{o(1)}\) times a sum of \(s'\) independent standard normal squares, by diagonalizing the marginal covariance conditional on the pins. Exponential Markov using the scalar Gaussian integral at coefficient \(1/4\) gives the same type of bound for simultaneous exceedances. Now select a fixed fraction of the \(s\) cells with disjoint well-separated neighborhoods, and choose a witness per cell. The fine sites from different ones are separated by \(\gg\ell\) of §9.2. Some one witness type and copy account for at least a fixed fraction. The number of choices per cell is at most a power of \(b\), which is absorbed on the log scale. This proves (71) with any sufficiently small \(\eta>0\). It does not assume independence of pins in their marginal law.


### 12.5. The conditional law of exchange signs

**PROVED.** Use the finite group of all exchanges at the indicated sites with a single terminal sign. At fixed pins the reference measure on the pairs of site data is invariant under this group: it is Lebesgue measure on the two \(z\)'s and product Haar on the site gauges. The posterior densities include the chart indicators, Jacobians, the gas, the explicit action, the pin likelihood and the auxiliary Gaussian. Jacobian constants of the scaling and the Gaussian normalizers are independent of the exchange. We can thus work on an orbit with weights given by these densities. More explicitly, for any integrable test, replace it at a pair by its average over this finite group weighted by the pair density at the transformed pairs and divided by the sum of those densities. Its integral under the original law is unchanged, by invariance of the reference and of the denominator, summing over transformations. This works also for a subgroup depending on the common invariant marked data. No freeness of the group action is required.

First restrict exchanges by requiring equality of signs throughout each ball of radius \(5D\) around a monitored defect (including the terminal sign for any sites of \(T_*\) inside). We will impose further equalities depending only on the marked pattern. The corresponding orbit average leaves the law unchanged by the preceding argument. These constraints make the chart restrictions harmless. Indeed any inverse read wholly in \(T_*\) or with a defect close enough, within \(2D\) of its anchor, is swapped as a whole. Else, outside the inner \(50D\) region, its \(x\) stays small in the principal ball. Near a monitored defect, every term whose analysis below would need the defect-free test within \(2D\) has all its reads inside the associated \(5D\) ball. Those based within \(50D\) of \(T\) have all short reads in \(T_*\). We classify these anchors as exceptional. All other anchors are regular for (69) on every sign choice, including the larger regularity checks used for (68), by our choice of \(D\).

For clarity, the pin likelihood for partially observed bonds is obtained by integrating all other group noises and summing unused predictor tags; these factors are one by §1. At nonexceptional pin anchors the frame and predictor are in the smooth branches for every sign assignment. Their noise factors do not involve any tags, and may be pulled out of the tag sum. For the exceptional pins, group the remaining pins by incidence at coarse sites (shared frame tags). Distinct groups factor because frame draws are independent given the field and predictor draws are conditionally independent. The supports for two members sharing a frame are in intersecting locked balls or in the terminal set with the same sign, since each lock contains the read neighborhoods including the shared center. Thus the entire data read by each such group are exchanged with a single sign, so its product of likelihoods in the two copies is unchanged. This step does not differentiate a branch condition.

It follows that, on the restricted exchanges, the log of the pair weight, up to constants, is the sum of the following functions of the signs.

1. Local terms of range at most \(D\) and total sup norm per anchor at most \(b^{-1/3}\), for sufficiently late \(j\).
2. Tails from (67a) with support enlarged by \(D\), controlled by twice its bound.
3. The function
\[
           G(\sigma)=\log g(X^1(\sigma))+\log g(X^2(\sigma)).
\]
It is defined on all signs with one terminal sign, whether or not the further equalities hold.

To verify item 1, subtract all the individual quadratic terms in (68) from the corresponding short costs, or from zero for the artificial terms, putting their sum back via (70). The resulting \(\|z\|^2/2\) in each copy has constant two-copy sum. The quadratic error \(R\) is finite range, and its row sums in absolute value are \(b^{-20}H^{o(1)}\). On the regular anchors (69) applies and this error is negligible. Constant and linear terms contribute a constant pair sum because \(x^1+x^2\) is fixed under every exchange. At exceptional anchors the full local residual, including any artificial square, chart factor or local quadratic error there, has constant pair sum by the locks. The same reasoning applies to arbitrary remaining masks. Thus the surviving regular terms have the asserted bound by (69), with at most \(H^{o(1)}\) multiplicity. Use the real \(\log g\) for item 3 by pointwise positivity from §1. At the bare level this whole item is zero. Each pair function can be taken even under simultaneously reversing **all** signs, since this just exchanges the two copies.

### 12.6. Turning the gas into sign interactions

**PROVED.** We give details of a deterministic consequence of the expansion in §9 needed here. It allows the arbitrary changes in (67) at a locked region while retaining short effective interactions away from a sparse set. Use the common marked pattern from §12.4. A change of the sign at an ordinary site \(i\) affects the group fields only within \(D\) of it, and a change at the terminal affects them only within \(D\) of \(T_*\). In this subsection \(i\) is always an ordinary site. Distances to the terminal mean distance to the set \(T_*\).

Use the larger grid of side in \([W,2W]\) with \(W\) a sufficiently large power of \(b\) as in §9.5. At \(i\) let \(s_i\) be the largest size \(s\) of a connected grid set containing the cell of \(i\) and containing at least \(\delta_0 s\) marked small cell centers, or zero if there is none. Choose a sufficiently small fixed \(\delta_0>0\). The grid convention can include all cells touching \(i\) with only a bounded change in counts. Write \(\Delta_i\) for the difference upon reversing a sign, holding all others fixed. There are fixed \(C,c>0\) such that
\[
 \begin{array}{ll}
 \|\Delta_i G\|_\infty\le e^{-cW/B} &\text{if }s_i=0,\\[2mm]
 \|\Delta_i\Delta_k G\|_\infty\le e^{-c\,d_\infty(i,k)/B}
        &\text{if }d_\infty(i,k)>C W(1+s_i).
 \end{array}                                                       \tag{72}
\]
These bounds on functions on the sign cube do not impose the defect locks. We give the argument for both.

For the first inequality compare two gas values for fields differing only in the \(D\)-neighborhood of \(i\). In the single decorated partition of §9.4 the terms with no block whose read neighborhood reaches this changed set have identical sums, by the common pattern and local repair. Bound the terms with one or more such blocks by inclusion-exclusion exactly as for (48). On deleting a selection of such blocks the remaining sum is \(Z_U\) on the complement, divided only by the original full \(g(U)\) when using (44). Thus one uses the same (49), now with \(n_X\) the least label cover number of a decorated block on \(X\) reaching the changed set. Every such block includes at least one marked cell. Its cells and the point near \(i\) are connected by (47). For the second inequality the two changes have disjoint input neighborhoods, so the four configurations are exactly an exchange in these neighborhoods. Apply (48) to each copy's gas. Each crossing has a network reaching the \(D\)-neighborhood of \(i\) and that of \(k\), including the case that the latter is the thickened terminal. There is no factor for its size. It suffices to count networks from \(i\).

In either case there is a connected larger-grid set containing the cell of \(i\) and all \(k_X\) centers with
\[
         1\le s\le C_1(1+(M k_X+B n_X)/W),
\]
and in the second case \(s\ge d_\infty(i,k)/(C_2 W)\), by the proof following (50), enlarging constants for the \(D\)-neighborhoods. For the first case \(s_i=0\) forces \(k_X<\delta_0 s\) and \(s>1/\delta_0\). In the second case choose \(C\) in (72) sufficiently large that \(s>s_i\) and \(s>2C_1\), again giving \(k_X<\delta_0 s\). Take \(1/\delta_0>2C_1\). The same calculation as (51) now gives \(n_X\ge c_1 Ws/B\) and a sum at most
\(\sum_s C_3^s \exp(-c_2 Ws/B)\)
over the indicated sizes, after absorbing \(L_j k_X\) of (49). Count the choices of \(X\) by \(2^s\) as before. For the single-copy comparison this bounds the relative errors on the two sides of the common sum. For the two-copy comparison it bounds the relative errors for the two products. If \(|p-q|\le\epsilon(p+q)\) for positive \(p,q,\ \epsilon\le1/2\), then \(|\log(p/q)|\le4\epsilon\) by integrating \(1/x\) or bounding the ratio by \((1+\epsilon)/(1-\epsilon)\). This proves (72), absorbing constants in its exponents. No Gaussian approximation of a gas value was made.

We now decompose \(G\) itself. Put the terminal first in any ordering of the sign variables, and telescope changes from the all-plus assignment one variable at a time in this order. For each ordinary \(i\) its contribution is the change as its sign is set to the assigned value, with earlier signs set and all later signs plus. Telescope that contribution in the earlier signs, introducing them by increasing integer distance from \(i\). The term obtained at radius \(k\ge1\) depends only on signs of distance \(\le k\) from \(i\), including the terminal if reached. Its sup norm is bounded by the sum of the relevant mixed differences in that shell: change the new signs one by one in the first difference. It is also bounded by \(2\|\Delta_i G\|_\infty\). Replace each term by its average under global reversal, preserving their sum since \(G\) is even. One-variable terms, including that for the first variable, become constants.

When \(s_i>0\), impose equality of all signs in the ball of radius \(\lceil C W(1+s_i)\rceil\) about \(i\), identifying with the terminal sign if the ball meets \(T_*\). This is an additional lock determined by the same exchange-invariant marked pattern, so §12.5 still applies. All the corresponding even terms within that radius are constant. By (72) the remaining terms \(G_{ik}\), including those for \(s_i=0\), satisfy
\[
              \|G_{ik}\|_\infty
                    \le C'(1+k)^4 \exp[-c'\max(W,k)/B].           \tag{73}
\]
Indeed for \(s_i=0,\ k\le C W\) use the first difference bound and decrease the exponent constant. For longer distances use the second bound and the number of possible earlier sites in the shell, counting the terminal at most once. This proves the decomposition for the signed gas.


### 12.7. A path of obstructions and completion of the proof of (66)

**PROVED.** On each restricted orbit, the signs have weights proportional to a product of exponentials of even terms \(\psi\), by §§12.5–12.6. Include their signs in \(\psi\) so these are log weights. Conditional on a sign assignment, mark such a term occupied with probability
\[
                  1-\exp(\inf\psi-\psi(\sigma))
                              \le \min(1,2\|\psi\|_\infty)
\]
independently, using one independent uniform number per term. The infimum may be over all signs satisfying the locks. Given the occupations, the sign law is invariant under reversing all signs of any connected component formed by the locks and the occupied supports. Indeed a vacant factor becomes the constant \(e^{\inf\psi}\), while an occupied one becomes \(e^{\psi(\sigma)}-e^{\inf\psi}\). These are unchanged under a common reversal on their support. One can group countably many tail terms at each anchor by integer bounding radius, using (67a) for absolute convergence, so on a finite torus a finite family suffices. For example truncate the radii at the torus diameter, grouping all larger radii there. Use the same convention for (73).

For use in bounding the components, each random occupied support is enclosed in a ball centered at its anchor, with radius at least \(L_*=\lceil H\rceil\) and otherwise the necessary read radius. A terminal variable in the support counts as reaching the set \(T_*\), so the ball need only touch that set. The radii can be bounded by those in §12.5 (range \(D\) or original tail diameter plus \(O(D)\)) and §12.6 (radius \(k\)), increased to \(L_*\) when smaller. Take \(D\ll L_*\ll M\ll W\). The occupations are dominated by independent Bernoulli variables using the stated deterministic norm bounds. In particular on a grid of cells of sides in \([L_*,2L_*]\), writing \(R_v\) for the sum of radii in units \(L_*\) of the dominating occupied balls with centers in cell \(v\), we have for **each fixed** \(\lambda>0\)
\[
                   \sup_v \log\mathbb E e^{\lambda R_v}=o(1)       \tag{74}
\]
as \(j\to\infty\), uniformly over the marked pattern and orbit data. To check this use
\(\log\mathbb E e^{\lambda R_v}\le\sum p_a(e^{\lambda r_a/L_*}-1)\)
for the independent majorants of radii \(r_a\) and probabilities \(p_a\). Short terms cost \(O_\lambda(L_*^4 b^{-1/3})\). The tail terms cost \(O_\lambda(L_*^4 b^{-20})\) by (67a), since its inverse width is \(H^{o(1)}\) and \(D/L_*\to0\). The gas terms use (73), giving \(O_\lambda(L_*^4\,\mathrm{poly}(W,B)e^{-c''W/B})\) by summing the geometric tail with its polynomial weight. Each tends to zero. Independence in this bound can be used conditionally on the orbit data: the true occupied family is a subset of the independent upper one using the same uniforms. The latter uses no value of the sampled signs.

There are also deterministic balls from the locks, other than \(T_*\) itself. Enlarge these balls if necessary as follows. Each has a radius \(R\ge W\) and contains centers of at least \(c R/W\) **distinct marked small cells**, with \(c>0\) fixed. Indeed a \(5D\) defect ball can be enlarged to \(O(W)\) to reach a mark. For the lock from \(s_i>0\), a witnessing connected set on the \(W\)-grid is within distance \(O(Ws_i)\), with at least \(\delta_0 s_i\) marks. Use an enlarged radius of that order. A ball enlarged for this upper bound does not impose new conditions on the spin law.

Suppose a connected component reaches from the \(D\)-neighborhood of an endpoint of \(A\) to the terminal. Stop at its first contact with \(T_*\), representing it by a chain of intersecting deterministic or occupied balls, without using the terminal itself to go from one part of space to another. The first and last balls can touch the indicated neighborhoods. For \(r\) larger than a fixed large multiple of \(W\), the required displacement is at least \(r/2\). Choose disjoint balls greedily in nonincreasing radii and a simple connecting subchain of their tripled enlargements, exactly as in (61). Let \(R_{\rm sum}\) be the sum of the original radii in this subchain. Then \(R_{\rm sum}\ge c r\). There is a walk through the subchain centers of length \(O(R_{\rm sum})\) beginning at an endpoint of \(A\) and ending in \(T_*\), since consecutive center distances are bounded by the sums of the enlarged radii. Here use shortest lattice paths, with a fixed dimension factor between maximum and path distances.

There are two possibilities.

* If at least half of \(R_{\rm sum}\) is from deterministic balls, there is a connected \(W\)-grid set rooted near \(A\) of size \(s\ge c r/W\) containing at least \(c' s\) marked small cell centers. Follow the walk using \(O(1+R_{\rm sum}/W)\) grid cells by subdivision as in §9.5. For each deterministic center in the subchain include its connected witnessing set and a connecting path if necessary, at cost \(O(R/W)\) cells. The marked centers counted this way can be taken distinct by the disjointness of the original balls. The total size is \(O(R_{\rm sum}/W)\) and the diameter requirement gives the lower bound on \(s\). As in (50), (71) and the connected set count bound this probability by \(C V e^{-c r/W}\). In this count \(H^\eta\) dominates \(\log W=O(\log b)\).
* If the remaining random balls account for at least half, the walk instead gives a connected set of \(s\ge c r/L_*\) cells of side comparable to \(L_*\), with \(\sum R_v\ge c' s\). Indeed the walk visits the indicated centers, and its recording on that grid needs \(O(1+R_{\rm sum}/L_*)\) cells. Use (74) with a fixed sufficiently large \(\lambda\) to beat the \(C^s\) connected set count by exponential Markov, using independent majorants in disjoint cells. The probability is at most \(C V e^{-c r/L_*}\).

The constants in these path estimates are fixed as \(j\) increases. Both estimates allow all possible starting sites and require no assumption on the shape of \(T\). This proves the requisite exponential bound on a connection probability.

Finally, compare the pairs \((X_A^1,X_C^1)\) and \((X_A^1,X_C^2)\) conditional on \(Y_E\). They have the two laws in (66). For a test of values between zero and one, apply the restricted orbit averaging and the occupation representation above. In the absence of a connection, reverse the entire component of the terminal sign. This leaves the reads of \(X_A^1\) alone and exchanges all reads for \(X_C\), by the finite inverse range and the inclusion of the individual gauge variables. Thus the two test integrals agree on that event. Their difference costs at most the connection probability. These arguments work conditional on the pins, before averaging the bounds for marked cells. Equivalently one can use tests depending also on the common pins and take the TV of the joint measures including the pins, which equals the mean conditional TV. This proves (66), enlarging \(C_0\) for \(r=O(W)\) and the trivial small-distance bound. The proof has used the actual pointwise law, including its branch changes, hard chart restrictions and signed gas.


## 13. Moving from observations back to the bare Wilson field

**PROVED (SU(2), with S).** For \(0<a<1/4\) write \(\delta_j(a)\) for the relative half-shift TV at level \(j\) with slab half-width \(aP\), on one fixed \((P,N)\) system. Thus \(\delta_N(a)\) uses the actual Wilson field. For every sufficiently late fixed \(m\) and any \(0<a<a'<1/4\),
\[
 \boxed{\quad
   \delta_N(a)\le\delta_m(a')+C e^{-cP},\qquad
   \delta_m(a)\le\delta_N(a') .\quad}                              \tag{75}
\]
The constants can depend on \(m,a,a'\), with \(c>0\), for all sufficiently large \(P\) uniformly in \(N\ge m\). The second inequality follows from §1. The **first** is a reverse comparison and needs §12. In particular exponential forgetting at a fixed sufficiently late mesh entails exponential forgetting for the bare field with any fixed slightly smaller relative width. This does not use a postulated identification of continuum observables.

To prove the first inequality, put \(a_m=a'\) and \(a_{j-1}-a_j=(a'-a)2^{-(j-m)}\) for \(j>m\). At one step use (66) with \(A\) the first level-\(j\) slab of half-width \(a_j P\), \(E\) the first level-\((j-1)\) slab of half-width \(a_{j-1}P\). The distance to the unpinned endpoints is at least
\[
          r_j=(a'-a)2^{-(j-m)}Pd_j-O(l_{j-1}+1).
\]
For \(C\) use the second fine slab together with the fine reads of the second coarser slab. They lie deep in the unpinned region of the first slab, so comply with (66). Conditional on \(X\) the second coarse slab is obtained by a channel using that part of \(X\) and seeds independent of those for the first, by the fixed step range. Apply the channel to (66). We can therefore resample the first fine slab from its own conditional given its coarse slab, leaving the two coarse slabs and the second fine slab, at the TV cost in (66). By the same argument for the other side, marginalizing the original first fine slab and reapplying its conditional, the two separate resamplings cost at most twice that bound. The resampling laws commute with the simultaneous shift of their own input and output by translation invariance. Project to the fine slabs and use the triangle inequality with the translated comparison. This gives
\[
          \delta_j(a_j)\le\delta_{j-1}(a_{j-1})
                    +4 C_0(Pd_j)^4\exp(-r_j/b_j^{C_0}).
\]
Integer rounding in the slabs and the outgoing links are included in the \(O(l_{j-1}+1)\) margin.

The errors sum to at most \(C e^{-cP}\). Indeed \(2^{j-m}\le d_j^{\log 2/\log 3}\), and \(l_{j-1}\) and any fixed power of \(b_j\) grow more slowly than every positive power of \(d_j\). For some \(v>0\), \(r_j/b_j^{C_0}\ge c'P d_j^v\) uniformly for large \(P\), decreasing \(c'\) over any finite initial segment. Absorb the polynomial prefactor in half this exponent and sum using \(d_j\ge3^j\). Since \(a_N\ge a\), projection proves (75).

**PROVED (a necessary shifted partition test).** Use \(a'=1/16\) and, for example, \(a=1/32\). The bare interval with endpoint slices at \(\pm\lfloor a n\rfloor\) and temporal links between them is observable in the bare slab, as is its opposite copy. Use (1) with \(n=Pd_N,\ g=n/2-2\lfloor a n\rfloor\). Combining the two directions gives, for the actual TV \(\delta\) in the question,
\[
   \boxed{\qquad
      \frac{Z_n-Z_n^S}{2 Z_n}\ \le\ A_g\ \le\ \delta+C e^{-cP}.
           \qquad}                                                 \tag{76}
\]
Consequently an exponentially small answer at **any sufficiently late fixed observation level** forces \(1-Z_n^S/Z_n\) exponentially small in the stated limsup on the same list. A subexponential lower bound for that bare trace deficit in the limsup, valid on all sufficiently large allowed periods, would refute the proposed conclusion for every such level. No normalization by the vacuum scalar of the blocked action is needed. By (1) a sufficient test uses \(A_g\) with the enlarged bare intervals of §1. More generally, (75) compares the two TV problems with an arbitrarily small positive loss of relative width. It does not assert that the single trace deficit by itself bounds TV from above.


### 13.1. Two refinements of the reverse comparison

**PROVED.** In (66) the prefactor \(C_0V\) may be replaced by \(C_0 |A|\). In §12.7 start both connected set counts only at grid cells containing an endpoint of \(A\) or meeting the \(D\)-neighborhoods there. Since both grid sizes exceed \(D\), there are \(O(|A|)\) such choices. The rest is unchanged.

We can also condition on **any additional specified subset of the fine tree-gauge variables**. These mean the non-tree group links after the gauge change in §12.1 and the site gauge variables, before (67). Denote that subset by \(J\), unrelated to the schedule index. Include its values in the common conditioning of (66), and average over them along with \(Y_E\), using their true joint law. The sets being tested may themselves consist of tree-gauge variables in the indicated regions. Here are details to justify this version:

* The original unconditional marginal of each replica with the pins remains the ordinary forward experiment. Given the additional values, fix the corresponding non-tree logarithms (67) using the same reference in both copies. The remaining variables have the indicated densities with the fixed values inserted, up to constants depending on the conditioning. The principal chart ambiguity has probability zero by absolute continuity relative to Haar, since the pin likelihood is bounded and the unconditional law has a density. No continuity at a branch change is needed. Frozen site gauge variables require no change in any cost.
* Use the principal submatrix of \(K\) on free variables, retaining (68) by extension by zero. Use (70) with this submatrix and an auxiliary vector of the new dimension, with the empty case vacuous. The other quadratic terms are constant or linear in the free variables, with constant pair sum. More explicitly, one can subtract the same full local squares as in §12.5 and then put back the free-free part by (70) and the rest by this pair identity. This avoids any smallness requirement on the coefficients of the linear terms. The finite ranges and matrix bounds are uniform in the subset; the subset is fixed throughout the conditional comparison.
* In the monitored region of §12.4 test also the frozen \(x\) coordinates for the bound \(H^{1/4}\). This is exchange invariant. The witness proof of (71) covers them by (67) directly. The remaining \(z\) coordinates satisfy the original estimate by the inverse transformation on the free subspace, and the auxiliary tail bound is uniform conditional also on the additional values. The triangular changes and the exchange proof now concern just the free variables. The frozen coordinates are identical in both copies and are never changed. This leaves all the locality statements including (72) valid. If a requested read is frozen the same reversal still has the required effect.

These observations prove the conditional version without a bound uniform in atypical **values** of the extra observations. Only the subset may be arbitrary. If the reads on the far side include a disjoint set of coarser pins whose patches are well inside the far side, these pins can be generated there by a channel as in §13, since the frames and noises for them use disjoint seeds from the given pins.

**PROVED (one-variable ratio).** Conditional on any pins and any subset of the other fine tree-gauge variables, the law of one further tree-gauge variable has density relative to its Haar prior between \(e^{-b^{C}}\) and \(e^{b^{C}}\) for a fixed \(C\). Indeed, a single non-tree group link change costs at most such a factor in the unconditional density by (41)'s full-density argument, or by the bounded plaquette costs in the bare case. It affects only \(H^{o(1)}\) frame patches and predictor patches. In the likelihood of the pins, take all affected frame sites and all pinned bonds incident to them or having an affected connector. The noise densities of these bonds are between \(e^{-O(b)}\) and \(e^{O(b)}\), regardless of tag probabilities. After bounding those factors, all the affected frame and predictor choices can be summed at cost one, and the remaining expression is the same for the two values. There are \(H^{o(1)}\) affected bonds, so the claim follows by normalizing and integrating the unincluded variables. Site gauge variables are independent Haar. This is a bound on density ratios with no derivative across a branch required.

### 13.2. An area estimate for separated bare-slice information

**PROVED (SU(2), with S).** For a pair of random variables \(A,C\) with joint law \(\mu_{AC}\) absolutely continuous with respect to the product of their marginals, write
\[
 \mathcal L_p(A;C)=
   \left\|\log_+\frac{d\mu_{AC}}{d(\mu_A\otimes\mu_C)}\right\|_{L^p(\mu_{AC})},
   \qquad \log_+x=\max(0,\log x),\quad 1\le p<\infty .
\]
For two disjoint groups of bare spatial time slices, of bounded total count and physical distance at least a fixed \(s>0\) between the groups, one has
\[
                        \mathcal L_p(A;C)\le C_{p,s} P^3,          \tag{77}
\]
uniformly in \(N\) at large periods. Constants may also depend on the bound on the number of slices and the schedules. This bounds all fixed positive log-likelihood moments in the indicated norm, not a power moment of the likelihood itself.

Here is the proof. The functional cannot increase under local projections on either side, by conditional Jensen applied to the density ratio under the product and the convex function \(x(\log_+ x)^p\) (zero at zero). Go from coarse to fine across the estimates, enclosing the two fine groups in two separate unions of temporal bands on each coarser mesh, keeping their separation positive. More precisely choose a sufficiently late fixed base \(m\), and at step \(j>m\) going down to \(j-1\) enlarge each band outwards by
\(\Delta_j=(s/16)2^{-(j-m)}\)
on either side and take all link bases in that enlarged band on the coarser mesh. This costs less than \(s/8\) of the separation in total. The value \(m\) can be chosen so that the margins \(\Delta_j d_j\) dominate the block and inverse-map ranges in §12 for every \(j>m\), by the growth estimate in §13. Groups on a side may merge. Start at the bare slices, and at each step let \(A_j,C_j\) be the desired finer groups and \(Y_1,Y_2\) the next coarser groups obtained this way. There are at most \(C_s P^3 d_j^4\) reads at level \(j\), counting also any local tree variables necessary to reconstruct them. Indeed only a bounded total physical length in time is needed. The two bands have disjoint seed sets for the transition. In applying (66), for the first group observe \(Y_1\) and leave the rest unpinned, and use the distance to the unpinned bonds at least \(\Delta_j d_j-O(l_{j-1}+1)\) for the required tree variables. The other group's required fine reads and the generation of \(Y_2\) are in the unpinned region. The same applies with the groups interchanged.

Enlarge the finer data on each side to include its own coarser variables and the necessary fine tree-gauge variables \(W_1,W_2\). This includes the non-tree links and endpoint site gauges needed for each read. Use the projection inequality, then split the augmented joint to product log-likelihood into the log-likelihood for \(Y_1,Y_2\) and the logarithm of
\[
       \frac{p(W_1,W_2\mid Y_1,Y_2)}
            {p(W_1\mid Y_1)\,p(W_2\mid Y_2)} .
\]
Here \(p\) in a density denotes conditional density, and redundant variables need not be repeated. Reveal \(W_1\) successively, then \(W_2\). Each additional ratio compares two one-variable densities given the previous own variables and own pins, with versus without the additional far observations. Its logarithm has absolute value at most \(2b_j^C\) by §13.1. The expectation under the joint experiment of its positive part to the power \(p\) is at most
\[
         C_p(1+b_j^C)^p C_0\exp[-c\,\Delta_j d_j/b_j^{C_0}].        \tag{78}
\]
Indeed the expected conditional TV is bounded by (66) with one variable, the already revealed own tree variables fixed and the far observations included, projecting as needed. For a ratio \(R\), \((\log_+R)^p\le C_p(1+2b_j^C)^p(1-1/R)_+\) on the indicated range, by considering \(\log R\) below and above one. Integrating the last factor gives precisely that mean conditional TV. The far observations for a \(W_1\) read are just \(Y_2\); for a \(W_2\) read they include \(Y_1,W_1\). Thus the extra conditional version of (66) is used only at a **single step** at a time.

Minkowski's inequality and subadditivity of positive parts give a total increment at step \(j\) bounded by
\[
      C_{p,s} P^3 d_j^4(1+b_j^C)
                         \exp[-c\,\Delta_j d_j/(p b_j^{C_0})].
\]
Its sum is \(O_{p,s}(P^3)\) by the same estimate as in §13. At \(m\) the entire positive log-likelihood is bounded by \(C_m\) times the number of reads by the last product noise, or by bounded local costs if bare. If \(N\) lies in the finite range below \(m\), use that latter estimate directly with constants enlarged. This proves (77).

In particular the ordinary mutual information between the slabs is at most \(C_m P^3\) uniformly in the cutoff. For the bare enlarged slabs the conditional bridge law given the endpoint slices is a product of the two individual bridges, so their information is just that of the two endpoint groups. This follows either by the density factorization of §2 or by projections and separate channels both ways. Apply (77) and the separate blocking channels in §1. This area bound alone gives no decay with the slab separation.


## 14. A cutoff-uniform bound on the actual transfer spectrum

**PROVED (SU(2), with S).** With the bare notation of §2 on the cube, order the eigenvalues nonincreasingly and put \(p_i=\lambda_i^n/Z_n\), now starting the numbering at \(i=1\) (the largest eigenvalue is still denoted \(\lambda_0\) in formulas using that notation). Then for each \(s\ge1\),
\[
 \left(\sum_{i:p_i>0}p_i\{\log(1/p_i)\}^s\right)^{1/s}
                         \le C_s P^3.                              \tag{79}
\]
In particular both the Shannon entropy and the log of the normalized trace \(Z_n/\lambda_0^n\) are at most \(C P^3\) uniformly in \(N\). This is a bound on the transverse-size dependence at the physical cube time. It costs no power of the ultraviolet cutoff. We give the proof since measurement information need not generally bound the entropy of an operator producing it.

Write \(d\sigma(x)=T^n(x,x)\,dx/Z_n\) for the one-slice marginal and \(w=d\sigma/dx\). On \(L^2(\sigma)\) define positive kernels
\[
 K(x,y)=\frac{T^{n/2}(x,y)}{\sqrt{Z_n}\sqrt{w(x)w(y)}},\qquad
 a_z(x)=\frac{T^{n/4}(x,z)}{Z_n^{1/4}\sqrt{w(x)w(z)}} .
\]
They are pointwise positive. The operator \(K\) is also positive semidefinite and has eigenvalues \(\sqrt{p_i}\) by unitary change of measure. We have \(\|K\|_{\rm HS}=1\) and
\(K(x,y)=\int a_z(x)a_z(y)\,d\sigma(z)\).
Take the bare variables \(x,z,y\) at times \(0,n/4,n/2\). Their density against \(\sigma^3\) is \(K(x,y)a_z(x)a_z(y)\) by gluing, with marginal \(K(x,y)^2\) against \(\sigma^2\) for \(x,y\). Thus (77) bounds in every fixed \(L^p\) under this triple law both
\(\log_+ K(x,y)^2\)
and
\(\log_+(a_z(x)a_z(y)/K(x,y))\)
by \(C_p P^3\).

For \(B_0>1\), let \(D_z=\{x:a_z(x)>B_0\}\). Then
\[
 \Pr(x,y\in D_z)
        \le \Pr(K(x,y)>B_0)+\Pr(a_z(x)a_z(y)/K(x,y)>B_0)
        \le C_p(P^3/\log B_0)^p .
\]
Since \(K\) is positive semidefinite, conditional on \(z\) we have
\[
 \Pr(x\in D_z\mid z)^2
   =\langle 1_{D_z}a_z,K a_z\rangle^2
   \le \langle 1_{D_z}a_z,K 1_{D_z}a_z\rangle\langle a_z,K a_z\rangle
   =\Pr(x,y\in D_z\mid z),
\]
where the last factor is one by the marginal at \(z\). Therefore \(\Pr(x\in D_z)\le\sqrt{\Pr(x,y\in D_z)}\). This step rules out a large contribution only on one end of a factor.

Truncate \(a_z\) to \(a_z 1_{D_z^c}\) in the integral representation of \(K\) and call the result \(K_0\). Pointwise \(0\le K_0\le K\). The sum of its nonnegative eigenvalues is at most \(B_0^2\) by integrating the squared norms of the truncated vectors (expand in an orthonormal basis). Also
\[
 \|K-K_0\|_{\rm HS}^2
   \le \int K(K-K_0)\,d\sigma^2
   \le 2\Pr(x\in D_z).
\]
Keeping the first \(r\) eigenvalues of \(K_0\) costs at most \(B_0^4/r\) in squared Hilbert–Schmidt norm, by ordering and the trace bound. For \(K\) the least squared rank-\(r\) approximation error is \(\sum_{i>r}p_i\). Indeed project onto the range of any such approximant: the captured squared norm is \(\sum p_i c_i\) with \(0\le c_i\le1,\ \sum c_i\le r\) from the squared projection lengths of eigenvectors. This is at most the sum of the first \(r\) weights, attained by their span. The triangle inequality now gives, with \(B_0=r^{1/8}\), \(r>1\),
\[
           \sum_{i>r}p_i
             \le C_p(P^3/\log r)^{p/2}+2 r^{-1/2}.                 \tag{80}
\]
To see (79), sample an index with probabilities \(p_i\). For \(u>0\) the probability of \(\log(1/p_i)>u\) is bounded by \(e^{-u/2}\) for the indices \(\le e^{u/2}\), plus the tail in (80) with \(r=\lfloor e^{u/2}\rfloor\) when this exceeds one. Integrate against \(s u^{s-1}\), using probability at most one up to \(u=O(P^3)\) and choosing \(p>2s\) in (80). This proves (79). Finally \(\log(Z_n/\lambda_0^n)=-\log\max p_i\le\sum p_i\log(1/p_i)\).

**PROVED (a useful local comparison).** At the same bare coupling and transverse cube, extend **one** period from \(n\) to any \(L\ge n\) fine steps. For any bare event \(E\) in an interval of that direction of length \(\ell\le n/2\), including events involving the full transverse directions,
\[
                       \Pr_L(E)\le e^{C P^3}\sqrt{\Pr_n(E)} .       \tag{81}
\]
For the interval kernel \(A\) with the indicator inserted, the Hilbert–Schmidt norm squared of \(A T^{n/2-\ell}\) is at most \(Z_n\Pr_n(E)\), since \(0\le A\le T^\ell\) pointwise and the ordinary half kernel dominates the inserted one. The Hilbert–Schmidt norm of \(T^{L-n/2}\) is at most \(\lambda_0^{L-n}\sqrt{Z_n}\). Pair the two kernels in the trace, divide by \(Z_L\ge\lambda_0^L\), and use (79). A slice event with no positive interval length can be enclosed in an interval of one step. This comparison does not assert a common representation at the larger volume.

**Limitation.** Even (79) for every fixed \(s\) does not by summation bound \(Z_{\alpha n}/\lambda_0^{\alpha n}\) for \(\alpha<1\), which involves \(\sum p_i^\alpha\). For example, as abstract probability lists take a leading atom \(1-\epsilon\) and \(M\) atoms \(\epsilon/M\), \(\epsilon=\exp(-\sqrt{\log M})\). All fixed log moments stay bounded as \(M\to\infty\), while every such fractional sum diverges. These lists are not asserted to be Wilson spectra. A further argument is needed to use spectral control at the cube time in an upper bound such as (1).


## 15. Controlling the volume comparison without comparing the vacuum constants

**PROVED (SU(2), with S).** Fix a sufficiently late level \(m\). At the bare coupling of a represented \((P,N)\) cube put \(n=Pd_N\). For **every** rectangle \(\mathbf L\) of integer fine sides \(L_i\ge n\), without assuming any representation for the rectangle, one has
\[
 \begin{split}
  0\le n^4\,[h(n)-h(\mathbf L)] &\le \Psi_m(P,N)+C_m e^{-c_m P},\\
               \Psi_m(P,N)&\le C_m P^3\log(2+P),                  \tag{82}
 \end{split}
\]
where \(h\) is the pressure per bare site from §7, and \(P\) is sufficiently large. The quantity \(\Psi_m\) below is a sum of a **fixed number** of conditional mutual informations on the level-\(m\) cube. In particular (82) gives a sufficient starting test for §7 using just fixed-mesh observations of a single physical cube when the bare coupling is common across periods. The growth bound on \(\Psi_m\) does not itself meet that test.

The proof uses a trial distribution on an integer cover with exactly the same local marginals as the original cube. It is important to preserve the local energy expectations exactly: a small error per bare site would not give (82). We will compare the entropy gained when regions are resampled, level by level. We write \(H_\nu(X)\) for entropy relative to probability Haar on group coordinates, i.e. minus the integral of density times log density. We use \(H_\nu(X\mid Y)\) for the mean conditional entropy and \(I_\nu(X;Z\mid Y)\) for the difference \(H_\nu(X\mid Y)-H_\nu(X\mid Y,Z)\). This equals the mean relative entropy of the conditional joint law to the conditional product by factoring the densities, so is nonnegative. The entropy chain rule follows by the same factorization. When discrete tags occur in conditioning they are simply included among the conditioning variables.

### 15.1. Locality in the reverse direction with tag observations

**PROVED.** Write \(\Gamma_j\) for the discrete frame and predictor tags in the step from \(j\) to \(j-1\), storing them at the embedded coarse sites or bond bases. It is useful to include them explicitly to obtain a strictly local joint density on the tower before marginalizing. Group noises have already been integrated into the conditional densities of the output links.

We record the following precise extensions of (66) and §13.1:

* The terminal set \(T\) may be any enlargement of the set of endpoints of unpinned bonds, including an artificial terminal region with all bonds pinned. One may include \(Y_{E^c}\) and the tags of \(\Gamma_j\) based within \(10D\) of \(T\) in the far observations. One may also include the tags based at distance at least \(r\) from \(T\) on the tested side. The bound uses the number of tested reads, with the same form of constants and \(r\) decreased by at most \(O(D)\).
* In particular, given **all** \(U_{j-1}\), the marginal reverse conditional law of \((U_j,\Gamma_j)\) in a region can be replaced in mean TV by the reverse conditional law using only \(U_{j-1}\) in an \(a\)-enlargement of the region, with cost at most
\[
                  C(Pd_j)^4\exp(-c\,a d_j/b_j^{C})                \tag{83}
\]
provided \(a\) is in physical units and \(a d_j\) is larger than a sufficiently large multiple of \(D+l_{j-1}\). In applying this assertion to a set, enlarge by physical maximum distance and use bases. Link endpoints and tag positions account for the bounded margin.

Here are details concerning the tags. In the sign proof given \(U_j,Y_E\), generate the unobserved variables of the transition by their exact conditional law. Its weights are the frame and predictor masses and the pin noise factors; the unpinned outputs may then be drawn by their product noises. Declare all unpinned bonds exceptional, since their anchors lie at the terminal. At any other nonexceptional bond in §12.5 the pin factor is independent of choices and its predictor tag is uniform. At a nonexceptional frame site the frame selection is deterministic and its placeholder tag is uniform. The remaining conditional tag law factors over groups of exceptional bonds joined by shared frame sites, together with any remaining isolated frame sites. For each group the conditional kernel, including the normalization, uses just the union of its local patches. These patches are locked with a common sign exactly as in §12.5. A queried isolated frame with a nondeterministic choice also lies in a locked neighborhood since away from those the smooth branch applies. Extra isolated frame choices of uniform mass cause no dependence. Thus a group carrying far observations at the terminal is exchanged as a whole by reversal of the terminal component, including its conditional tag distribution and any unpinned output distribution. A group carrying tested observations on the other side is unchanged unless there is a connection to that component. The proof of §12.7 still works by integrating the tests against these conditional kernels, including tests of joint values of several tags. If a group reaches both sides, its locks give the counted connection. The \(O(D)\) neighborhoods suffice for a starting site of a queried tag. The marking and witness proof is unchanged for an enlarged \(T\), which only restricts where the pin-based tests are made. This proves the first assertion, also with additional frozen fine tree variables as in §13.1. The second follows by taking the local pins as \(E\), using the actual unpinned values as the far observations and expressing conditional TV by integration. Only the actual law for a **single step** is used here.

**PROVED (remote finer observations).** Given \(U_j\), consider any collection of variables \((U_k,\Gamma_k)\), \(j<k\le N\), at positions in a region \(F\). Their conditional law can be replaced by a kernel on \(U_j\) in the physical \(a\)-enlargement of \(F\), at mean TV cost at most
\[
     \sum_{k=j+1}^N C(Pd_k)^4
             \exp[-c\,a\,2^{-(k-j)}d_k/b_k^C].                    \tag{84}
\]
Use this for margins large enough for (83) at each step. In fact the true reverse law is Markov from level to level: above \(U_j\) it is independent of the lower links and \(\Gamma_j\) and lower tags given \(U_j\), by the original forward product. For level \(k\) keep the observations in the enlargement by \(\sum_{i>k}a 2^{-(i-j)}\), including all the links there. At each transition replace the true law of these retained variables given the full preceding level by the local conditional kernel of (83). To justify the sum without assuming the restricted process is Markov, compare successively experiments having the true full process to level \(k\) and the reduced kernels thereafter. In each comparison integrate the single-step error under the true preceding level and contract through the common remaining kernels. Projection gives (84). The same comparison can retain any observations below or at \(j\) including the tags for the step down from \(j\), since the average error uses the true \(U_j\)-marginal.

### 15.2. A local entropy estimate for one resampling

**PROVED.** Work on the original cube, retaining levels \(m,\ldots,N\) and the tags \(\Gamma_{m+1},\ldots,\Gamma_N\). At step \(j>m\) use the block tree-gauge coordinates of §12.1 for \(U_j\), assigning non-tree variables by their bases and site gauges to their sites. At \(m\) use raw links assigned by their bases. These changes preserve product Haar, and so preserve the corresponding total conditional entropy. All other levels may keep raw coordinates.

Let \(B\) be a spatial and temporal tile of physical side \(h_j\) and \(B^+\) its enlargement by \(h_j\) in maximum distance. Later \(h_j\) is a small fixed multiple of \(P\,2^{-(j-m)}\). Use \(X_B\) for the level-\(j\) coordinates assigned to \(B\). Let \(J\) denote any subset of the other level-\(j\) coordinates, representing previously retained tiles. Put \(Y=U_{j-1}\) if \(j>m\), omitting \(Y\) for \(j=m\). Let \(R\) comprise the following observations **only at positions outside** \(B^+\), ignoring duplications. Take the level-\(j\) coordinates, the tags of that step (for \(j>m\)), and the finer links and tags there. Then for \(j>m\)
\[
             I(X_B;R\mid Y,J)\ \le\ e_j,                           \tag{85}
\]
where after summing over all tiles and levels the errors will be exponentially small in \(P\). At \(j=m\), writing \(R_m^0\) for just the level-\(m\) variables outside \(B^+\), one has
\[
             I(X_B;R\mid J)\ \le\
                  I(X_B;R_m^0\mid J)+ e_m'                        \tag{86}
\]
if the first information on the right is taken with \(B^+\) **shrunk to the enlargement by \(h_m/2\)**. In other words in that term use all level-\(m\) variables at distance \(>h_m/2\) from \(B\). The larger exterior set on the right accommodates (84).

To prove these statements, use (84) with \(F\) the exterior of \(B^+\) and \(a=h_j/4\). All needed level-\(j\) inputs there are determined by the level-\(j\) coordinates at distance \(>h_j/2\) from \(B\), since the block tree radius is \(o(h_j)\) for the margins used. Enlarge the revealed exterior to include those coordinates and, for \(j>m\), the level-\(j\) tags outside \(B^+\). Call this enlarged level-\(j\) exterior \(R_0\). For \(j>m\) apply (66) in the version of §15.1, with all \(Y\) pinned, \(J\) frozen, and artificial terminal at distance at least \(h_j/3\) from \(B\). It bounds the mean conditional TV for \(X_B,R_0\) given \(Y,J\). The remote upper observations can be added by the reduced kernel depending only on \(R_0\). Restoring their true law costs at most twice (84) in the mean conditional TV: the joint and the product with the corrected exterior marginal each cost at most that estimate. At \(m\), instead condition on \(J,R_0\) and compare only the upper observations, at cost at most twice (84). Use the chain rule for mutual information in that case.

For the conversion to entropy, all the conditional densities of \(X_B\) used in these information comparisons have logs bounded in absolute value by \(b_j^{C}(P d_j)^4\). To see this, one may condition additionally on the remaining level-\(j\) variables and all finer levels with their tags. The incoming noise product gives that ratio bound over the whole \(U_j\) space, or use the Wilson cost for \(j=N\). For \(j>m\) the output likelihood at \(Y\) uses the frame and predictor masses and the bounded positive noise factors. Specifying exterior tags in it does not introduce an uncontrolled ratio: their local patches, including the patches of the incident frame sites, are far from \(B\). After bounding the product of **all** the \(Y\)-noise factors by \(e^{\pm b_j^{C}(Pd_j)^4}\), the total mass for the specified exterior tags uses only these exterior patches by summing the unused tags. It is independent of \(X_B\), and any zero value concerns null conditioning data. These comparisons are invariant under the product Haar tree change, and pass to the desired conditionals by averaging. Finally, for a likelihood ratio \(R'\) between two such conditional densities, \(\log_+ R'\le C(1+b_j^C(Pd_j)^4)(1-1/R')_+\), as in (78). This proves (85)–(86) with errors bounded by this last coefficient times
\[
  C(Pd_j)^4 e^{-c h_j d_j/b_j^C}\,{\bf1}_{j>m}
       +\sum_{k=j+1}^N C(Pd_k)^4
          \exp[-c h_j\,2^{-(k-j)} d_k/b_k^C].                     \tag{87}
\]
All references here are to the original cube law. In particular no selected history on a cover is being used.


### 15.3. Constructing a law with exact local marginals on the cover

**PROVED.** Use a rectangular cover with sides \(a_iP\), where \(a_i\) are arbitrary positive integers, and write \(q_0=\prod a_i\) for its number of sheets. All kernels and bare costs on it use the cube parameters. We construct a trial distribution, distinct in general from the Wilson law there.

At the outset copy **one** sample of the entire cube tower, including the indicated tags, periodically onto all sheets. This singular initialization gives the exact cube law on any box projecting without identifications. We now resample to create entropy. Choose a sufficiently large fixed integer \(K\) divisible by eight. At each \(j=m,\ldots,N\) partition each coordinate period \(P\) into \(K 2^{j-m}\) equal half-open intervals of physical length
\[
                           h_j=P/(K 2^{j-m}),
\]
repeating the same pattern on the cover. Assign discrete variables by their positions, without rounding the geometric grid. Color each four-dimensional tile by its four indices modulo eight. Fix an order on the colors and on tiles of the same color in the cube. We use the corresponding colors also on the cover. The margins used in §§15.1–15.2 hold for sufficiently large \(P\), uniformly for all steps: \(h_jd_j\) grows at least as \(P d_j^v/K\) for some \(v>0\) by the estimate of §13, and the radii in fine units grow more slowly than any positive power of \(d_j\). We may use any fixed larger \(K\) and take \(P\) sufficiently large afterwards.

Perform the levels in **increasing** order. At \(j\) convert that level to the coordinates of §15.2, before doing the following rounds in color order. For each tile \(B\) of the current color, update the following in its \(B^+\):

* all level-\(j\) coordinates except the ones already retained on tiles of earlier colors at that level;
* all finer levels, including their tags, and the tags of the step down from \(j\) when \(j>m\).

Use the exact **cube conditional law** for this update given the exterior of that list. Updates within a round are independent given the current data. Retain on each \(B\) the new level-\(j\) coordinates. Upon finishing the level, restore its raw coordinates. All lower link configurations already obtained are left unchanged. Finer data are allowed to be refreshed even over the locations of the retained level-\(j\) tiles.

Here are details establishing that this prescription makes sense and preserves local laws. Relative to product Haar and counting for the discrete tags, the joint cube density before any updates is proportional to the product of the bare Wilson factors and the factors for individual frame tags, predictor tags and noisy bonds of the included steps. This follows from RG/Block.lean lines 16–74, with the frame inputs in RG/Patch.lean. Each factor touching updated variables has all its reads within a further \(o(h_j)\) of \(B^+\), uniformly over \(k\ge j\). Indeed for all those steps the physical read ranges are bounded by a fixed multiple of \((J(k)+5)/d_{k-1}\), and the local coordinate changes cost \(O(l_{j-1}/d_j)\) when used. Apply the geometric decay of the meshes and slow growth as in §1. The step below \(j\) using only \(U_{j-1}\) and coarser data does not touch the updated variables. Thus the cube conditional density for the update is the normalized product of the touching factors, depending only on the local exterior, including any fixed variables in the patch. Zero normalizers can be defined arbitrarily on the exceptional boundary data, which have cube probability zero. Same-color enlarged tiles are separated by much more than the factor ranges. For any collection of such updates projecting injectively into a local cube window, the cube conditional law of the collection with the rest held fixed factors into their stated conditional laws. This uses the product with explicit tags, without a claim that the marginalized log likelihood has finite range.

For a formal local check, suppose before a round the joint marginals on boxes of side at most \(a\) agree with those on the cube by projection. A box of side at most \(a-C h_j\) afterwards is determined in distribution by the previous data in a box enlarged by at most \(C h_j\) in side, using the updates whose enlarged tiles meet it. One can take a fixed numerical \(C\), since each such tile and every exterior argument used by its conditional are within a fixed multiple of \(h_j\) of the tested box. Work always with \(a\le P/2\), so those updates project without collisions or extra interactions around the other side of the torus. Their joint effect under the projected input law is an exact Gibbs resampling on the cube, preserving that law by disintegration. This proves the new local assertion, including that null boundary choices were unused. The conversions to and from tree coordinates satisfy the same assertion with a bounded additional cost in units of \(h_j\). At every level there are only \(8^4\) color rounds and two conversions at most. Since \(\sum_{j\ge m}h_j=2P/K\), we can take \(K\) so large that the total loss is less than \(P/4\). Hence the final law \(\nu\) and all the intermediate laws have the exact corresponding cube marginals on all boxes of side at most \(P/4\). In particular the expected bare action under \(\nu\) is \(q_0\) times its cube expectation. This argument uses no guess about near-independence across the seams of the cover.

### 15.4. Counting the entropy gained

**PROVED.** Write \(\mu\) here for the cube tower law. Define the fixed-mesh quantity precisely by
\[
       \Psi_m(P,N)=
          \sum_{B\ \mathrm{at}\ m}
           I_\mu\big(U_m(B);\, U_m(\{x:d_\infty^{\rm phys}(x,B)>h_m/2\})
                             \mid U_m(B_{<})\big).                 \tag{88}
\]
Here the sum is over the \(K^4\) tiles **on the cube**, \(B_<\) is the union of the preceding tiles in the specified color and tile order, and a set indexes raw links by base position. Duplicated observations already in the conditioning field have no effect. The distance in (88) is in physical units. Thus (88) involves no finer data. In (85)–(86) take \(J\) to be the corresponding preceding level-\(j\) coordinates in the cube order.

Use the chain rule for \(H_\nu(U_{m:N})\) on the cover in increasing level order and, within each level, in the projected tile order with copies of a tile ordered arbitrarily. The entropy of each retained tile given all lower links and the level-\(j\) past in this order is at least its mean entropy given the **entire state just before its round**. Indeed the previously retained tiles of earlier rounds and lower links are functions of that state. Other retained tiles in the same round are independent of the tested update conditional on the state. Further conditioning gives the asserted lower bound, and all the retained values persist. By exact local agreement this last mean entropy equals the cube mean entropy of the tile under its actual resampling conditional. All the same-color predecessor tiles of the cube are outside \(B^+\). By disintegration, the latter mean is exactly
\[
                      H_\mu(X_B\mid Y,J,R)
\]
with the definitions in §15.2. The lower levels below \(Y\) and their tags add no dependence once \(Y\) is given. In particular this equality is about the *marginal* of the updated tile, integrating the rest of the simultaneous update. It does not condition on the old values of the variables being resampled. Mean entropies here are finite: in the cube the densities for this marginal have finite upper and positive lower bounds as in §15.2, and the same bounds pass to mixtures. Iterating across retained tiles gives joint densities with finite entropy on the cover even though its initial law was singular. The Haar changes of variables preserve these entropies.

Apply (85)–(86) and sum the cube chain rule over the tiles. With the omitted \(Y\) at \(m\), the sum of \(H_\mu(U_j\mid U_{j-1})\) from \(m+1\) to \(N\) plus \(H_\mu(U_m)\) is exactly \(H_\mu(U_{m:N})\), by the reverse Markov factorization of the link tower. This gives
\[
  H_\nu(U_{m:N})
       \ge q_0\{H_\mu(U_{m:N})-\Psi_m(P,N)-C_m e^{-c_m P}\}.         \tag{89}
\]
For the error bound, the tile count per level is \((K2^{j-m})^4\). In (87) multiplying by the entropy conversion coefficient costs at most a fixed power of \(P d_k\) for an error indexed by \(k\ge j\). Also \(h_j2^{-(k-j)}d_k/b_k^C=h_k d_k/b_k^C\ge c_m P d_k^{v'}\) for some \(v'>0\). The tile counts and number of appearances \(j\le k\) are polynomially bounded in \(d_k\); sum as in §13. This proves the bound uniformly in the top index.

To extract the bare entropy we need an **upper** bound on \(H_\nu(U_{m:N-1}\mid U_N)\). We show
\[
  H_\nu(U_{m:N-1}\mid U_N)
       \le q_0\{H_\mu(U_{m:N-1}\mid U_N)+C_m e^{-c_m P}\}.          \tag{90}
\]
It suffices, by the chain rule downwards and by dropping conditioning, to bound the sum of the one-step entropies \(H_\nu(U_{j-1}\mid U_j)\). On the cube the downward link transitions are Markov, so these entropies sum to the desired conditional entropy there. The trial law need not have the Markov property.

For each step order the output bonds in the cube, using the same order of residues on the cover with arbitrary order among copies. For each bond drop all conditioning except the fine \(U_j\) reads and the earlier output bonds in a box of radius \(P/20\) in physical units about it. Use in this box only earlier residues of the cube order. The resulting mean entropy is exactly the cube one with that local conditioning, by the local law of §15.3. We claim that the cost in the cube of this deletion of conditioning, per output bond, is at most
\[
                         b_j^{C} \exp(-c P d_j/b_j^{C}).           \tag{91}
\]
To check it, declare a bond rough if a fine plaquette with chord \(>\varepsilon\tau\) occurs within the enlarged neighborhood of §12.1 needed for its frame and predictor tests. This radius in fine sites is \(H^{o(1)}\). Else the output at that bond is independent of all tag choices conditional on the fine field. The distribution of the outputs conditional on the fine field therefore factors over the components of rough bonds joined by shared sites and the other individual bonds, by the tag product rule. All input patches for a component lie in its range enlargement. Unless the component of the tested bond (or that singleton) reaches distance \(P/40\), its entire definition, including closure under neighbors and every conditional density inside it, can be read within the local box. A local search to this distance suffices. On this event the density of the tested bond given the full input and earlier outputs depends only on the stated local conditioning. Consequently it also agrees there with the reduced conditional density by the tower rule. This uses the fact that the success event of the search is local. Every conditional density used here lies between \(e^{-b_j^{C}}\) and \(e^{b_j^{C}}\) by the final independent bond noise. Hence the entropy difference is bounded by \(2b_j^{C}\) times the search failure probability, enlarging the fixed power as needed.

A chain of rough bonds reaching this distance gives a connected set of marked small cells of size at least \(c P d_j/M\) up to constants in the adjacency. Indeed each rough bond has a marking plaquette at fine distance \(H^{o(1)}\ll M\), so successive witness cells are at most a fixed number of grid steps apart. Use this bounded-degree enlarged adjacency and the connected set count from §9.5. By (43) the probability is at most \(\exp(-c P d_j/M)\) with constants decreased for large \(P\). This proves (91), since \(M\le b_j^{O(1)}\). Summing (91) over bonds and levels as in (89) proves (90).

Subtract (90) from (89). The bare marginal of the trial law has entropy at least \(q_0\{H_\mu(U_N)-\Psi_m(P,N)-C_m e^{-c_m P}\}\). Nonnegativity of relative entropy against the bare Wilson law on the cover gives
\[
 \log Z(a_1n,\ldots,a_4n)
   \ge H_\nu(U_N)-\beta_{N,p,N}\,\mathbb E_\nu S_{\rm bare}
   \ge q_0\{\log Z(n,n,n,n)-\Psi_m(P,N)-C_m e^{-c_m P}\},
\]
where \(S_{\rm bare}\) denotes the total bare plaquette cost. We used exact local energy agreement. For any larger integer rectangle take a coordinatewise larger integer cover and use monotonicity of \(h\) in each coordinate from §7.1. This proves the first line of (82).

For the second line of (82), each summand of (88) is bounded by the mutual information of a tile with its entire complement by the chain rule. Split from the tile a boundary layer of thickness \(w\) in level-\(m\) sites. Information of this layer with the complement is at most \(C_m\) times its number of links by the uniform one-link density bounds (also true for the bare law at \(m=N\)). The remaining interior information conditional on this layer is at most \(C_m (Pd_m)^8 e^{-c_m w}\) by (39) and the log density conversion in §15.2. The layer has at most \(C_m P^3(1+w)\) links by the rectangular geometry. Choose \(w\) a sufficiently large multiple depending on \(m\) of \(\log(2+P)\) and sum over the fixed number of tiles. This proves (82).

**PROVED (a fixed-mesh version of the missing input).** At the represented cube's coupling, (82) implies
\[
                  x(Pd_N)\le 16\{\Psi_m(P,N)+ C_m e^{-c_m P}\}.     \tag{92}
\]
Consequently if the bare coupling is \(b_N\) independently of period, it suffices that at **one** sufficiently large allowed physical period \(P_0\) the right side of (92) has limsup at most \(x_*\) of (31). Take \(T=P_0\) in (32). For the source version with potentially period-dependent actual coupling one must still ensure that the same estimates apply at the couplings of the desired list. Equation (92) is a bound from one represented cube at its own coupling. Smallness at that cube has not been proved. In particular conditioning on earlier tiles in (88) cannot just be omitted.


## 16. Fixed shift after the ultraviolet limit, with one spatial direction taken last in the finite tori

**PROVED (SU(2), with S).** The volume estimate allows another order of limits in the fixed-shift result. Keep the rectangular convention of §4, use \(x\) for spatial direction 3, and take \(L_x,L_y,L_z\) to be positive integer multiples of \(P\). For fixed sufficiently late \(m\), \(P\) sufficiently large, and **any fixed** such \(L_y,L_z\),
\[
       \boxed{\qquad
        \lim_{\substack{L_x\to\infty\\ P\mid L_x}}\ 
        \liminf_{N\to\infty}
         d_{\rm TV}(q_{(L_x,L_y,L_z);P,N},S_2 q_{(L_x,L_y,L_z);P,N})
                         =1 .\qquad}                              \tag{93}
\]
In fact it is enough that \(L_x,N\to\infty\) jointly here. In particular the iterated limit with \(L_y,L_z\to\infty\) on the outside is one, as is the spatial limsup over rectangles after the UV limit. There are sequences with all three spatial sizes diverging and UV taken first. The argument does not use a uniform estimate for how long \(L_x\) must be as \(L_y,L_z\) increase. Thus this section alone does not assert a spatial **limit** at bounded spatial aspect ratio after UV removal. The result for all aspect ratios with the spatial limit taken first was (19).

The new mechanism is a finite-dimensional invariant algebra on an infinite cylinder with fixed transverse sizes in physical units, obtained from a uniform trace bound. It replaces the finite-cutoff inversion in §4.

### 16.1. Many spatial cells have a short signal

**PROVED.** Use §4's \(F^{\rm obs}=B_0-B_{2u}\), now with \(u=d_m e_x\) and \(x\) the spatial shift axis. Use \(r\) of §3, and put \(s_0=8r\) in level-\(m\) time steps. Write \(F(t,w)\) for the bare conditional mean of the corresponding translated observation, at level-\(m\) time \(t\) and spatial site \(w\). This is a bounded real function of the bare field, with the \(\beta\) parameter of the matching cube. In a spatial tile of side \(P/2\) choose a central subcube of side \(P/8\) of centers and use also a time interval of length \(P/8\) about time zero. Use the level-\(m\) sites therein and the same placement in each translated tile, rounding inwards. The following bad event on the matching cube has probability at most \(\exp(-c_m P^4)\):
\[
     \text{the average of }F(t,w)F(t+s_0,w)
        \text{ over these centers is less than }c_*                \tag{94}
\]
for some \(c_*>0\) independent of the cutoff and large periods. Use only centers a fixed positive fraction of \(P\) inside the spatial tile, so the event has all its bare reads there. We justify the exponential probability estimate.

First use the actual output products. Expand \(F^{\rm obs}\) into the two \(B\)'s as in §4.1. In the Gaussian box comparison of §3 take just the indicated centers, trimming those too close to box boundaries for any of the reads at either time and either spatial offset. For sufficiently large \(P\) their discarded fraction is \(O(w_{\rm box}/L)+o_P(1)\), where \(w_{\rm box}=\lfloor\sqrt L\rfloor\) is §3's boundary width and \(o_P(1)\to0\) at fixed \(m\). This follows by counting boundary strips in the partition, translating the strips for each offset. The original set of centers has at least a fixed positive fraction of \(V_m=(P d_m)^4\) sites. The paired centers offset by \(2u\) are in distinct boxes. Just as in (13)–(17), the reference expectation of the resulting Gaussian-coordinate average is bounded below by a fixed positive constant for late \(m\), by the uniform covariance estimate. Its Lipschitz constant in standard normal coordinates is \(O(r^2/\sqrt{c_d V_m})\), as in (16). Thus the probability under the reference of a downward deviation of a fixed smaller constant is at most \(\exp(-c V_m c_d/r^4)\) by the exponential moment proved there.

The chance that more than \(L^{-1/2} V_m\) sites are in bad boxes is at most \(\exp(-c V_m)\) for late \(m\). Indeed that would give at least \(c L^{-4-1/2}V_m\) distinct internal unhealthy plaquettes with direct cost \(H^{2-o(1)}\) each. This beats \(C V_m\log b\) from the partition lower bound in §3.1, since \(L\le H^{1/10}\). On every other bit pattern the pointwise density bound in the proof of (12) costs at most \(\exp(V_m L^{-1/2+o(1)})\), by (10) and \(|\log z_B|\le C|B|\log b\). This is absorbed by the Gaussian deviation exponent, since \(r^4=L^{1/4+o(1)}\) and \(c_d^{-1}=L^{o(1)}\). Replacing values at centers in bad boxes affects the bounded average by at most \(C L^{-1/2}\), and on the others we have the uniform error of §3.4. This proves the exponential lower-tail bound with a fixed positive threshold for the output average. The average in (94) is the conditional mean of that average given the bare field, since the two time cones have disjoint seeds. A variable in \([-1,1]\) with conditional mean below half the threshold must have conditional probability at least a fixed positive constant to be below the original threshold. This proves (94), decreasing \(c_*\) and the rate. The estimate is uniform in \(N\ge m\).

Include the reflections of the bad event in the spatial midplanes of the tile, taking their union. This makes the same event usable in the reflected chessboard, at the cost of only a fixed factor in its probability. We now pass to arbitrary spatial multiples of \(P\). Write \(a_i=L_i/P\) and \(q_1=a_x a_y a_z\). There are \(8q_1\) spatial tiles of side \(P/2\). For any \(k\) specified tiles the probability of these bad events in all of them is bounded by
\[
                              \exp(-c_m P^4 k).                    \tag{95}
\]
To see this apply the proof of the chessboard inequality in §9.2 in the spatial directions to reduce to the \(k/(8q_1)\) power of the probability of full dissemination. If that full probability is zero the same conclusion follows by adding a positive constant to the event functions and taking a limit, with the same reflection proof. For the full numerator, in direction \(i\) each tile layer has thickness \(n/2\) in bare units, with the same transverse pattern mirrored in successive layers. Its integral kernel \(A\) includes all insertions within one layer, with spatial energies at endpoints split as in §2. The numerator along that direction is \(\operatorname{Tr}((AA^*)^{a_i})\le(\operatorname{Tr}AA^*)^{a_i}\) by positivity. This replaces its side by \(P\) in physical units with the two reflected layers retained. Apply in all three directions. The result is at most
\[
             Z(n,n,n,n)^{q_1}\,\Pr_{\rm cube}(\text{one bad tile})^{q_1}.
\]
Only bare observables are inserted, and their finite reads are the same on these rectangles. Divide by the actual bare rectangle partition. By (82) the loss is at most \(\exp(C_m q_1 P^3\log(2+P))\), absorbed by (94). This proves (95).

### 16.2. The invariant algebra of the limiting cylinder

**PROVED.** Consider any sequence \(L_x\to\infty,\ N\to\infty\) with fixed \(P,L_y,L_z\) as stated. Let \(\mathcal T\) be the countable group of physical time translations \(\bigcup_{k\ge m}d_k^{-1}\mathbb Z\) modulo \(P\). In addition to the actual coarse outputs, retain the **bare conditional-mean tests** \(F\) at all translations in \(\mathcal T\) of their time centers and all original level-\(m\) spatial positions. At finite cutoff use these shifted bare tests when the displacement is on the bare lattice, which holds eventually for each fixed finite set. They are defined simply by translating their finite bare input functions. There is no requirement that the coarse lattice itself have a fractional-step translation symmetry.

Extract a joint local weak limit of these bounded tests and of the level-\(m\) link variables. If necessary also take a limit of the parameter in the definition of \(B\) on its compact band. This gives weak convergence of the continuous output tests with those parameters. Use compactness on countable coordinate sets. Time shifts in \(\mathcal T\) and time reflections about the corresponding centers preserve the distribution of the process of bare tests, by translation and reflection of the Wilson field and §3.5. The spatial sites along \(x\) now run over \(\mathbb Z\) at level \(m\). In this subsection and the next, \([\,\cdot\,]\) denotes \(L^2\) averaging along this single direction by one level-\(m\) step, first on the process of bare tests. This projection has **finite rank**, with an upper bound allowed to depend on \(P,L_y,L_z\).

Indeed, use the Wilson transfer in direction \(x\) with transverse sides \(n,L_y d_N,L_z d_N\), and put \(R=L_xd_N\). For its ordinary trace at length \(n\) we have
\[
                         Z_n/\lambda_0^n\le B_*<\infty              \tag{96}
\]
uniformly in \(N\). To verify this take the difference of pressures at \(x\)-length \(n\) and at infinite \(x\)-length, with the same transverse sizes, and multiply by \(n\) times the transverse volume. The latter limiting directional log partition per unit length is \(\log\lambda_0\) by the spectral expansion. By monotonicity and (82) the difference after multiplication is at most \( (L_y L_z/P^2)\,C_m P^3\log(2+P)\). Exponentiate to get (96).

For any fixed finite family of bounded real continuous cylinder tests \(D_i\) of the process, bound their magnitudes by one by rescaling. Enclose them in a common bare interval in \(x\) of length \(b'\), with \(b'/d_N\) bounded independently of \(N,L_x\). They have insertion kernels dominated by \(T^{b'}\) pointwise, so with operator norms at most \(\lambda_0^{b'}\) by the integral inequality applied to absolute values. At spatial displacement \(s\) in level-\(m\) sites let \(q=s d_N/d_m\). When both gaps \(q-b', R-q-b'\) are at least \(n\), the matrix
\[
                    \big(\mathbb E D_i\,\tau_{s e_x}D_l\big)_{il}
\]
has a kernel expansion with two transfer indices as in (18), now using the two different insertions. Retain only indices with \((\lambda/\lambda_0)^n\ge1/2\). There are at most \(2B_*\) such indices. The retained matrix has rank at most \((2B_*)^2\), **also after averaging over such displacements**, since the insertion vectors for each pair of indices do not depend on \(s\). The omitted entries have magnitudes bounded by
\[
                 B_*^2\{2^{1-(q-b')/n}+2^{1-(R-q-b')/n}\}.
\]
This follows by dividing by \(\lambda_0^R\), using \(Z_R\ge\lambda_0^R\), the insertion norm bounds and (96) for the sums at exponent \(n\).

Take the local limit first for averages of \(s=1,\ldots,M'\) with fixed \(M'\), treating the bounded number of initial displacements not covered by the estimate by zero approximation. The second error term tends to zero and the first is summable in \(s\) with constants fixed by the transverse sizes and family. Thus as \(M'\to\infty\) the mean error goes to zero. Matrices of bounded rank are closed (all larger minors vanish); the retained entries are bounded by the estimates, so subsequences for a fixed finite matrix suffice. The limiting Gram matrix of \([D_i]\) has rank at most \((2B_*)^2\). By density of continuous cylinder functions this is the rank bound for the whole invariant subspace.

A finite-dimensional invariant \(L^2\) implies that the invariant sigma field has only finitely many atoms modulo null sets. Otherwise successively split non-atomic or nonsimple pieces to obtain arbitrarily many disjoint positive-measure indicators. Let the number of atoms be \(b_*\). The time group \(\mathcal T\) preserves this sigma field and acts by permutations, so the kernel of its action contains the multiples \(b_*!\,\mathcal T\). They are dense in the time circle, since \(b_*!/d_k\to0\). No assertion that a homomorphism from a dense subgroup to a finite permutation group must be trivial has been made.


### 16.3. Conditional reflection positivity and a nonzero averaged test

**PROVED.** If a bounded function \(D\) of finitely many of the translated bare tests has all its temporal support intervals (including their buffers) in an arc of length strictly less than \(P/2\), then \([D]\) is fixed by **every** time reflection \(\Theta_s:t\mapsto s-t\) with \(s\in\mathcal T\), hence by all translations in that group. Here supports can be taken with any fixed small additional margin and we use only the indicated local sigma fields. To prove this, fix \(s\). Reflection positivity holds in either open half for \(\Theta_s\) on the bare-test process: at finite cutoff all required centers are available eventually and the reflection maps bare sites to bare sites. For disjoint reflected time supports the interval insertion and its adjoint give the positive squared-coefficient form of (18), also when the reflection plane lies between two bare slices. Pass through continuous cylinders and \(L^2\) closure. By translations in the dense kernel from §16.2, \([D]\) can be represented on either open half: translate the entire arc strictly inside that half, without changing the projected variable, then use spatial averages there. The same holds for \(\Theta_s[D]\), since reflection commutes with the spatial projection. Thus their difference is represented on a half. It reverses sign under \(\Theta_s\), so positivity makes its squared norm zero. This proves the assertion. We did not need a time-continuous version of the action on the invariant algebra.

For the remaining calculation use level-\(m\) time indices again. Fix a transverse site \(w_\perp\) in \(y,z\) and suppress the zero \(x\)-coordinate. Put
\[
                    C_h(w_\perp)=[F(0,w_\perp)F(h,w_\perp)] .
\]
Use the integer range \(4r\le h\le h_*=\lfloor 7P d_m/16\rfloor\). For sufficiently large \(P\) the supports of the two tests are disjoint in time and lie together in an arc of length \(<P/2\). Any event in the sigma field generated by these finitely many averages is therefore invariant under the time group and all the reflections, and is measurable on any required open half. In fact each generator can be shifted there separately by the dense kernel. Consequently
\[
        C_h(w_\perp)\ge0,\qquad
        C_h(w_\perp)^2\le C_{h-1}(w_\perp) C_{h+1}(w_\perp)
                 \quad(4r<h<h_*)                                  \tag{97}
\]
almost surely, with nonnegativity also at the endpoints. For the first inequality insert \(F(0,w_\perp)\) times the indicator of any such event in reflection positivity with reflection \(t\mapsto h-t\). The expectation with the indicator equals the one with \(C_h\) by spatial invariance of the event. For the second use the two tests centered at \(0,-1\) and reflection \(t\mapsto h-1-t\). The positive two-by-two matrix conditional on these averages has entries \(C_{h-1},C_h,C_{h+1}\) by time invariance of the projections. Test all rational combinations to get the assertion almost surely. The same disjointness margins as in §3.5 hold by choosing \(m\) late enough. This use of finite-dimensionality involves no cutoff-dependent inverse.

For a fixed transverse tile and its central set of transverse sites \(D_\perp\) from (94), one has
\[
              \frac1{|D_\perp|}\sum_{w_\perp\in D_\perp}
                                C_{s_0}(w_\perp)>0\quad\text{a.s.}  \tag{98}
\]
Indeed the probability of the strict failure events (94) in any \(k\) specified successive or nonsuccessive tiles along \(x\) in the limit is bounded by (95), by weak convergence of the finite list of bare tests and openness of strict failure. We use the unreflected events, contained in the reflected unions. For a string of \(M'\) tiles the probability that at least a small fixed fraction \(\delta>0\) fail is at most
\(2^{M'} e^{-c_m P^4\delta M'}\).
Take \(\delta<c_*/(2(1+c_*))\) and \(P\) sufficiently large. The average of the tile statistics is then at least \(c_*/2\) with probability tending to one. Do this also for all \(P d_m/2\) offsets of the spatial tiling in direction \(x\) by level-\(m\) steps, using translation invariance and a finite union bound. Averaging over offsets converts the \(x\)-averages into ordinary consecutive translation averages, up to bounded shifts of their ends, so the limit in \(L^2\) equals the mean over \(D_\perp\) and the indicated times of the corresponding spatial projections. Time invariance proved above removes that time average and gives (98). Equations (97)–(98) imply strict positivity of the same transverse mean at \(h_*\), since a positive interior entry forces a positive next entry.

Return to the observed variables on the jointly extracted law. For each of the two-time products in question, its \(x\) average is the same almost surely as that of the product of its two bare conditional means. At finite cutoff the centered difference has zero correlation with spatial translates with disjoint seed sets and disjoint translates of their unions, with overlap range bounded in physical units independently of \(N,L_x\). The resulting \(O_m(1/M')\) squared-norm estimate for a string of length \(M'\) passes to the joint limit for each fixed \(M'\). This also applies to single \(B\) tests and the linear combinations at offsets \(0,\pm u,\pm2u\): include the individual corresponding bare means in the extraction if needed. For the \(F\) products one can use the difference variables directly.

Write \(M(v)\) for the \(x\)-average of \(B(0,w_\perp)B(h_*,w_\perp+v)\), also averaged over \(w_\perp\in D_\perp\), with \(v\) a displacement along \(x\). As in §4.4, \(M(v)=M(-v)\) almost surely. To check the sign argument in this limit, lift the odd difference to its conditional mean in a spatial interval about \(x=0\). Its reflected kernel is skew-adjoint, so at each fixed sufficiently large displacement along \(x\) the expectation with its translate is nonpositive by the bare transfer formula, including on the rectangles. Disjoint seeds give this for the observed difference as well. Pass to the limit on local tests and average the variance as in §4.4. We conclude
\[
          2(M(0)-M(2u))
             = |D_\perp|^{-1}\sum_{w_\perp\in D_\perp} C_{h_*}(w_\perp)>0
                          \quad\text{a.s.}
\]
The statistic \(M(u)-M(-u)\) is zero, and under the relative shift its absolute value is strictly positive by this equation. Choose a common time translation of the two centers so they both lie strictly inside the requested slabs with the full supports of \(B\). This is possible since \(h_*/(Pd_m)\to7/16\), strictly between \(3/8\) and \(1/2\); for example move the first center towards the other slab by approximately \(P/32\). Translation invariance preserves the assertions.

The tests of averages are implementable on finite windows exactly as in §4.4. For weak rather than TV convergence of finite marginals, use a bounded continuous function of the absolute statistic rising from zero below a small threshold to one above twice that threshold. After choosing the threshold, the finite length can be chosen to approximate the limiting test expectations by \(L^2\) convergence of averages. The finite bounded continuous tests pass through the subsequence, also for the shifted comparison. This gives limiting TV one along every extracted subsequence, proving (93).


## 17. A surface bound without the logarithm, and a moment estimate for conditional likelihood ratios

**PROVED (SU(2), with S).** The \(P^3\log(2+P)\) in (82) can be replaced by \(P^3\), with a different \(C_m\). More generally the following controls the *logarithm* of the exchange ratio of §9, also when the regions touch. Use a split \(A,D,C\) as in §9, abbreviate the endpoint sets of \(A,C\) by \(A_*,C_*\) and use distance in level-\(m\) sites. Write
\[
              b_{\rm cut}(\alpha)
                 =\sum_{a\in A_*}e^{-\alpha\,d_\infty(a,C_*)}.
\]
The two fields \(U,V\) can have **any** joint law with both marginals \(\mu\) and equality on \(D\). Write \(U',V'\) for their exchange on \(A\), and
\[
       L=\log\frac{\rho(U)\rho(V)}{\rho(U')\rho(V')}.
\]
There are \(\alpha,p>0,\ C<\infty\) depending on the fixed late level but uniform in the period and finer cutoff, such that
\[
                    \mathbb E e^{p|L|}
                           \le \exp(C\,b_{\rm cut}(\alpha)).        \tag{99}
\]
One can take \(p^{-1},\alpha^{-1},C\le b_m^{O(1)}\) choosing \(p\le1\). The estimate can equally be used with \(A,C\) interchanged. Empty sets give \(L=0\). The explicit terms in (40) contribute at most \(b_m^{O(1)} b_{\rm cut}(\lambda_m)\) deterministically to \(|L|\): charge each term meeting both sets to an endpoint in \(A_*\), using its own diameter in (40). This proves (99) in the bare case. We work on \(\log g\) for \(N>m\).

### 17.1. A sparse set of components to retain

**PROVED.** Use the small and large cell grids, \(M,W\) of §9, with \(W\) a sufficiently large fixed power of \(b_m\). Constants in pure grid geometry below do not depend on these sizes. Use the union of the two random marked patterns in (43). Add as deterministic marks the small cells meeting both \(A_*,C_*\), called seam cells. This common pattern covers the exceptional plaquettes of all four fields. Indeed on each other cell a whole restriction is taken from just one input since every link on it has both endpoints in the cell. In each of the four fields use the repair with this *same* pattern, and the same local choices when local inputs agree. These repairs are used in pointwise estimates only.

First discard the marked components containing seam cells. Next discard some more components until the following holds for the remaining ones. In **every** connected set of \(s\) large cells that touches both \(A_*,C_*\), the number of remaining marked small cell centers assigned to that set is less than \(\delta s\), with a sufficiently small fixed \(\delta>0\). To do so, whenever there is a violation, discard all remaining components with a center in the violating set. Use any fixed order to resolve choices. Each operation removes at least one center and leaves whole components. Let \(K_{\rm del}\) be the number of discarded small cells, including deterministic seam cells. For constants \(C_0,c_0>0\) one has
\[
              \mathbb E e^{K_{\rm del}}
                    \le\exp(C_0 b_{\rm cut}(c_0/W)).               \tag{100}
\]

Here is a counting proof of (100). The number of seam cells is bounded by a constant times the number of \(a\in A_*\) within \(2M\) of \(C_*\). The other cells in the first discard are unions of disjoint connected sets of random marks (omit the seam cells), rooted next to a seam cell. The number of candidate rooted sets of size \(k\) per seam cell is at most \(C_1^k\) by the traversal argument in §9.5. For a later discard enlarge the violating large-cell set by all large cells to which the discarded centers at that operation are assigned. The enlarged family is connected, since touching small cells have centers in equal or neighboring large cells. If \(k\) centers were discarded, the new size \(s'\) satisfies
\[
            s'\le s+k\le (1+\delta^{-1})k.
\]
The set still touches both endpoint sets. It can be rooted at a cell containing some \(a\in A_*\) and then \(s'\ge d_\infty(a,C_*)/(C_2 W)\). For fixed root and \(s'\) there are at most \(C_3^{s'}\) choices of the connected set and at most
\(\binom{\lceil C_4 W^4 s'\rceil}{k}\le(C_\delta W^4)^k\)
choices of these centers. The recorded candidate consists of the enlarged set and the \(k\) centers, with their fixed assignments. We only need a record of what was discarded, without encoding a unique possible history.

All recorded random centers of different operations or first-discard sets are disjoint. Thus by (43) the joint probability of the required random marks for a given such family is at most the product of \(e^{-H^{2-o(1)} k}\) for its members. Multiply by \(e^k\) per member for the exponential moment. The sum of the resulting bounds over candidates of the first kind is \(O(1)\) per seam cell. For candidates of the second kind it is at most \(C_5 e^{-c_0 d_\infty(a,C_*)/W}\) per root site, by the preceding counts, \(k\ge s'/(1+\delta^{-1})\) and \(\log W=H^{o(1)}\). To sum over unordered families of distinct candidates, use the exponential of the sum of the individual bounds, dropping disjointness after applying (43). This covers every realized family at least once. Including the deterministic cost proves (100). All constants here may be fixed once \(\delta\) is fixed.

### 17.2. Log increments at the remaining components

**PROVED.** For any of the four fields \(Q\), let \(Z_Q(X)=g(Q^X)\) as in (44). Write \(I_0\) for the retained components. By (41) and §9.3,
\[
            |\log g(Q)-\log Z_Q(I_0)|\le b_m^{O(1)} K_{\rm del}.
\]
We compare \(\log Z_Q(I_0)\) by starting at \(\log Z_Q(\varnothing)=0\) and adding the retained components in the same order for all four fields. A term is
\[
             u_Q(i,J)=\log Z_Q(J\cup\{i\})-\log Z_Q(J),
              \qquad i\notin J,\quad J\cup\{i\}\subset I_0.
\]
Choose a small cell center \(z\) of \(i\), and write
\(r_z=\max(d_\infty(z,A_*),d_\infty(z,C_*))\).
If the maximum is the distance to \(A_*\), pair \(U,U'\) and \(V,V'\). Otherwise pair \(U,V'\) and \(V,U'\). The fields in each pair agree except possibly on links of the **farther** set, denoted by \(E\) with endpoints \(E_*\). For paired fields \(Q,\widetilde Q\) we claim
\[
       |u_Q(i,J)-u_{\widetilde Q}(i,J)|
                          \le C_6 e^{-c_6 r_z/W}.                  \tag{101}
\]

Use the two decorated partition expansions of §9.4 on \(J\cup\{i\}\) and \(J\) for \(Z_Q(J\cup\{i\})Z_{\widetilde Q}(J)\). Join blocks through common vertices as in §9.5. The component containing \(i\) now has \(i\) in just the first color. If its read neighborhoods avoid \(E_*\), exchange its two colors, including the decorations. This gives exactly the corresponding contributions to \(Z_Q(J)Z_{\widetilde Q}(J\cup\{i\})\). Indeed the local repairs agree at all reads with the chosen margins, and all inventory and attachment tests there agree. The other components do not use this vertex. The exchange is its own inverse between the two products. One can define the read neighborhoods using the geometric \(O(M)\) enlargements in §9.4, independent of the values and including the cells of the vertices in the component. This takes account of the original marked pattern also where components were discarded.

Only a **single** connected component needs estimating, the one containing \(i\) and reaching \(E_*\). For a fixed such decorated component on \(X\ni i\), the remaining sums are exactly \(Z_Q((J\cup\{i\})\setminus X)\) and \(Z_{\widetilde Q}(J\setminus X)\). Relative to the original product their cost is at most \(\exp(b_m^{O(1)}k_X)\) by (41) and the repair. By (46) in the two colors, just as in (49), the bound after summing the absolute weights on \(X\) is
\(\exp(L_m k_X-\zeta n_X)\)
including that cost, where \(n_X\) is the minimum total label cover number for the required geometry. Use the same estimate for the product with \(i\) in the other color. This is an expansion on subsets of the original components. In particular a discarded component is never counted in \(k_X\) or as a vertex of a connecting path.


The network in (47) reaches \(z\) and \(E_*\), and its length is \(O(M k_X+B n_X)\), using \(B\) as cover radius. From \(z\) append a path to the **nearer** endpoint set. Its length is at most \(r_z\), already bounded by the network length up to a fixed factor. Thus the large-cell count as in §9.5 gives a connected set containing the assigned centers in \(X\), a root at \(z\), and touching both endpoint sets, of size \(s\) with
\[
       r_z/(C_7 W)\le s\le C_8(1+(M k_X+B n_X)/W).
\]
By §17.1, \(1\le k_X<\delta s\). Choose \(\delta\) so that \(1/\delta>2C_8\), and \(W\) as in §9.5. Then \(n_X\ge c_7 W s/B\). There are at most \(C_9^s\) choices of the large-cell set rooted at \(z\), and at most \(2^s\) choices of \(X\) for each since we only use **retained** centers. Consequently the relative cost of the uncanceled terms is at most
\[
             \sum_{s\ge \max(1,r_z/(C_7W))}
                    (2 C_9)^s\exp\{(L_m-\zeta c_7 W/B)s\}.
\]
For sufficiently late levels this is \(<1/4\) and bounded by \(C e^{-c r_z/W}\). Both products are positive. The same elementary log comparison as in (72) proves (101).

There is at most one charge per small cell center. The sum of \(e^{-c r_z/W}\) over these centers is at most \(C(1+W)^4 b_{\rm cut}(c'/W)\): use a closest \(a\in A_*\), note that \(d_\infty(a,C_*)\le2r_z\) and \(d_\infty(z,a)\le r_z\), and sum a remaining exponential in \(d_\infty(z,a)\). Thus the deterministic terms and the gas together give
\[
             |L|\le b_m^{O(1)}
                 \{K_{\rm del}+b_{\rm cut}(c'/W)\},
\]
decreasing \(c'\) if needed to include (40). Taking \(p\) small enough and using (100) proves (99). This proof controls the log by telescoping **actual positive gas values**, including in the presence of a macroscopically long interface.

### 17.3. Information consequences

**PROVED.** Let \(\widehat\mu\) be obtained from \(\mu\) by keeping \(D\) and drawing \(A,C\) independently given \(D\), each with its true conditional law. Then
\[
 \max\left\{
       \int (d\mu/d\widehat\mu)^{1+p}d\widehat\mu,\
       \int (d\widehat\mu/d\mu)^{1+p}d\mu
     \right\}\le e^{C b_{\rm cut}(\alpha)},\qquad
     I_\mu(A;C\mid D)\le (C/p)b_{\rm cut}(\alpha).                 \tag{102}
\]
For this use the pair of conditionally independent copies given \(D\). The likelihood ratio with its exchanged law is \(e^L\), and the exchange is an involution. Projecting to one copy gives the two laws in (102). Projection cannot increase either power integral, by applying conditional Jensen to the likelihood ratio. The information bound follows by taking logs and Jensen under \(\mu\). This also bounds the reverse relative entropy. In particular if \(A\) is a box of side \(O_m(P)\) at the fixed mesh, summing the exponential in layers from its boundary gives \(I_\mu(A;A^c)\le C_m P^3\). Use this bound on each summand of (88) via the chain rule. Hence
\[
       \boxed{\quad
          0\le n^4[h(n)-h(\mathbf L)]
                    \le \Psi_m(P,N)+C_m e^{-c_m P}
                    \le C'_m P^3\qquad (L_i\ge n).
           \quad}                                                  \tag{103}
\]
In (96) the logarithm of the uniform bound can accordingly be taken of order \(C_m P L_y L_z\). Equation (103) still allows a nonvanishing order-one excess pressure per cube.


## 18. Bootstrapping an ordinary dependence estimate on cubes only

**PROVED (conditional implications, SU(2), with S).** This section uses **ordinary** dependence, measured by
\[
     \epsilon_m(P,N)
          =d_{\rm TV}(q_{P,N},q_{P,N}^{(1)}\otimes q_{P,N}^{(2)}).
\]
It costs information that could be invisible in the shift test. Suppose the bare coupling is common to all periods at a given cutoff, as for the literal \(b_N\). Write \(\bar\epsilon_m(P)=\limsup_N\epsilon_m(P,N)\). The following are alternative sufficient tests for the target. The observation level used in a test is sufficiently late and fixed. The conclusion holds for **every** fixed level, by §7.

1. It suffices to have \(\bar\epsilon_m(P)=o(P^{-12})\) on an unbounded sequence of represented cubes. More precisely, one sufficiently large period with \(\bar\epsilon_m(P)\le c P^{-12}\) suffices for a suitable fixed \(c>0\).
2. On a dyadic sequence of represented cubes \(P_j=2^jP_0\), it suffices to have \(\bar\epsilon_m(P_j)=o(P_j^{-9})\).
3. If every sufficiently large multiple of four is represented, it suffices to have \(\bar\epsilon_m(P)=o(P^{-6})\) on those multiples.

In particular the last test does not ask for a smallness check on rectangles, or for a prescribed number of exact digits of an unnormalized partition function. The little-oh hypotheses are **unproved**. These implications are for joint TV with the full product in the displayed definition. I have no argument replacing that comparison in the proofs here by just the shift comparison.

### 18.1. A one-sided pressure decrement

**PROVED.** Fix the bare coupling and write
\[
      D(q_0,t)=t^4\{h(q_0,t,t,t)-h(t)\},\qquad 2<q_0<t
\]
for integer sides, with \(q_0\) unrelated to the slab law. Then for every rectangle with all \(L_i\ge t\),
\[
 \boxed{\quad
    t^4[h(t)-h(\mathbf L)]
      \le D(q_0,t)\left\{\prod_{i=1}^4
                   \frac{1-q_0/L_i}{1-q_0/t}-1\right\}.
       \quad}                                                       \tag{104}
\]
This is a consequence of convexity in the *reciprocal* side length. Indeed with other sides fixed the function \(v\mapsto v\log Z(1/v)\), \(0<v<1/2\), is convex, since its derivative is \(\mathcal H(1/v)\), nondecreasing by §7.1. Divide by the fixed transverse volume. When increasing one side from \(t\) to \(L_i>t\), the drop in \(h\) is bounded by \((1/t-1/L_i)/(1/q_0-1/t)\) times the drop from \(q_0\) to \(t\) with the same transverse dimensions. But the value at \(q_0\) is at most \(h(q_0,t,t,t)\) by monotonicity and symmetry. Thus the difference between this common ceiling and the current pressure is multiplied by at most \((1-q_0/L_i)/(1-q_0/t)\). Apply successively to the four axes, starting at difference \(D(q_0,t)/t^4\), to obtain (104).

**PROVED (converting a slice observation).** On the \(t\)-cube at even \(t\) put \(M(s)=\sum_{i>0}(\lambda_i/\lambda_0)^s\) for the transfer with transverse side \(t\), indexing the leading eigenvalue by zero. Let \(\epsilon\) be the TV between the joint law of the two bare spatial slices at times \(0,t/2\) and the product of their marginals. Then
\[
            M(t)\le (1-\epsilon)^{-2}-1 .                          \tag{105}
\]
Indeed the kernel \(K\) of §14 (with \(t\) for \(n\)) is the square root of the nonnegative density of this joint law relative to the product. The integral of \(K\) under the product is at least \(1-\epsilon\), by \(\sqrt{x}\ge\min(x,1)\). This integral is at most the operator norm \(1/\sqrt{1+M(t)}\) since it tests the unit constant. For \(t=P d_N\) with a represented cube,
\[
                  \epsilon\le \epsilon_m(P,N)+C_m e^{-c_mP}.        \tag{106}
\]
Use the two separate conditional channels of (75) from the observations to the bare intervals, then project onto the spatial slices. Their true one-sided marginals are exact by disintegration. The comparison to the product therefore costs only the joint approximation error.

### 18.2. Moving a short distance backwards in transfer time

**PROVED.** Suppose \(M(t)\le u\le 1/2\), \(u>0\), and \(D(t/2,t)\le A\). For
\[
                             W=1+A+\log(1/u)
\]
and \(t\) large enough relative to \(W\), there is an integer \(q_0<t\) with
\[
       \frac{1}{8W}\le 1-q_0/t\le\frac1{4W},
                 \qquad D(q_0,t)\le 2e u .
\]
In fact
\[
       \log(1+M(t/2))=\tfrac12 D(t/2,t)+\tfrac12\log(1+M(t)).
\]
This follows by cancellation of \(\log\lambda_0\). Take any integer in the indicated range and use Hölder on the nonnegative excited sum between times \(t\) and \(t/2\), with exponent of the latter \(\theta=2(1-q_0/t)\). It gives
\[
 M(q_0)\le u^{1-\theta}
         \exp\big(\tfrac{\theta}{2}(A+\log(1+u))\big)\le e u.
\]
Finally \(D(q_0,t)=(t/q_0)\log(1+M(q_0))-\log(1+M(t))\). Combining with (104), for \(t\le L\le2t\) we obtain
\[
           t^4[h(t)-h(L)]\le
             C u\, W\,\frac{L-t}{t}
                    \left(1+ W\,\frac{L-t}{t}\right)^3 .           \tag{107}
\]
Use \((1+x)^4-1\le 4x(1+x)^3\) for \(x\ge0\), absorbing numerical factors. The numerical constant here is independent of coupling and sizes.

Under common coupling, fix one sufficiently large represented \(P_0\). The pressure at time \(P_0d_N\) with transverse side \(t=P d_N\), \(P\ge 2P_0\), exceeds \(h(t)\) by at most \(C_m P_0^3/(P_0d_N)^4\) by (103) and monotonicity. Multiplying by \((P_0d_N)t^3\) and canceling the largest eigenvalue yields
\[
       \log(1+M(P_0d_N))
                  \le C_m P^3+(P_0/P)\log(1+M(t)).
\]
Hence for \(M(t)\le1/2\), \(D(t/2,t)\le C'_m P^3\). Here the representation for \(P_0\) was used to **look backwards** in time at a different transverse size. No matching of its other parameters with those at \(P\) is required. Applying (107) with \(L=2t,\ u=c'P^{-12}\) shows \(\limsup_N x(Pd_N)\le C''_m c'\) for large \(P\) (large enough also in terms of \(c'\)). The lattice condition on \(t/W\) holds as \(N\to\infty\) for this fixed \(P\). Choose \(c'\) so the bound meets (31), then \(c\) in test 1 small enough that (105)–(106) give this bound on \(M(t)\) eventually in \(N\). This proves test 1 via (32).


### 18.3. Using more than one period

**PROVED.** For tests 2 and 3 write
\[
                 X(P)=\limsup_N x(P d_N).
\]
Use dyadic \(P\) in both proofs, with \(P/2\) also available once \(P\) is sufficiently large. We have \(X(P)\le C_m P^3\) by (103). In \([P,2P]\) use a grid with step \(G=P\) for test 2 or \(G=4\) for test 3. At a left endpoint \(R\) put \(t=R d_N\). Then
\[
    D(t/2,t)\le t^4[h(Pd_N/2)-h(2Pd_N)]
                    \le 16x(Pd_N/2)+x(Pd_N).
\]
Every pressure here uses the **same** coupling. Thus the hypotheses for (107) hold eventually in \(N\) throughout this finite grid with
\[
       A=1+16 X(P/2)+X(P),\qquad
       u=\varepsilon P^{-b'},\qquad b'=9\text{ or }6
\]
respectively, for any fixed \(\varepsilon>0\) and all sufficiently large \(P\), by (105)–(106) and the little-oh hypothesis. Sum (107) over the grid, using \(L=(R+G)d_N\), \(L/t-1\le G/P\), and multiplying by \((2P/R)^4\) to telescope. Taking the limsup gives
\[
            X(P)\le C u\, W(1+WG/P)^3,\qquad
            W=1+A+\log(1/u).
\]
Here \(W\le C_m'P^3\) at large \(P\), with \(C_m'\) independent of the fixed \(\varepsilon\). If \(A<1+\log(1/u)\), the right side tends to zero using \(W=O_\varepsilon(\log P)\). Otherwise \(W\le 2A\), and bounding the last cubic factor by \(C_m''P^{b'}\) gives
\[
           X(P)\le C_m''' \varepsilon(1+16X(P/2)+X(P)).
\]
Together the two cases imply \(\limsup_{j\to\infty}X(2^j P_0)=0\): for each sufficiently small fixed \(\varepsilon\) absorb the \(X(P)\) term and iterate a recursion with coefficient below \(1/2\), constant term \(O_m(\varepsilon)\) and an error tending to zero, then let \(\varepsilon\downarrow0\). This proves tests 2 and 3 by (32).

The role of the hypotheses in this improvement is specific. The argument uses all excited eigenvalues in (105); a large unshifted zero-momentum sector would be charged there. Also, in the period-dependent bare-coupling interpretation the interpolation inequalities (104)–(107) still hold at fixed coupling, but the data for another period need not supply the \(A\) used here.


## 19. Local reverse estimates on rectangles without represented histories there

**PROVED (SU(2), with S).** We record a way of using the local estimates at the **same bare coupling**, even on larger rectangles. This does not replace the backward extrapolation input of §18. It gives area bounds for log moments of the transfer spectrum in a neighborhood where the pressure drop is bounded, and cutoff-uniform bounds at every fixed enlargement considered below.

Freeze the coupling and kernels of a represented \(P\)-cube as before. Let the larger torus have physical sides \(L_i\ge P\), with \(L_i d_m\) integers for the fixed base mesh at which we stop the tower. Thus all the required blocking grids fit. Write \(\mathbf n=(L_i d_N)_i,\ n=Pd_N\) and
\[
              Y=n^4[h(n)-h(\mathbf n)]\ge0 .
\]
We use either \(P\le L_i\le 2P\) for all \(i\), or arbitrary positive integer multiples of \(P\). In either case the following estimate holds. For data of the tower (including tags) localized, **with all their bare input cones**, to a box of side \(P/4\) in physical units, let \(0\le f\le1\) be any measurable function of these data. Use the identical local box, grid alignment and function in the matching cube. With \(\nu\) for the rectangle, \(\mu\) for that cube,
\[
             \mathbb E_\nu f\le e^{C Y}(\mathbb E_\mu f)^{1/16}.   \tag{108}
\]
One may include bare variables. To verify the statement for the kernels where only the fixed box is concerned, all the input patches fit in the original cube. The branches, local probabilities and bounded group densities there define precisely the same conditional rule on the rectangle. The same observation applies to all local factors of the tower density. In using (108) we avoid imposing any symmetry requirement on the auxiliary tag names.

First lift \(f\) by conditional expectation to a bare function supported in the box. For the bounded-ratio rectangles increase one direction at a time, from \(n\) to \(l\) in bare units. The Hilbert–Schmidt estimate of (81), valid also for functions in \([0,1]\), costs the square root of the previous expectation times
\[
                \frac{\sqrt{Z_n Z_{2l-n}}}{Z_l}
         \le \exp\{\tfrac12 n A[h(n,\mathrm{transverse})-
                                       h(l,\mathrm{transverse})]\}
\]
by monotonicity, with \(A\) the current transverse volume. The exponent is \(\le C Y\). Use this four times, allowing equality of lengths.

For arbitrary multiples use the chessboard argument of (95) in all four axes, with half-period tiles, placing the function in the interior of one of them. The bare tile grid can use arbitrary integral origins. Disseminate by reflection, i.e. use the actual mirrored versions of this bare function. The reflection proof for occupied or vacant tiles in §9.2 applies without change to products of these functions: two successive reflections reproduce the translated orientation and all tile counts are even. The full numerator is at most the power \(q_0=\prod_i(L_i/P)\) of the matching-cube numerator by the layer trace bound used for (95), which does not need the inserted function to be an indicator. That cube numerator divided by the cube partition function is bounded by \(\mathbb E_\mu f\), by retaining the one original tile, since all inserted functions are \(\le1\). The full probability bound is taken to power \(1/(16q_0)\) for the one tile, giving (108) since the partition loss before that power is \(e^{q_0Y}\). The lifts on individual tiles need no joint coupling of auxiliary grids across reflections.

### 19.1. Conditioning in a small window

**PROVED.** Use a step \(j>m\), and a physical buffer \(a>0\), \(a<P/100\), with \(a d_j\) sufficiently large relative to the local read ranges in §15. Work in the tree variables of §12.1 for \(U_j\). Let \(X\) be one such variable. Given observations consisting of pins \(U_{j-1}\) on a region containing its \(a\)-neighborhood and any other subset of tree variables at \(j\), the mean conditional TV between the law of \(X\) and its law after further observations at distance \(>a\) is bounded by
\[
          e^{C Y}\sum_{k=j}^N C(P d_k)^4
                    \exp[-c a\,2^{-(k-j)}d_k/b_k^C].              \tag{109}
\]
Observations at distance \(>a\) may include further pins, tree variables, tags for the step down from \(j\), and higher variables and tags. We use margins with \(a\,2^{-(k-j)}d_k\) large enough compared with the ranges at level \(k\) throughout. Distances between positions of coordinates suffice after increasing the required range margins. The assertion concerns averaging over the actual rectangle observations, including those in the conditioning.

Here are the details, important because (108) for unconditioned laws does not directly transfer a conditional estimate. Take a box \(B\) of radius \(a/2\) about the variable in question. Let \(J\) be the specified tree observations inside \(B\). Take **all** level-\((j-1)\) pins in the \(a\)-neighborhood and \(J\) as the local information \(L\). Compare the following two probability kernels on \(X\):
 
* its conditional law on the **cube** given \(L\);
* the law computed by resampling all the level-\(j\) tree variables in \(B\) except \(J\), and all tags of the step down and higher links and tags in \(B\), holding all exterior variables and lower links fixed.

The second kernel is a function of \(L\) and just the local exterior data read by the touching factors, by the same cancellation as in §15.3. The support of those exterior reads is in a thin collar of \(B\); the \(a\)-neighborhood includes every required lower pin. In particular both kernels, evaluated on this local data, are **the same formulas** on either geometry. For the second kernel this follows directly from the exact joint density including tags. Null denominators cause no problem by the local absolute continuity in (108). The second kernel is the true conditional in either geometry given the indicated full data. No marginalized action on the larger torus has been assumed.

On the cube the mean TV of these two kernels is at most the sum in (109) without \(e^{CY}\), allowing changes of constants. Indeed, first add all level-\(j\) coordinates outside \(B\), and tags there for the step down, to \(L\). Use (66) with the refinements of §§13.1 and 15.1, with pins as in \(L\), frozen \(J\), and the terminal enlarged to the exterior of radius \(a/4\); the change in radius by fixed factors only changes constants. One can add the other pins as well. Then include the higher exterior observations via (84), enlarging the level-\(j\) revealed set to the exterior of radius \(a/3\) from the start and using a margin \(a/10\) in (84). The approximating kernel there depends on the revealed exterior, so conditional independence of \(X\) from those further observations given the revealed information would be exact for that approximation. Restoring the true kernel costs at most twice the stated mean TV error, as in (85). Dropping any extra inserted observations bounds the desired change by conditional Jensen. All lower levels below the pins give no extra dependence given all level-\((j-1)\) links. This proves the cube claim.

The TV of the two kernels as a function of their **local input** is in \([0,1]\), with all its finer input cones in a box of side \(P/4\), since the local ranges and (1)'s buffer construction in §1 are smaller than the margins here. Use (108), absorbing the sixteenth power into the constants and exponents by subadditivity of that power. On the rectangle the local first kernel is only a predictor, but the second is the full conditional. Both the requested conditionings lie between \(L\) and that full information. Their conditional laws are thus conditional averages of the second kernel, while both conditionings retain the first kernel as a measurable predictor. Jensen and the triangle inequality bound their mean difference by twice the error just transferred. This proves (109).


### 19.2. Spectrum on aligned enlargements

**PROVED.** In any one direction with side \(l=L_i d_N\) divisible by four and transverse physical volume \(A_{\rm ph}=\prod_{k\ne i} L_k\), write \(p_i'\) for its transfer weights at that length, indexing eigenvalues afresh. For each fixed \(s\ge1\) there are constants \(C_s,c_s'<\infty\), independent of \(P,N\) and the enlargements of the indicated types, such that
\[
        \left(\sum_i p_i'\log^s(1/p_i')\right)^{1/s}
                \le C_s A_{\rm ph}(1+Y)^{c_s'}.                   \tag{110}
\]
Omit zero probabilities. For aligned enlargements here one can choose the fixed base mesh sufficiently late for the following proof with a unit physical separation. In particular for \(Y\le 1\) the bound is just of area order, and (103) always makes the right side at most polynomial in \(P\) times the area.

Repeat §13.2 for the two groups of slices used in §14 with \(l\) in place of \(n\), using fixed unit separation as a lower bound and the same geometrically decreasing buffers. The number of required reads at \(j\) is now at most \(C A_{\rm ph}d_j^4\). The one-variable density ratio bound of §13.1 still applies. The incoming product noise and the comparisons for pins are local and use no selected history on the rectangle. To justify the tree gauge convention also on these rectangles, note that the actual frame and predictor maps on their individual input patches transform by their center gauge rotations. On the nonsmooth branches the candidate frames are path transports and the eligibility tests use the same scores or loop tests, so candidate probabilities are unchanged. A selected connector also transforms by its two endpoint rotations. These statements follow by multiplication of the transports in RG/Patch.lean lines 79–116, 123–179 and RG/Block.lean lines 16–74. The choices on the smooth branches were checked in §12.1. Thus the gauge variables at noncenters can be treated as in §13.1. Equivalently the one-variable ratio comparison just needs the bounded set of links changed in returning to raw coordinates, since each site rotation changes only incident links.

Use (109) for the mean TV in (78), decreasing the step buffer by a fixed factor. Here the coarser observation from the other group is a far pin observation, the other fine data are far tree variables and all the previous own data are in the allowed conditioning. For a fixed log-moment exponent \(p\) the norm increment at that step is bounded by
\[
         C_p A_{\rm ph} d_j^4(1+b_j^C)
                  \min\{1,\ C_p e^{C_p Y-c_p d_j^v}\}
\]
for some \(v>0\). Indeed the exponents at \(k\ge j\) are bounded below by a constant times \(2^{-(k-m)}d_k/b_k^C\) as in §13. The prefactor \(P^4\) in (109) needs care when \(Y\) is small and \(P\) is large. It can be **omitted** in this application. For the single \(X\) comparison at level \(j\) use §13.1. In (84) only the exterior data actually read by the local second kernel of §19.1 are needed. These lie in a box of bounded physical side about \(X\) at every level (the step buffers used here are bounded by one). Use just these exterior data and the \(a/10\)-enlargement of their region, again a box of bounded size or a subset of it. The retained observation count in (83) at step \(k\) is \(O(d_k^4)\) by the tested-read form of §15.1. The local kernel given this smaller exterior and the local information is the same by conditional averaging of the full resampling formula, since every input was retained. The extra level-\(j\) exterior needed to estimate it on the cube can still be arbitrarily large by the one-variable prefactor. This proves the claimed improvement of (109) for this use.

Sum the increments first over \(d_j^v\le C'_p(1+Y)\), using at most polynomial growth in \(1+Y\) by the geometric mesh ratios, then over the rest using exponential decay in \(d_j^v\) for \(C_p'\) sufficiently large. The base step is bounded by \(C_m A_{\rm ph}\) by the last noise or bare density ratio. This proves the rectangular version of (77) with the stated polynomial loss. The proof of (79) from (77) now works without change: use the resulting area times polynomial as the scale in (80) and in the integration, taking a sufficiently large fixed \(p\) for each \(s\). This proves (110). In particular these are estimates on the actual rectangular spectra even for coupling choices made only for the matching cube.

**Limitation.** Estimate (110) looks at larger tori. It does not supply (107) in a setting where there is no control on slightly smaller time periods at the same coupling. Also, the constants for the last mesh are fixed before taking limits. We have not assumed that a noncommensurate larger rectangular lattice admits a globally aligned tower.


## 20. A sufficient variance test allowing a growing relaxation time

**PROVED (conditional implication, SU(2), with S, common bare coupling).** There is an alternative to the entropy input (54). It suffices to control a **conditional variance** by one-link conditional variances, allowing a loss almost quadratic in the side. Pins are needed, but only in a narrow part of **one** slab. We first prove a locality statement for the actual fixed-mesh measures, then a polynomial estimate for which the square-root improvement in the relaxation time is useful.

Fix \(m\) sufficiently late. Let \(A\) be the full spatial band about time zero of physical half-width \((\log P)^2\), using level-\(m\) bases. Let \(C\) be the opposite such band. Order the links of \(A\) in any way and take \(J\) to run through the proper prefixes of the order including the empty prefix. For the full level-\(m\) measure \(\mu\), use the following **unproved input** with \(a>15,\ \sigma>0\), and \(K\) fixed:
\[
 \boxed{\quad
 \mathbb E_\mu \operatorname{Var}_\mu(f\mid U_J)
       \le K P^{2-\sigma}\sum_{e\notin J}
                \mathbb E_\mu\operatorname{Var}_\mu(f\mid U_{\ne e})
                  + K P^{-a}\|f\|_\infty^2 .
 \quad}                                                            \tag{111}
\]
Here \(f\) is any bounded real function, possibly using the pins. The estimate is assumed on an unbounded list of represented \(P\), for every sufficiently large \(N\) for each \(P\). The order can be chosen separately in each system. One can also use \(a>12\) on a dyadic list, or \(a>9\) on all large multiples of four. Under these respective assumptions the proposed exponential bound follows. In particular a conditional Poincaré inequality with a loss \(O(P^{2-\sigma})\) off a set of pin values of probability \(O(P^{-a})\) for each prefix would suffice, by bounding the variance trivially on the exceptional values. The estimates on the right of (111) are averaged in the actual measure. This test does not require a lower bound on the entropy production.

### 20.1. A genuinely finite-range approximation

**PROVED without (111).** For each \(D_1>0\) and each large \(P\), there is a probability \(\widehat\mu\) on the level-\(m\) configurations with
\[
 d_{\rm TV}(\mu,\widehat\mu)\le P^{-D_1},
 \qquad
 d\widehat\mu/d{\rm Haar}\ \text{a product of nonnegative local factors
 of diameter at most } C_{m,D_1}\log P .                          \tag{112}
\]
Some factors are indicators. The hats in this section have no relation to §17.3. In particular we are not just truncating the signed gas and assuming the result is positive. The bare case is immediate. Here are details for \(N>m\).

Use §9 and a single field, marking exceptional small cells as there. For a large integer \(R\) retain configurations such that each connected set of \(s\ge R\) large cells on the \(W\)-grid contains at most \(s\) marked small cell centers. We can implement a slightly stronger requirement with local indicators only: prescribe at most \(s\) centers for all connected sets with \(R\le s\le c_0 R\), where \(c_0\) exceeds the maximum degree plus two. Indeed a larger connected set can be partitioned into such connected sets. Use a rooted spanning tree and remove a deepest subtree with at least \(R\) vertices, whose children have smaller subtrees; it has at most \(1+\deg_{\max}(R-1)\) vertices. Repeat on the remaining tree. Attach any final smaller remainder to an adjacent removed piece. Thus the local requirements suffice. The chance of any failure is at most \(C_m P^4 e^{-c_m R}\) by (43) and the counting for (50). Take \(R\ll P d_m/W\). Each marked component has \(O(R)\) cells and diameter \(O(W R)\) on the retained event: if the assigned large cells number \(<R\), enlarge them to a connected set of size \(R\). Otherwise, for \(k\) small cells in the component their large cells are covered by a connected set of size \(\le C(1+Mk/W)\) by a spanning traversal, forcing \(k\le C(1+Mk/W)\) and hence a bounded \(k\) since \(W/M\) is large.

Fix a deterministic ordering of the small cells, using the earliest cell to identify and order each marked component. Write \(\log g\) as the sum of the increments \(u_U(i,J_i)\) of §17.2 for **all** components, with \(J_i\) the earlier ones and no deletions. Assign an increment to its identifying cell, and zero at other cells. Use a fixed local version of the repair algorithm. It can be taken measurable: the finitely many paths and roundings use deterministic tie rules, the omitted point in a sphere extension may be chosen from a countable dense list using a smaller fixed omission radius, and shortest arcs including antipodes may use the first available orthogonal coordinate projection in a tie. Coordinate charts and the remaining finite operations are Borel. By (41) each increment is bounded by \(b_m^{O(1)} k_i\).

For two retained configurations agreeing in the box of radius \(C_1 W R\) about a specified small cell, their assigned increments there differ by at most \(C_m e^{-c_m R}\) when \(C_1\) is sufficiently large. We verify the comparison in the case that the marked patterns outside the box do **not** agree. The identity and size of the component at the specified cell, if marked, agree by the diameter bound. For an identifying cell, pair the expansions on \(J_i\cup\{i\}\) in one field and on the preceding components \(\widetilde J_i\) in the other, and compare to the product with \(i\) added on the other side. Join blocks through vertices corresponding to identical geometric components present in both lists, keeping the other vertices separate. Any connected component of blocks containing \(i\) whose read neighborhoods stay in the inner half of the box uses common component geometry and the same activation order relative to \(i\). All components intersecting those neighborhoods are locally determined by the diameter estimate and the extra margin. In particular the repairs agree there. The color exchange just on this connected component cancels these terms as in (101). Vertices outside the inner region need not have a match in the two lists.

The uncanceled component has a network from the identifying cell to outside the inner half, of length at most \(C(Mk+B n')\) by (47), counting cells with both colors if needed, and \(n'\) the total cover number. This gives a connected large-cell set of size \(s\ge c C_1 R\) and \(s\le C(1+(Mk+B n')/W)\). Choose \(C_1\) to ensure \(s\ge R\). There are at most \(2s\) marked centers counted with colors there, so \(k\le 2s,\ n'\ge c W s/B\). For fixed such connected set there are at most \(2^{2s}\) possible colored vertex subsets. For a given subset use (46) twice on the two respective vertex lists. Removing the specified blocks leaves unrestricted sums on the two remainders, with ratio costs by (41), just as in (101); if both colors of a common vertex were present they are both removed when either lies in the specified connected component. Thus (49) and the connected-set count give total relative cost \(\le C_m e^{-c_m R}\), on both sides, and prove the assertion by log comparison. This argument only uses a shared pattern in the region of actual cancellation.

Approximate each assigned increment on the retained event by its conditional mean there given the box reads. The preceding oscillation bound applies almost surely to these conditional means by disintegration on the finite products. Extend by zero at undefined arguments, choosing bounded versions. For \(F\) truncate (40) at diameter \(C_1 W R\). The resulting log-density approximation on the retained event has total error at most \(C_m P^4 e^{-c_m R}\) almost everywhere, including both the increments and (40). The true density is positive, so Haar null sets on this event are covered by the same assertion. Exponentiate, multiply by the local indicators of the event and normalize. Choosing \(R\) a sufficiently large multiple of \(\log P\) proves (112), by the bound on the discarded probability and the two-sided multiplicative comparison on the retained event. In particular no mixing bound on the approximating law has been used to construct it.


### 20.2. A polynomial of a sweep of conditional expectations

**PROVED under (111).** Choose \(D_1\) arbitrarily large compared with \(a+10\) in (112). Then (111) holds for \(\widehat\mu\) with an enlarged \(K\), same exponents, since every mean conditional variance is an infimum of mean squared errors over functions of the conditioning variables bounded by \(\|f\|_\infty\). Changing the probability changes each such mean by at most \(4P^{-D_1}\|f\|_\infty^2\), and there are \(O_m(P^4)\) links. We may reduce \(\sigma\) to be in \((0,1)\). Work in real \(L^2(\widehat\mu)\).

Let \(P_e\) be the conditional expectation given all other links, for \(e\notin J\). It is an orthogonal projection with a version integrating only over that link, with a kernel depending just on links within the interaction range by (112). Indeed condition on the other links, using the product of factors incident to \(e\) when normalizable. Sites with no common factor have commuting projections, by factoring their joint conditional density. This holds also with the local indicators, since conditioning values of zero marginal probability may be omitted. Let \(d\ge1\) bound the interaction graph degree, so we may take \(d=O_{m,D_1}((\log P)^4)\). Color the free links with at most \(d+1\) colors by the greedy procedure, neighbors having distinct colors. Let \(B_0\) apply all these projections successively, one color after another, and set \(Q=B_0^*B_0\). Thus \(Q\) is a self-adjoint positive contraction, preserves all functions of \(U_J\), commutes with projection onto that subspace, and is a contraction also in sup norm.

For any \(v\) one has
\[
           \sum_{e\notin J}\|(1-P_e)B_0 v\|_2^2
                       \le d^2(\|v\|_2^2-\|B_0 v\|_2^2).           \tag{113}
\]
To see this, write \(v_j\) for successive vectors of the sweep and \(l_j=\|v_j-v_{j-1}\|_2\); then \(\sum l_j^2=\|v\|_2^2-\|B_0v\|_2^2\) by orthogonality. The error for \(e\) vanishes at its own step. It cannot increase at subsequent commuting steps, and increases by at most \(l_j\) at a noncommuting step by the triangle inequality. There are at most \(d\) such increases and each \(l_j\) occurs for at most \(d\) links, giving (113).

For a bounded \(f\) with zero mean given \(U_J\), apply the transferred (111) to \(B_0v\) and (113) with \(v=Q^k f\). The pin mean stays zero. Writing \(D=1+K P^{2-\sigma}d^2\), this gives
\[
       \|Q^{k+1} f\|_2^2
            \le (1-1/D)\|Q^k f\|_2^2
                        +(K P^{-a}/D)\|f\|_\infty^2 .
\]
Indeed \(\|Qv\|_2\le\|B_0v\|_2\). Hence the bound after \(k\) steps is \((e^{-k/D}+K P^{-a})\|f\|_\infty^2\). Take \(k=\lceil(a+1)D\log P\rceil\). In the spectral measure of \(Q\) at \(f\) the interval \([1-\gamma,1]\), \(\gamma=1/(4k)\), has mass at most \(C P^{-a}\|f\|_\infty^2\), since \((1-\gamma)^{2k}\ge1/2\). No claim of a true gap in the spectrum of this possibly constrained sweep is needed.

Write \(T_h\) for the Chebyshev polynomial with \(T_h(\cos\theta)=\cos(h\theta)\), defined by the cosine recurrence. Use
\[
      R_h(s)=
      \frac{T_h(2s/(1-\gamma)-1)}{T_h(2/(1-\gamma)-1)} .
\]
It has value one at \(1\), sup norm at most one on \([0,1]\), and sup norm at most \(2e^{-c h\sqrt{\gamma}}\) on \([0,1-\gamma]\). Indeed on \([1,\infty)\), \(T_h(\cosh u)=\cosh(hu)\) by the same recurrence, and the denominator uses \(u=\log((1+\sqrt\gamma)/(1-\sqrt\gamma))\ge2\sqrt\gamma\). Thus taking integer \(h=O_a(\sqrt{k}\log P)\) sufficiently large gives
\[
                 \|R_h(Q) f\|_2\le C P^{-a/2}\|f\|_\infty .        \tag{114}
\]
These are spectral-calculus inequalities for bounded self-adjoint operators, valid also with continuous spectrum.

Now suppose \(f\) is supported on \(A\), and let \(G\) be any square-integrable function of \(J,C\). For \(0\le s\le h\)
\[
                     \langle Q^s f,G\rangle=\langle f,G\rangle .
\]
In one color layer only the projections at links currently read by the evolving function need act, since all projections in the layer commute and the others fix that function. Their kernels enlarge its support by at most \(C_{m,D_1}\log P\). Over \(h\) applications of \(Q\) the enlargement is at most \(C_{m,D_1} h (d+1)\log P=o(P)\) in lattice sites, since \(h\le P^{1-\sigma/2}\) times a fixed power of \(\log P\) and a constant. Hence no active free link belongs to \(C\), and every active projection fixes \(G\). Moving it to the other side of the inner product proves the equality at each step. It follows that \(\langle R_h(Q)f,G\rangle=\langle f,G\rangle\), using \(R_h(1)=1\). Equations (113)–(114) are the reason the hypothesis can allow a power strictly below **two**. There is no error here multiplied by large coefficients of a polynomial in a nonlocal update operator.

For a bounded function \(f_0\) of the next single link \(X_i\) in \(A\) use \(f=f_0-\mathbb E_{\widehat\mu}[f_0\mid J]\). By testing against all \(G\) as above, (114) bounds the squared norm of the change of conditional expectation on adding \(C\) by \(C P^{-a}\|f_0\|_\infty^2\). This squared norm is a difference of mean conditional variances, before and after adding \(C\). Therefore transferring back by (112) gives
\[
 \mathbb E_\mu\left|
   \mathbb E_\mu[f_0(X_i)\mid J,C]-\mathbb E_\mu[f_0(X_i)\mid J]
     \right|^2
                \le C P^{-a}\|f_0\|_\infty^2 .                    \tag{115}
\]
Here and below conditioning on link sets denotes conditioning on their values.


### 20.3. From the variance bound to ordinary slice information

**PROVED under (111).** At \(N>m\), both conditional densities of \(X_i\) in (115) are mixtures of the last one-link noise densities of §6, with no conditioning on \(X_i\) itself. They have a common strictly positive lower bound depending only on \(m\). Each can be approximated uniformly to error \(P^{-a}\) by a polynomial in the real and imaginary matrix entries of its argument of degree \(l\le C_{m,a}\log P\), since the exponent in the noise is a bounded affine function of these entries. Taylor's series and the exponential remainder bound on a fixed bounded interval give this assertion also for all mixtures, with the uniform lower bound on the normalizer. For this argument it suffices to take \(N>m\) in the desired limsup.

Use an orthonormal basis \(e_j\) for this polynomial space in real \(L^2({\rm Haar})\). Its dimension \(D_0\) is at most a fixed power of \(1+l\) times a constant by counting monomials in a fixed number of entries. It is invariant under left translation (entrywise a real linear map). Thus \(\sum_j e_j(u)^2\) is constant, since translates of the basis are another orthonormal basis. Its integral is \(D_0\), so \(\|e_j\|_\infty^2\le D_0\). For the difference of the two conditional densities, integrating its square under Haar and then averaging over the true conditioning values costs at most
\[
                         C D_0^2 P^{-a}+4P^{-2a}.
\]
Indeed its polynomial projection coefficients are the differences in (115) with \(f_0=e_j\), and the projection error is bounded by the given uniform approximation. The relative entropy of the first conditional to the second is bounded by a constant times this squared distance, before averaging, by the positive lower bound and \(\log x\le x-1\). Summing in the chain rule gives
\[
                         I_\mu(A;C)\le C_m P^{3-a}(\log P)^{C'}    \tag{116}
\]
with constants also allowed to depend on the exponents in (111). The link count here is \(O_m(P^3(1+\log^2 P))\).

Finally use the proof of (75) from these two bands to the bare spatial slices. One may allocate physical margins \(\tfrac12(\log P)^2\,2^{-(j-m)}\) at steps \(j>m\), keeping only the central slice at the last step. The separation of the two groups and of their required reads is ensured as in §13. The errors are bounded by \(C_m P^4\exp[-c_m(\log P)^2]\) in total by the same mesh summation. The separate conditional channels retain the exact one-slice marginals. Thus the true bare pair is within that TV error of a joint law of information at most (116), by conditional Jensen under the separate channels. Write \(d_H^2(p,q)=\int(\sqrt{p}-\sqrt q)^2\) for densities with respect to a common measure. This is at most \(2d_{\rm TV}(p,q)\), and is at most the relative entropy of \(p\) to \(q\) by \(-\log x\ge1-x\) applied to \(\sqrt{q/p}\). The \(L^2\) triangle inequality therefore gives squared \(d_H\) from the bare joint to the product bounded by twice (116) plus four times the channel error. Its affinity, the integral of \(K\) in (105), is \(1-d_H^2/2\). Consequently the actual bare \(M(Pd_N)\) has limsup at most
\[
               C_m P^{3-a}(\log P)^{C'}
                          +C_m P^4 e^{-c_m(\log P)^2}.
\]
This is little-oh of \(P^{-12},P^{-9}\) or \(P^{-6}\) in the respective cases. The proofs in §18 after (106) use just these bounds on \(M\), and so give the claimed implication. The area estimate in (103) used there is independent of (111).

The missing step on this route is exactly (111), including the dependence on the pin set. Replacing the left side by an unconditioned variance and also adding the missing pinned-link terms on the right has not been justified as a substitute. In particular (112) alone does not preclude slow spatial modes.


## 21. Thermal energy fluctuations from tests with no pins

**PROVED (common bare coupling).** A different necessary estimate concerns only **products** of two bounded, unconditioned tests. Write
\[
     \alpha_m(P,N)=
       \sup_{|F|,|G|\le 1}|\operatorname{Cov}(F,G)|,
\]
where the real functions read the first and second requested slabs respectively. This is an ordinary covariance supremum; neither test may depend on the other slab. In this section use a sufficiently late fixed \(m\), S, and one sufficiently large fixed represented cube \(P_0\) at the same bare coupling for each \(N\). On the \(P\)-cube put
\[
 p_i=\lambda_i^n/Z_n,\qquad
 V_{\rm th}=\operatorname{Var}_{p}\big(\log(1/p_i)\big),
 \qquad n=P d_N ,
\]
with zero weights ignored. For some fixed constants \(C,c,k>0\) and all sufficiently large \(P\),
\[
    \boxed{\quad
     \limsup_N V_{\rm th}
       \le C P^k
          \big(\limsup_N\alpha_m(P,N)+e^{-cP}\big)^{1/3}.
        \quad}                                                     \tag{117}
\]
More precisely the inequality will hold before the limsup for each fixed \(P\) and all sufficiently large \(N\). The interpretation of \(V_{\rm th}\) is the variance of transfer energies in units of inverse time period. Small variance can leave near degeneracy. We will also give a gap criterion using (117).

The mechanism is to differentiate the lengths of two disjoint time intervals in the **bare** transfer. This gives test functions for \(V_{\rm th}\). They need truncation. We control that truncation by real-time-length positivity together with complex interpolation, so the bound costs a polynomial in \(P\) even though a direct Hilbert–Schmidt estimate would cost an exponential of order \(P^3\).

### 21.1. Interpolating short interval kernels

**PROVED.** Set \(B=T/\lambda_0,\ Z=\operatorname{Tr}B^n\), and write \(a=2\lfloor n/32\rfloor\). The two intervals of length \(a\) centered at times zero and \(n/2\) are inside the bare slabs used in the proof of (76). Denote by \(g=n/2-a\) the gap. Consider the kernel-valued function
\[
           K_z=B^{a+n z},\qquad D=K'_0,\qquad K=K_0 .
\]
Use positive eigenvalues with their real logarithms for complex powers and the value zero on the kernel. In particular \(K\) is strictly positive pointwise. For \(|z|\le c_0\) with a fixed sufficiently small \(c_0>0\), this is holomorphic in Hilbert–Schmidt norm on a neighborhood, with
\[
                   \sup_{|z|\le c_0}\|K_z\|_{\rm HS}\le e^{B_0},
                     \qquad B_0=C_0 P^3\ge1 .                     \tag{118}
\]
Indeed \(\|K_z\|_{\rm HS}^2=\operatorname{Tr}B^{2(a+n\Re z)}\). For large \(P\) every such exponent exceeds \(P_0d_N\) by a fixed fraction of \(n\). And
\[
                 \log\operatorname{Tr}B^{P_0d_N}
                                \le C_m P^3.
\]
To see this, take transverse side \(n\), compare pressure at time \(P_0d_N\) to infinite time, and use monotonicity and (103) at \(P_0\), just as in (96). The limiting log partition per unit time is \(\log\lambda_0\). This also gives (118) for the gap kernels \(B^g\), for \(B^{n-a+n v}\) when \(|v|\le c_0\), and a bound \(e^{B_0}\) on \(\|D\|_{\rm HS}\) on enlarging \(C_0\). The convergent squared spectral sums with a margin of exponents justify holomorphy by finite spectral truncation. In fact this proof only needs the fractional trace bound in (118) at a smaller fixed time fraction of the \(P\)-cube.

We give elementary interpolation details. Choose \(r=c_0/(10(1+B_0))\), and consider nodes \(u\) in \([-r,r]\) with \(nu\) integral. There exist finitely many such nodes \(u_j\) and scalar polynomials \(l_j\), so that for \(z\in[-r,r]\)
\[
 \begin{split}
    K_z&=\sum_j l_j(z)K_{u_j}+E_z,\\
    \sup_{|z|\le r}\sum_j |l_j^{(i)}(z)|&\le C(1+B_0)^{C},\\
    \sup_{|z|\le r}\|E_z^{(i)}\|_{\rm HS}&\le e^{-10B_0},
                   \qquad 0\le i\le 2 ,                           \tag{119}
 \end{split}
\]
where the suprema here are on the real interval. For the proof take degree \(d=\lceil C_1(1+B_0)\rceil\) for large enough \(C_1\). On the rescaled interval \([-1,1]\), take the \(d+1\) zeros of \(T_{d+1}\), i.e. cosines of angles \((j+1/2)\pi/(d+1)\) for \(0\le j\le d\), and then perturb to the nearest available nodes after scaling back. Before perturbation the Lagrange basis at a root \(v\) is
\[
                   \frac{T_{d+1}(x)}{(x-v) T_{d+1}'(v)} .
\]
Its derivatives through order two are bounded by a polynomial in \(d\). Indeed \(|T_{d+1}'(v)|\ge d+1\); use the integral of \(T_{d+1}'\) along the segment from \(v\) to \(x\) for the divided difference. The derivatives of each \(T_j\) through order three are polynomially bounded: \(T_j'(\cos\theta)=j\sin(j\theta)/\sin\theta\), the sine ratio being a sum of \(j\) complex exponentials of frequencies of magnitude \(<j\) by the geometric series, hence also a sum of cosines. Apply this derivative identity successively in the cosine polynomial basis. Rescaling costs \(r^{-i}\) for derivative \(i\). For fixed \(P\) and all sufficiently large \(N\), the perturbed nodes remain distinct and the polynomial bounds hold with twice the constants, by continuity of the finite basis coefficients. Finally the degree-\(d\) Taylor approximation on \([-r,r]\) has errors through order two bounded by \(C e^{B_0}(1+d)^2 10^{-d}\) by Cauchy's coefficient bound on the disk of radius \(c_0\), since \(r/c_0\le1/10\). The interpolation is exact on that approximation. Applying the basis bounds to its nodal errors proves (119), choosing \(C_1\) large. In particular this proof of (119) only uses the discreteness of the bare positive **integer** powers at the chosen nodes.

For a node \(v\) (also allowing zero) write \(W_v=B^{n-a+n v}\). All kernels \(K_{u_j}, W_v\) are pointwise nonnegative. We have
\[
       \int K_{u_j}(x,y) W_v(x,y)\,dx\,dy
           =\operatorname{Tr}B^{n(1+u_j+v)}
                        \le C Z .                                 \tag{120}
\]
For a decrease of the exponent by at most \(2nr\), use log convexity of the trace sum between \(P_0d_N\) and \(n\), with the logarithm at the former bounded by \(B_0\) and at the latter nonnegative. For an increase use monotonicity. Thus the factor is at most \(e^{C r B_0}\). From (118)–(120), also using Cauchy–Schwarz on the residual, we get
\[
       Z^{-1}\int |K_z^{(i)}(x,y)|\,W_v(x,y)\,dx\,dy
                               \le C P^k \quad (0\le i\le2)        \tag{121}
\]
on the real interval, for some fixed exponent \(k\). Exponents denoted by \(k\) in these polynomial bounds can be enlarged.


### 21.2. A score on two short intervals

**PROVED.** Use as an endpoint test the real function \(H(x,y)=D(x,y)/K(x,y)\), choosing measurable kernel versions. For \(M\ge4/r\) and \(n\) sufficiently large compared with \(M\), the following tail estimate holds for every \(W_v\) above:
\[
            Z^{-1}\int_{\{|H|>M\}} |D| W_v\le C P^k/M .             \tag{122}
\]
Indeed take \(u\) with \(nu\) integral and \(2/M\le u\le3/M\). On the part of the event with positive \(D\) use \(K_{-u}\ge0\), and with negative \(D\) use \(K_u\ge0\). By Taylor expansion,
\[
        u|D|\ \le\ K+|K_{\pm u}-K\mp u D| .
\]
The first term on the right is at most \(u|D|/2\) there. Integrate using (121) for the integral Taylor remainder in the weighted \(L^1\) norm, at cost \(C P^k u^2\). This proves (122); no pointwise complex-time positivity is required.

Denote by \(H_1,H_2\) this endpoint test for the two intervals. Gluing the gaps as in §2 gives
\[
 \mathbb E H_1=Z^{-1}\operatorname{Tr}(n\log B)B^n,\quad
 \mathbb E H_1H_2=Z^{-1}\operatorname{Tr}(n\log B)^2 B^n,\quad
                   \operatorname{Cov}(H_1,H_2)=V_{\rm th}.         \tag{123}
\]
The trace expressions mean sums over the positive spectrum. The same mean holds for \(H_2\); a common additive constant in the energy does not affect the variance. The kernel products are absolutely integrable by Hilbert–Schmidt bounds with entrywise absolute values.

Replacing \(H_1,H_2\) by their truncations to zero on \(\{|H_i|>M\}\) costs at most \(C P^k/M+C e^{-B_0}\) in (123). The means follow from (121)–(122). For the product, in the error where \(H_1\) is large use the kernel \(|D|1_{\{|H|>M\}}\) in the first interval and \(|D|\) in the second. By (119), the latter is bounded by \(\sum_j |l_j'(0)| K_{u_j}+|E_0'|\). For each node, integrating both gaps and the second kernel gives exactly \(W_{u_j}\) against the first kernel. Use (122) and the polynomial coefficient bound. The error with \(|E_0'|\) is bounded by the product of the four Hilbert–Schmidt norms divided by \(Z\ge1\), at most \(e^{-7B_0}\) by (118)–(119). The other error is identical with the intervals exchanged. In particular no independence between the two large-test events was used.

By the two separate channels of (75) the covariance supremum for bare tests of these intervals is at most \(\alpha_m(P,N)+C e^{-cP}\). Indeed the approximating law has the same two marginals and the conditional means of the bounded tests are separate bounded functions on the observed slabs. It follows that
\[
      V_{\rm th}
        \le M^2(\alpha_m(P,N)+C e^{-cP})
                       + C P^k/M+C e^{-B_0} .
\]
Choose \(M=(4/r)(\alpha_m(P,N)+e^{-cP})^{-1/3}\) with a fixed harmless additional factor if needed. This is bounded in terms of \(P\) alone, so the preceding restrictions on \(n\) hold eventually at that \(P\). This proves (117).

**PROVED (a limitation).** As a statement about probability lists, small \(V_{\rm th}\) need not imply small \(M(n)=1/\max_i p_i-1\) in the notation of §18. The uniform distribution on \(k\) indices has zero variance and \(M(n)=k-1\); strict inequality of the leading weight can be arranged by an arbitrarily small perturbation. This observation does not implement any such list as a Wilson spectrum. The projection of a large nearly equal group of weights onto the shift-odd sector is also not determined by \(V_{\rm th}\).


## 22. From ordinary product tests to a trace bound by moving six slices

**PROVED (common bare coupling, SU(2), with S).** We can dispense with pinning altogether in a sufficient criterion. The geometry of the tests matters. At a sufficiently late fixed mesh \(m\), let \(\eta_m(P,N)\) be the supremum of \(|\operatorname{Cov}(F,G)|\), \(|F|,|G|\le1\) real, with the following supports. One function can read up to **two** full spatial bands and the other up to **four**. Each band has temporal half-width \(P/512\). Require the time centers of all bands to be pairwise separated on the time circle by at least \(P/32\). Centers may be on the physical circle, observing links by their bases. We will only need some placements of two against two, and two against four.

For any fixed \(\xi>0\), the proposed exponential conclusion follows from **any one** of the following unproved inputs on \(\bar\eta_m(P)=\limsup_N\eta_m(P,N)\):
\[
 \begin{array}{ll}
   \bar\eta_m(P)=O(P^{-36-\xi}) &\text{on an unbounded represented list},\\
   \bar\eta_m(P)=O(P^{-30-\xi}) &\text{on a represented dyadic sequence},\\
   \bar\eta_m(P)=O(P^{-24-\xi}) &\text{on all sufficiently large multiples of four, represented}.
 \end{array}                                                       \tag{124}
\]
In particular the conditional implication does not require either a bound on an exponentially large sum of product tests or control in every pin background. It is **ordinary** covariance, not just the shift-odd part. An unconditional variance criterion follows in §22.5.

There are two ideas. First, a score supported on **two endpoints** inside an empty interval differentiates its length. Small product correlations with this score imply that the joint distribution of other slices hardly changes when they move. Second, arrange six slices on the circle. A pair of slices can separate two other pairs. The exact conditional independence in that arrangement, and near constancy of the entropies as slices move, force conditional independence estimates for **all** the arrangements needed below. This avoids trying to estimate the number of nearly equal thermal weights in (117).

### 22.1. A sharper score bound

**PROVED.** Keep \(K_z,D,K,W_0,H,Z,B_0\) of §21. For large enough \(N\) at each fixed \(P\) we have
\[
    Z^{-1}\int_{\{|H|>M\}} |D| W_0
          \le C [P^3\log(2+P)]^2/M                                \tag{125}
\]
when \(M\ge C'P^3\log(2+P)\) and \(n\ge 2M\), enlarging constants if needed. Here the transfer axes have lengths \(n\), the interval length is \(a=2\lfloor n/32\rfloor\), and the fractional trace input follows as in §21.1. To prove the more precise power, test
\[
              f(z)= Z^{-1}\int J(x,y) K_z(x,y) W_0(x,y)\,dx\,dy
\]
against any \(|J|\le1\). For a fixed small disk about zero, \(\log|f|\le C B_0\) by (118); at its real grid points with \(nz\) integral, \(\log|f(z)|\le C B_0|z|\) by the proof of (120). On a smaller fixed real interval we have \(\log |f(x)|\le 1+C B_0|x|\) for all sufficiently large \(n\) at each \(P\), uniformly in \(J\). Indeed the Cauchy derivative bound from the disk is \(C e^{C B_0}\), so interpolation from the nearest grid point costs an arbitrarily small absolute error in \(f\) in that order of limits.

We give the analytic detail converting this into a derivative bound. Scale a smaller fixed upper half-disk to radius one, absorbing constants into \(C\). In it \(\log|f(x+iy)|\) is majorized by
\[
     1+C B_0\left\{
       \frac1\pi\int_{\mathbb R}\frac{y\min(|u|,1)}
                                      {(x-u)^2+y^2}\,du+y\right\}.
\]
Indeed the integral is harmonic with the stated continuous boundary function on the diameter, by the Poisson kernel (direct differentiation and the substitution \(u=x+yv\)). The bracket has positive lower bound on the circular arc, by continuity including the endpoints and the positive \(y\) term. Choose \(C\) to dominate there, then use the maximum principle for the log modulus. Equivalently multiply \(f\) by the exponential of the negative of a holomorphic function with that real part and use the maximum modulus principle, taking interior limits. A harmonic conjugate exists by integrating the rotated gradient on the simply connected half-disk. The lower half is identical. For \(|x|,|y|\le r\ll1\) the bracket is \(O(r\log(2/r))\): within \(|u|\le 2r\) use the factor \(2r\), and farther away bound the kernel by \(C r/u^2\). Consequently on a disk of radius a fixed small multiple of
\[
                     d_*^{-1},\qquad d_*=P^3\log(2+P),
\]
\(|f|\le C\). Cauchy on a concentric disk of half the radius bounds the second derivative by \(C d_*^2\). Taking the supremum over \(J\) proves (121) for \(i=2,\ v=0\) with \(C d_*^2\) there. Use exactly the integer Taylor comparison in (122) to obtain (125). This argument also bounds the first derivative by \(C d_*\).

### 22.2. Moving two or four slices

**PROVED.** Work first on the bare system. Write \(\eta=\eta_m(P,N)+e^{-cP}\), with \(c>0\) small enough. Every covariance between tests of at most two versus at most four **bare spatial slices** at the indicated center separations, bounded by one, is at most \(C\eta\). Indeed apply (75)'s reverse proof to the two groups, using the level-\(m\) bands in the definition of \(\eta_m\) and allocating a total margin \(P/1024\) on each side at successive steps. The sum of the read counts is changed by a bounded factor; pins of a group include all its bands and the other group's cones are still far inside the unpinned set. Simultaneous translation covariance is not needed in this application. The approximating separate channels preserve the individual marginals. This proves the covariance assertion.

Take either two or four marked slices in cyclic order with all gaps at least \(n/6-O(1)\); here and below bounded rounding losses can be taken uniformly. The distribution \(\pi\) of the spatial slices has density the cyclic product of the corresponding \(B\)-kernels divided by \(Z\). For any other positions in that order with the same gap constraint, the law \(\pi'\) satisfies
\[
            d_{\rm TV}(\pi,\pi')\le C d_* \sqrt\eta + o_{N;P}(1),     \tag{126}
\]
where the last error tends to zero at each fixed \(P\), uniformly for the placements. One can translate the first position to zero, interpolate the other positions linearly, and round to integers. More explicitly interpolate in \(n\) equal increments, rounding down, moving the positions that change one at a time. Each moves by at most one per increment, all gaps remain \(\ge n/6-O(1)\), and there are at most \(4n\) unit moves.

A unit move increases one gap by one and decreases another by one. Use a kernel interpolation in the altered gaps \(B^{g_1+n z},B^{g_2-n z}\). For the derivative at zero of the expectation of any fixed test \(|J|\le1\) of the marked slices, the two terms are
\[
                         \mathbb E[J H_1]-\mathbb E[J H_2],
\]
with \(H_1,H_2\) the scores of §21.2 inserted on **internal intervals** of length \(a\) centered, to the nearest slice, inside the respective gaps. This is exact: composing \(D\) with the two remaining powers gives the derivative of that gap kernel. The endpoints of each score interval are separated from one another and from every marked slice by more than \(n/32\) at large \(n\), since \(a/n\to1/16\) and \((1/6-1/16)/2>1/32\). Both scores have the same mean. After truncating each at \(M\), the covariance bound just proved for the two groups applies. By (125) the derivative is at most
\[
                      C\{M\eta+d_*^2/M\}
\]
in absolute value. Take \(M=C'd_*/\sqrt\eta\) with \(C'\) sufficiently large. The lower bound \(\eta\ge e^{-cP}\) ensures the lattice restrictions eventually hold for fixed \(P\). The second derivative on \(|z|\le1/n\) is bounded by a constant depending just on \(P\), by (118) and Cauchy in a fixed small disk for the gap kernels (all have exponents \(\ge n/6-O(1)\) at zero). In this estimate the cyclic integral with the bounded test costs at most the product of Hilbert–Schmidt norms, by replacing entries by absolute values. The unit move therefore costs at most \(C d_*\sqrt\eta/n+O_P(n^{-2})\). Summing proves (126). The error term uses the limit in the question, with no polynomial bound in \(P\) needed for its coefficient.


### 22.3. Changing the separator

**PROVED.** Let \(X_i\) be the bare spatial slices at times \(\lfloor i n/6\rfloor\), \(0\le i<6\), with common marginal \(\sigma\). For a list \(E\) of these indices write \(D(E)\) for the relative entropy of its joint law to \(\sigma^{\otimes |E|}\). The order of its indices does not matter. For each fixed \(p>1\), any two lists of distinct indices of the same length, two or four, satisfy
\[
         |D(E)-D(E')|
           \le C_{p} P^3\{C d_*\sqrt\eta+o_{N;P}(1)\}^{1-1/p}.
                                                                    \tag{127}
\]
In cyclic order their laws are close by (126). The positive log density relative to the common product prior has \(L^p\) norm in the corresponding joint law at most \(C_p P^3\): factor the density by the chain rule and apply (77) with one slice against all its predecessors. The negative log part has bounded \(L^p\) norm by \(\Pr(\log r<-u)\le e^{-u}\) for a density \(r\) under its own law. To check entropy continuity, where the first density \(r\) is larger than the second \(s\), bound
\[
             |r\log r-s\log s|
                  \le (r-s)|\log r|+s\log(r/s)
                  \le (r-s)(1+|\log r|).
\]
On the other part use \(s\) instead. Integrating and applying Hölder with \(0\le(r-s)_+/r\le1\) gives (127).

For any partition of the six indices into pairs \(A,B,C\), write the same letters for the corresponding random vectors. The chain rule gives
\[
        I(A;B\mid C)=D(ABC)+D(C)-D(AC)-D(BC).
\]
For \(A=(X_0,X_1),\ B=(X_3,X_4),\ C=(X_2,X_5)\) the result is **exactly zero**. Given the two separating slices the cyclic product of transfer kernels factors into its two arc laws. Compare any other partition to this one. The six-slice term is identical; use (127) just on the two- and four-slice terms. In particular with
\[
       A=(X_0,X_1),\quad B=(X_2,X_3),\quad C=(X_4,X_5)
\]
we have
\[
          I(A;B\mid C)+I(A;C\mid B)
             \le \tau,\qquad
       \tau=C_p P^3\{C d_*\sqrt\eta+o_{N;P}(1)\}^{1-1/p}.           \tag{128}
\]
We have not inferred exchangeability of the six-slice law from closeness of its ordered sublists. The entropy identity is what permits the change of separator.

### 22.4. From two conditional independences to ordinary independence

**PROVED.** Use real Hilbert vectors \(v(B),w(C),u(B,C)\) given by the square roots of the three conditional densities of \(A\) given \(B,C\) separately and together, respectively, relative to the marginal of \(A\). They are nonnegative unit vectors in its \(L^2\) space. Densities exist by bare positivity. By the entropy bound for squared Hellinger distance in §20.3, (128) implies
\[
                \mathbb E\|v-u\|^2+\mathbb E\|w-u\|^2\le\tau,
                    \qquad \mathbb E\|v-w\|^2\le2\tau.
\]

Here is the elementary product-test bound for these Hilbert vectors. If \((B,C)\) has covariance supremum at most \(\delta\) for real scalar tests of magnitude \(\le1\), then for any measurable unit vectors in a common separable real Hilbert space
\[
        |\mathbb E\langle v(B),w(C)\rangle
                 -\langle\mathbb E v,\mathbb E w\rangle|
                               \le C\delta .                      \tag{129}
\]
To verify this, choose \(b>0\) with \(\sinh b=1\), so \(b<\pi/2\). Replace \(v\) by the direct sum over \(j\ge0\) of
\(\sqrt{b^{2j+1}/(2j+1)!}\,v^{\otimes(2j+1)}\),
and \(w\) likewise with the added sign \((-1)^j\) in component \(j\). The new vectors have norm one and inner product \(\sin(b\langle v,w\rangle)\) by the two scalar series. Project both on the same standard Gaussian linear form and take signs. The expectation of the product of signs for unit vectors with inner product \(x\) is \(2\arcsin(x)/\pi\), by the uniform angle of a planar standard Gaussian in their span, including the collinear cases by limits. For an infinite-dimensional separable space the projection is the \(L^2\) limit of the coordinate sums with independent standard Gaussian coefficients; the same construction works jointly with the random vectors by bounded convergence of the squared tail norms. A subsequence gives measurable signs on the product spaces, and zero projection has probability zero. Thus for these new vectors the sign product averages to \(2b\langle v,w\rangle/\pi\). Apply the scalar test bound conditionally on the Gaussian coefficients, then average, comparing the true pair to independent \(B,C\). This proves (129), with no dependence on dimension.

Here \(\delta\le C\eta\) by §22.2. It follows that \(1-\langle\mathbb E v,\mathbb E w\rangle\le \tau+C\eta\), and hence \(1-\|\mathbb E v\|^2\le 2(\tau+C\eta)\). In our density convention \(\mathbb E v^2=1\) pointwise almost everywhere on \(A\), so \(0\le\mathbb E v\le1\). Therefore
\[
     d_H^2(\mathcal L(A,B),\mathcal L(A)\otimes\mathcal L(B))
       =2\int(1-\mathbb E v)\,d\mathcal L(A)
       \le 2(1-\|\mathbb E v\|^2)\le C(\tau+\eta).
\]
Project onto \(X_0,X_3\), **exactly antipodal** since \(n\) is even. Squared Hellinger distance contracts, by conditional Jensen applied to \((\sqrt x-1)^2\). As in §20.3 the affinity bound in (105) implies
\[
                  M(n)\le C(\tau+\eta)
                      \quad\text{if }\tau+\eta\text{ is small}.   \tag{130}
\]
There is no leading-weight assumption in this argument. If \(\bar\eta_m(P)\le C P^{-b'}\), then (128) bounds the limsup of \(\tau\) by
\[
             C_p P^3\{C P^{3-b'/2}\log(2+P)\}^{1-1/p}.
\]
For the three exponents \(b'\) in (124) take \(p\) sufficiently large depending on \(\xi\). The resulting bounds are little-oh of \(P^{-12},P^{-9},P^{-6}\), respectively. Apply §18 with this bound on \(M(n)\) to conclude (124). Even before that last application, (130) is a direct bound on the whole normalized excited trace from ordinary product tests.


### 22.5. An unconditional Poincaré test

**PROVED (conditional implication).** In the common-coupling setting of (124), a sufficient input on \(\mu=\mathcal L(U_m)\), the full level-\(m\) cube, is
\[
   \operatorname{Var}_\mu(f)\le
         K P^{2-\sigma}\sum_e
                \mathbb E_\mu\operatorname{Var}_\mu(f\mid U_{\ne e})
                    +K P^{-a}\|f\|_\infty^2                       \tag{131}
\]
for every bounded real \(f\), some \(\sigma>0,\ K<\infty\), with \(a>72\) on an unbounded represented list, \(a>60\) on a dyadic list or \(a>48\) on all sufficiently large represented multiples of four (in the last case all large multiples are assumed represented). The inequality is needed eventually in \(N\) at each \(P\). It is just the **empty-prefix** case of (111), with different requirements on the error. In particular a genuine single-link heat-bath spectral gap \(\ge c P^{-2+\sigma}\), at a fixed sufficiently late mesh on an unbounded represented list, suffices. This is a power threshold in a four-dimensional *classical* relaxation problem.

Indeed apply §§20.1–20.2 with no pins. For \(F,G\) as in the definition of \(\eta_m\), start with \(f=F-\mathbb E_{\widehat\mu}F\). Its support and that of \(G\) are separated by a fixed positive fraction of \(P\) even after rounding. Thus the same propagation argument with \(R_h(Q)\) yields
\[
              |\operatorname{Cov}_{\widehat\mu}(F,G)|
                    \le C P^{-a/2}.
\]
Transferring by (112) gives the same order for \(\eta_m\). This proves the assertion via (124). When there is no error in the Poincaré inequality, one can choose any fixed \(a\).

**Unproved.** Neither (131) nor (124) has been established for the histories in the question. The switch from products to a whole-trace estimate in §22.3 uses both the actual cyclic Markov factorization of the Wilson transfer and movable intervals in time. A general assertion that small scalar covariance implies small TV for two high-dimensional random vectors would be false.


## 23. A same-period result from product tests, allowing the source's bare-coupling choices

**PROVED (SU(2), with S).** We can keep the total time length fixed throughout the motion argument. This avoids both the common-coupling assumption and the use of a slightly smaller torus. In particular it gives the following implication directly, with all sizes and constants in physical units. Let \(\gamma_m(P,N)\) have the definition of §22's covariance supremum, now with up to two versus up to four full spatial bands of half-width \(P/2048\), and **all** centers separated by at least \(P/128\). For every fixed \(0<\varepsilon<1\), and all sufficiently late fixed meshes \(m\), we have
\[
 \boxed{\quad
   \limsup_N d_{\rm TV}(q_{P,N},q_{P,N}^{(1)}\otimes q_{P,N}^{(2)})
       \le C_{m,\varepsilon} P^{C_{m,\varepsilon}}
                   (\limsup_N\gamma_m(P,N)+e^{-c_mP})^{(1-\varepsilon)/4}.
       \quad}                                                      \tag{132}
\]
The output level on the left can also be any other fixed level, changing constants. Consequently exponential decay of this **scalar product-test** dependence suffices even for the full TV assertion with varying bare coupling. With common coupling one can still use the polynomial thresholds of (124) with \(\gamma_m\) in place of \(\eta_m\). The proof is included because extrapolating \(Z_j\) backwards in bare time from fixed log moments, as noted in §14, would present a problem here.

### 23.1. A second difference in TV for actual bare-slice laws

**PROVED.** Mark \(2\) to \(4\) bare spatial slices on the \(n\)-circle, \(n=Pd_N\), with all gaps at least \(n/256\). Translate any subset by \(s\) fine steps and write \(\pi_s\) for the joint law of the ordered arrays, keeping labels fixed. For a sufficiently small fixed \(c_0>0\) and integers \(|s|\le c_0 n\),
\[
        n^2\|\pi_{s+1}-2\pi_s+\pi_{s-1}\|_1
                  \le C_m P^6(\log P)^{C_m}                      \tag{133}
\]
for each large \(P\) and all sufficiently large \(N\) at that \(P\), uniformly in the placements. Here the norm of a signed measure is its full variation mass. Only the **initial** positions in this lemma are required to have the displayed minimum gap. We take \(c_0\) small enough to retain fixed positive fractional gaps for \(|s|\le 4c_0 n\).

The key is to approximate the laws at all these **integer** positions on a succession of meshes. Each approximation has a controlled analytic interpolation. We do not claim that an arbitrary fine-slice test is a multiplication operator of bounded dimension.

**Step 1, separate reconstruction.** Set \(h_j=(\log P)^2\,2^{-(j-m)}\) in physical units, \(m\le j<N\). For each marked slice, place a level-\(j\) band of half-width \(h_j\) about it, centering its blocking grid on that slice. Generate this band by the forward kernels of the matching system. There is a separate channel from each such band to a bare slice, namely the true conditional law of that slice given the band. These prescriptions for one band and its channel translate by *any* whole number of bare time steps by translating the input grid along with the test. The bare law is invariant by those translations. The grids for different bands need not coincide. Disjoint input cones allow the joint generation by separate forward channels from the common bare field.

We claim that applying the reconstruction channels separately to the band data approximates \(\pi_s\) in TV within
\[
                    C_m\exp[-c_m(\log P)^2 d_j^v]                  \tag{134}
\]
for some fixed \(v>0\). We justify explicitly why this can be used without a common-alignment assumption. For one chosen band, temporarily use its alignment throughout the torus. At each \(k>j\) keep a central time neighborhood of half-width \(h_k\), with the final one reduced to the bare slice, and also keep a far region at physical time distance at least \(P/1024\) at level \(N\). At intermediate levels enlarge the far region by the sum of the later buffer losses \(h_{l-1}-h_l\), \(l>k\). The total enlargement is at most \(h_j\); thus the central and far regions stay very far apart. Positions of links here use their bases; margins of a bounded number of mesh units or block sizes are negligible by the estimates in §13.

Given all of \(U_{k-1}\), the two retained parts of \(U_k\) can be replaced by conditionally independent samples from kernels on their respective enlarged regions of \(U_{k-1}\). The mean error is at most
\[
                  C(P d_k)^4 e^{-c h_k d_k/b_k^C}.
\]
Indeed (66) with **all** coarse links pinned and an artificial terminal containing the far region gives the conditional independence error. Then use (83) for each marginal, with the available enlargement \(h_{k-1}-h_k=h_k\); a fixed fraction suffices. Both statements use §15.1. The reverse chain telescope of (84) gives the sum of these errors under the true laws. As \(2^{k-m}\le d_k^{\log 2/\log 3}\), the sum is bounded by (134) for smaller \(v,c_m\), including the prefactors uniformly for large \(P\). The resulting experiment on this one alignment has the central bare slice independent of the entire retained **far bare field** given its own original band. Indeed conditional on all \(U_j\) the central and far reduced chains are independent and only the band enters the central chain. Project onto the band, slice and far field. Replacing the central kernel of this approximation by the original conditional given the band and restoring the true band/far marginal costs at most a further twice the joint error by disintegration.

The other bare slices and the generation of their bands, in **their own alignments**, use only that far bare field and seeds independent of the chosen band given the bare field. Use the preceding estimate for one band at a time, adding the other observations by this channel. Telescoping the separate reconstructions as in (75) proves (134). This use of translated grids is on the bare torus at each step, not a continuous translation of an already sampled coarse array.

**Step 2, finite alphabets.** For \(j<N\) we may quantize each band before reconstruction at a cost of the same order as (134). Use partitions of the group into cells of diameter at most \(\rho\) and cardinality \(\le C\rho^{-C}\) for the partition, by a Euclidean grid on the fixed compact matrix group, ignoring Haar null cells. The conditional density of the band given the bare field has a log variation at most \(b_j^C M_j\rho\) within a product cell, where
\[
                      M_j\le C P^3(1+\log^2P)d_j^4
\]
bounds its number of links. Compare the final group-noise factors in the conditional density before integrating the remaining variables. The price is smooth with bounded first derivative and the inverse coupling at \(j+1\) is \(b_j^{O(1)}\) by S and the band. This comparison works for every bare input for which the conditional is specified. By Bayes' formula the conditional bare-slice laws for two band values in the cell thus have density ratios at most \(e^{2b_j^C M_j\rho}\) in either direction (or compare their probabilities of every event). Choosing \(\rho\) sufficiently small at cost
\(\log(1/\rho)\le C_m(\log P)^2 d_j^C\)
makes this TV error at most (134). Replace the channel by its conditional given only the cell index. The number of joint output symbols before reconstruction is then at most
\[
               \exp(L_j),\qquad L_j=C_m P^3(\log P)^{C_m}d_j^{C_m}. \tag{135}
\]
The exponent of \(P\) outside the logarithm is three because only bands of physical thickness \(O((\log P)^2)\) are quantized. All claims compare probabilities or test integrals, not point values of a conditional on singular data.

**Step 3, an analytic interpolation at this mesh.** Choose a fixed even divisor \(r\) of \(n\), as large as needed to have \(1/r\) much smaller than the gap fraction in (133), for example \(r=4d_{j_0}\) for a sufficiently large fixed \(j_0\le m\). This works for all \(N\ge m\). For large \(P\), all the reads of any symbol event of one band, with its finer input cone, lie strictly within a temporal interval of length \(n/r\) in bare steps, since \(h_j+R_j=O_m(1+\log^2 P)\). Use the same offset of this interval from the center under its translations. For each symbol value, the conditional probability of that value given the bare field is a nonnegative interval test bounded by one. Thus its insertion kernel \(A\) satisfies \(0\le A\le T^{n/r}\) pointwise. It need not be symmetric. Its Schatten \(r\)-norm (the \(\ell^r\) norm of its singular values) satisfies
\[
                        \|A\|_r^r=\operatorname{Tr}(A^*A)^{r/2}
                                         \le Z_n .                \tag{136}
\]
Use the integral of the product of the \(r\) nonnegative kernels, dominated by the ordinary cycle. Their product integral is justified by Hilbert–Schmidt composition or bounded kernels on a probability space.

Represent the joint probability of a symbol tuple by a trace of these kernels and the gap powers, divided by \(Z_n\). In this formula replace \(s\) by complex \(n z\) in the **gaps only**. The symbol insertion operators themselves stay fixed by translation of the test and grid. For \(|z|\le4c_0\), decreasing \(c_0\) if needed, the real parts \(g_l\) of the gap exponents are all at least a fixed positive fraction of \(n\), and together with the insertion lengths still sum to \(n\). Each complex gap power has Schatten \(n/g_l\)-norm \(Z_n^{g_l/n}\), since its singular values are \(\lambda_i^{g_l}\). Thus the continued normalized trace has modulus at most one by Hölder for a product in a trace. It is holomorphic, for example by finite spectral approximation of the gap operators on a slightly larger disk for each finite lattice, using the positive margin on their real exponents and square summability.

For completeness the trace inequality used here follows for matrices from
\(\prod_{i\le k}s_i(AB)\le\prod_{i\le k}s_i(A)s_i(B)\)
for decreasing singular values, by taking operator norms of the \(k\)-th exterior powers and using singular value decomposition. Iterate for the factors. The partial-sum bounds on their logarithms imply the corresponding inequality for the sums of exponentials: first for sums of \((x-t)_+\) by maximizing the first \(k\) sums minus \(kt\), then integrate in \(t\) against \(e^t\). Zeros can be treated as log value \(-\infty\). Thus the absolute trace is bounded by the sum of the products of the individual singular values, and ordinary Hölder gives the asserted bound since the reciprocal exponents sum to one. For the operators here take finite-rank singular value truncations and pass to the limit. Convergence in the required norms and a telescoping difference bound follow from the same inequality; convergence of the traces also follows from Hilbert–Schmidt convergence of the individual factors.

For each fixed real bounded test of the ordered bare slices, of magnitude at most one, denote the reconstructed expectation by \(f_j(s/n)\). It is a linear combination of these symbol probabilities with coefficients of magnitude at most one, independent of the displacements, from the separate quantized channels. Hence it has a holomorphic extension \(f_j(z)\) bounded by \(e^{L_j}\) on the common disk. At the integer displacements its discrepancy from the true expectation is bounded by a constant times (134).


**Step 4, summing second differences.** We give the real-axis estimate used to telescope these interpolants. If \(f\) is holomorphic and bounded by \(e^L\), \(L\ge1\), in the disk of radius \(4c_0\), with \(|f(s/n)|\le \epsilon\) on the grid in \([-2c_0,2c_0]\), \(0<\epsilon\le1\), set
\(D=\lceil C(1+L+\log(1/\epsilon))\rceil\).
At \(|s/n|\le c_0\) its second differences times \(n^2\) are bounded by \(C' D^2\epsilon\) when \(n\ge C' D^2\), and by \(4n^2\epsilon\) otherwise (take \(n\) large enough for the grid neighbors). To check the former statement approximate \(f\) by its degree-\(D\) Taylor polynomial on \([-2c_0,2c_0]\); derivatives through order two of the error are bounded by \(\epsilon\) by the factor \(2^{-D}\) and a polynomial times \(e^L\). A polynomial \(Q\) of degree \(D\) with maximum modulus \(M\) on a fixed real interval has derivative bounded by \(C D^2 M\) there, and second derivative bounded by \(C D^2 M\) on any fixed strictly smaller interval. Indeed rescale to \([-1,1]\). The trigonometric polynomial \(Q(\cos\theta)\) is bounded by \(M e^{D|\Im\theta|}\) for complex \(\theta\), by multiplying the Laurent polynomial by the appropriate power of \(e^{i\theta}\) and applying the maximum modulus principle inside the unit circle or to the reciprocal variable. Cauchy then bounds its first and second derivatives on the real axis by \(C D M,C D^2 M\). The chain rule gives the interior estimates. At the two ends use that the first trigonometric derivative vanishes at multiples of \(\pi\), so division by \(\sin\theta\) still gives \(C D^2 M\). The grid spacing bound now makes \(M\le 4\epsilon\), by taking the nearest grid point to a maximum and increasing \(C'\). Integrating the interior second derivative gives the desired second-difference bound.

Apply this first to \(f_m\) with \(\epsilon=1\) and \(L=L_m\) in (135). The large-\(n\) condition holds eventually at fixed \(P\); its contribution is \(O_m(P^6(\log P)^{C_m})\). For \(f_{j+1}-f_j,\ m\le j<N-1\), use \(L=L_{j+1}+L_j+1\), and the error of (134) times a fixed constant for \(\epsilon\), decreased to one if necessary by taking \(P\) large. In both size cases the contribution is at most \(C D^4\epsilon\). Since \(d_{j+1}\le d_j^{C}\) at these levels, this is bounded by
\[
          C(P d_j)^C \exp[-c_m(\log P)^2 d_j^v].
\]
Finally the difference between \(f_{N-1}\) and the actual test expectation on the grid costs at most \(C n^2\) times its error in (134), bounded in the same way. The sum from \(m\) onward decays faster than every inverse power of \(P\) by the geometric mesh growth. The argument is uniform over all bounded tests of the ordered slice arrays. This proves (133).

### 23.2. Two simultaneous changes of gaps

**PROVED.** Suppose there are two or four marked time slices with gaps at least \(n/10-O(1)\). As in §22.2, move one marked slice one step, increasing one gap and decreasing the other. Inside the two adjacent gaps center intervals of equal length \(a=2\lfloor n/128\rfloor\). Let \(x_1,x_2,x_3,x_4\) denote their four endpoint arrays, ordered so that the first interval is in the increasing gap. Their distances from all the marked slices and one another exceed \(n/128\) for large \(n\). Set
\[
      R=\frac{T^{a+1}(x_1,x_2)}{T^a(x_1,x_2)},\qquad
      S'=\frac{T^{a-1}(x_3,x_4)}{T^a(x_3,x_4)},\qquad
      H=n(R S'-1).
\]
All denominators are positive. In the marginal on the four interval endpoints the product \(RS'\) is exactly the likelihood ratio for moving the two **inner** endpoints one step together, keeping the total length fixed. In particular \(\mathbb E H=0\). For a test \(G\) of the marked slices, the change in its expectation from moving that one marked slice is exactly
\[
                             n^{-1}\mathbb E[GH].                  \tag{137}
\]
Indeed multiplying by the two ratios and integrating the interval endpoints just changes the two bare gap powers as required.

Put \(D_*=C_m P^3(\log P)^{C_m}\), enlarging constants so that (133) has right side \(\le D_*^2\). If \(M\ge C D_*,\ n\ge 2M\), then
\[
                         \mathbb E |H|1_{\{|H|>M\}}
                               \le C D_*^2/M.                      \tag{138}
\]
Use the densities \(p_k\) of the four endpoints when the inner two are moved by \(k\). Write \(w=p_1-p_0\), so \(H p_0=nw\). With \(l=\lceil2n/M\rceil\), (133) implies
\[
                \|p_{\pm l}-p_0\mp l w\|_1\le C l^2D_*^2/n^2
\]
by summing second differences; the endpoints at zero have the required minimum gaps and \(l/n\le c_0\) for large \(P\). On the positive and negative tails of \(H\) use respectively \(p_{-l}\ge0,\ p_l\ge0\). There \(p_0\le l|w|/2\), so \(l|w|/2\) is bounded by the absolute remainder of the appropriate extrapolation. Integration gives (138).

For clarity, if the covariance hypothesis were for four bands against four bands, truncating \(H\) directly would suffice. Here we show that **two** versus four and two versus two suffice. By §22.2's separate channels, now using a total buffer \(P/4096\), the covariance bound for the corresponding separated bare groups is
\[
                         \delta=C_m(\gamma_m(P,N)+e^{-c_mP}).
\]
It may be capped at one for scalar tests of magnitude one by Cauchy–Schwarz. We work for small \(\delta\); otherwise the final power bounds are trivial. To permit a cutoff-independent lower bound in the choice of \(M\), keep a positive term \(e^{-c_mP}\) with a suitable constant in this bound.

Define real variables \(X=n\log R,\ Y'=-n\log S'\) from the first and second pairs. Then \(H=n(e^{(X-Y')/n}-1)\). For \(M\) as above and \(n\) sufficiently large compared with \(M\), (138) gives
\[
                       \Pr(|X-Y'|>M)\le C D_*^2/M^2,
\]
using (138) with \(M/2\) and choosing \(M\ge2C D_*\). Indeed \(|H|\ge M/2\) on that event. Let \(b\) be a median of \(Y'\). For example
\[
        \Pr(X>b+M)/2
           \le \Pr(X>b+M,\ Y'\le b)+\delta
           \le C D_*^2/M^2+\delta ,
\]
and the other tail follows using \(Y'\ge b\). Thus except with probability \(C(D_*^2/M^2+\delta)\) we have \(|X-b|\le M,\ |Y'-b|\le2M\). Let \(F\) be the difference of \(X-b,Y'-b\) each truncated by clipping at \(\pm2M\). On the good event \(H=F+O(M^2/n)\). On the bad event use (138) and the probability estimate to bound the integral of \(|H|+|F|\). Consequently
\[
                 \mathbb E|H-F|\le
                       C(D_*^2/M+M\delta+M^2/n).
\]
The two summands of \(F\) are separately bounded tests of one pair of endpoints each. Thus for every \(|G|\le1\),
\[
           |\mathbb E GH|=|\operatorname{Cov}(G,H)|
                        \le C(D_*^2/M+M\delta+M^2/n).
\]
Take \(M=C'D_*/\sqrt{\delta}\). At fixed \(P\) it is bounded independently of the finer cutoff. By (137) and summing moves, (126) now holds for **all** such two- and four-slice placements with gaps \(\ge n/10-O(1)\), with \(d_*\sqrt\eta\) replaced by \(C D_*\sqrt{\delta}\). The \(M^2/n\) error goes to zero at fixed \(P\). No separate estimate on either log ratio near a rare small kernel was needed.


### 23.3. Returning to the thick slabs

**PROVED.** Apply §§22.3–22.4 with this movement estimate. Only (77) and exact bare Markov factorization are used there, at the same coupling. The resulting \(\tau\) obeys
\[
           \tau\le C_{p,m}P^3
                    \{C D_*\sqrt{\delta}+o_{N;P}(1)\}^{1-1/p}
\]
for every fixed \(p>1\). We obtain both (130), for small \(\tau+\delta\), and squared Hellinger distance from the product at most \(C(\tau+\delta)\) for the adjacent pairs \((X_0,X_1),(X_2,X_3)\) of §22.3, using \(\delta\) in place of \(\eta\). Their TV distance to the product is at most the Hellinger distance by Cauchy–Schwarz.

The actual four endpoints of the enlarged intervals in §1 have gaps \(n/8+O_m(d_N)\) and \(3n/8+O_m(d_N)\), all \(\ge n/10\) for large \(P\). By §23.2 their joint law is within \(C D_*\sqrt{\delta}+o_{N;P}(1)\) of the joint law of these four sextuple entries. The marginals differ by at most the same TV for each pair. The entire enlarged bare intervals have exactly their endpoints' TV to independence, by the two separate conditional bridges, and the observed slabs are obtained by separate channels. This proves (132) upon taking \(p\ge1/\varepsilon\). In particular the desired shift distance is at most twice this ordinary TV, as the product has invariant marginals. For the polynomial inputs with a common coupling, (130) and the same power counting as at the end of §22.4 apply, since \(D_*=P^3\) times at most a fixed power of \(\log P\) and a constant.

Thus (132) is a same-cube implication from **unconditioned covariance** to full slab independence at the exponential-rate level. The placement and support requirements of \(\gamma_m\) are part of its hypothesis. It has not replaced scalar covariances on those groups by tests that see just a relative shift. In particular the proof uses covariances of time-length scores that are themselves invariant under a common spatial shift of their endpoints.


## 24. A product-test criterion that does not charge translation-invariant information

**PROVED (SU(2), with S; no common-coupling assumption).** Here is a shift-specific improvement of (132). Write \(\tau_v F\) for moving all the reads of \(F\) by the same translation \(v\). At the fixed sufficiently late \(m\) define
\[
             \rho_m(P,N)
              =\sup\big|\mathbb E_\mu[(F-\tau_v F)G]\big| .         \tag{139}
\]
Here \(F,G\) are real, bounded by one in magnitude. The supremum uses either of the following two geometries.

* \(v\) is a **time** translation on level \(m\). The test \(F\) uses two bands and its translate two more; \(G\) uses at most six bands. All their time centers are pairwise separated by at least \(P/128\).
* \(v\) is the **spatial** translation \(S\) in the question. Now \(F\) uses two bands; \(\tau_v F\) uses the same bands. \(G\) uses two other bands. The four time centers are pairwise separated by at least \(P/128\).

Bands are full in space with half-width \(P/2048\), observations indexed by base point. Each test may ignore any of the indicated reads. The formulation with arbitrary functions on these sets permits tests of several bands **together**; it does not ask to bound all functions of the union of the two groups.

For every fixed \(0<\varepsilon<1\) there are fixed \(C,k,c>0\) such that, for sufficiently large \(P\),
\[
 \boxed{\quad
   \limsup_N d_{\rm TV}(q_{P,N},S_2 q_{P,N})
           \le C P^k\big(\limsup_N \rho_m(P,N)+e^{-cP}\big)^{(1-\varepsilon)/4}.
      \quad}                                                       \tag{140}
\]
As in (132), the output level on the left can be any fixed one. In contrast to testing ordinary correlations, a shared phase that only mixes products whose separate factors are invariant under the tested translations gives no signal in (139). In fact the conditional means of \(F\) and \(\tau_v F\) in each such phase agree and conditional independence gives zero in (139). The scalar tests use only **differences of translates**. There is a new condition on temporal translations in the first geometry; we do not claim that this follows merely from the spatial shift in the problem.

**Mechanism.** The change of a gap is measured with two identical, translated probes of a time increment. A third copy, at a distant location, serves to subtract any common part of the two log ratios **without estimating its size**. This third probe enters the opposite test. At the six-slice step take only the shift-odd part of the Hilbert vectors.

### 24.1. A third copy of the length probe

**PROVED.** A bare version of (139), with each band replaced by its central bare spatial slice, is bounded by
\[
                    \delta=C_m(\rho_m(P,N)+e^{-c_m P})
\]
for the stated center separations and translations that also lie on the level-\(m\) grid. This follows from the separated channels as in §23.2, with \(G\) allowed six inputs, choosing translated copies of the same channel for \(F\) and \(\tau_v F\). For the chosen time translation the endpoints may have a common bare offset from the coarse grid. The band around each endpoint is still specified by physical distance to the endpoint. The joint kernel on the fixed grid commutes with the translation between the two copies, which is what is needed. The same reasoning works for \(S\). We may work where \(\delta\le1\) and retain the positive exponential floor.

Return to moving a marked slice in §23.2, with two or four marked slices and gaps at least \(n/10-O(1)\). This time use lengths \(a=2\lfloor n/128\rfloor\) and \(a+1\) for the two inserted intervals in the increasing and decreasing gaps. Arrange the second left endpoint at a time translation of the first by an integral number of \(1/d_m\) steps: a loss at most \(1/d_m\) from the centered placement is harmless at large \(P\). Let
\[
                 X(x,y)=n\log\!\big(T^{a+1}(x,y)/T^a(x,y)\big).
\]
Denote the values at the two endpoint pairs by \(X_1,X_2\). The score of the unit motion is now
\[
                     H=n(e^{(X_1-X_2)/n}-1).
\]
Equations (137) and (138) hold by the same proof, since the two inner endpoints still move together one step. In particular, for \(M\ge C D_*\) and \(n\) sufficiently large compared with \(M\),
\[
 \Pr(|X_1-X_2|>M)\le C D_*^2/M^2,\qquad
      \mathbb E |H|1_{\{|H|>M\}}\le C D_*^2/M.                    \tag{141}
\]
Insert a third **observation** interval, of length \(a\), whose two endpoints are away from these and the marked slices, and write \(X_3\) for the same function at that pair. With four marked slices use a gap not changed by the move, centering the new interval in it. With two marked slices one of the gaps has length at least \(n/2\), and a placement centered one quarter of the way across that gap works. In either case all distinct endpoint and marked-slice time centers are separated by more than \(n/128\) with a fixed margin for large \(P\).

For \(i=1,2\) one has
\[
             \Pr(|X_i-X_3|>t)
                    \le C D_*^2/t^2+O_P(1/n),
                \qquad C D_*\le t\le M,                            \tag{142}
\]
for \(n\) sufficiently large compared with \(M\). For \(i=2\) use (141) with just that pair and the third, in the appropriate order; for \(i=1\) one of the intervals must first be lengthened by one step to apply (141). This changes the marginal four-endpoint law by \(O_P(1/n)\) in TV by (133). Here and below this first difference bound follows by telescoping the second differences over \(\lfloor c_0 n/2\rfloor\) steps and using the bound two on the total variation mass of the difference of any two probabilities. The same test \(X(x,y)\) is used on the coordinates at either placement, even when its numerical values may be very large. The reference observation \(X_3\) does not enter the product of likelihood ratios in (137); that identity is used with the original test of the marked slices alone.

Define the bounded difference
\[
                    F_* =
          M\{\sin((X_1-X_3)/M)-\sin((X_2-X_3)/M)\}.
\]
We have
\[
      \mathbb E|H-F_*|
        \le C D_*^2(1+\log M)/M+O_P((M+M^2)/n).                   \tag{143}
\]
Indeed on the event where both differences from \(X_3\) have magnitude \(\le M\), the error of replacing \(H\) by \(X_1-X_2\) is \(O(M^2/n)\). Use \(|x-M\sin(x/M)|\le C x^2/M\) for \(|x|\le M\), and integrate (142) against \(2t\,dt\) up to \(M\), using the trivial bound below \(C D_*\). On the complement use (142) for its probability, \(|F_*|\le2M\) and the second estimate of (141) to bound the large values of \(H\). This proves (143).

To apply (139) to \(\mathbb E[F_* G]\) for a test \(G\) of the marked slices, first shorten the second interval to length \(a\), leaving its left endpoint fixed. The change of the joint expectation is \(O_P(M/n)\). For this assertion we use (133) with **up to ten** slices, including both ends of each interval and all the marked slices. Its proof is identical: use ten instead of four as the fixed count in the disjoint reconstructions, (135) and (136), and choose \(r\) larger at the outset if necessary. The minimum gap is still \(>n/256\), and the first difference argument applies. Now expand both sines of differences. The resulting two products, apart from signs and the factor \(M\), are
\[
 \begin{split}
    &(\sin(X_1/M)-\sin(X_2/M))\,(\cos(X_3/M)G),\\
    &(\cos(X_1/M)-\cos(X_2/M))\,(\sin(X_3/M)G).
 \end{split}
\]
Each first parenthesis is exactly a difference of translates. Each second parenthesis reads at most six separated slices. We have proved
\[
               |\mathbb E HG|
          \le C\{M\delta+D_*^2(1+\log M)/M\}
                                 +O_P((M+M^2)/n).
\]
In particular by (137), taking \(M=C'D_*/\sqrt\delta\) and summing the moves gives the movement estimate for two and four slices with right hand side
\[
              b_*=C D_*(1+\log M)\sqrt\delta+o_{N;P}(1).           \tag{144}
\]
The factor \(1+\log M\) is at most polynomial in \(P\) because of the floor in \(\delta\). This proof does not apply a covariance hypothesis to a test selected adaptively from the other input.


### 24.2. The odd part of the square-root vectors

**PROVED.** Use (144) in §22.3. For the same three adjacent pairs \(A,B,C\) there, and \(u,v,w\) of §22.4, we get
\[
                  \mathbb E\|v-w\|^2\le2\tau,\qquad
                  \tau=C_{m,p}P^3 b_*^{1-1/p}.
\]
Let \(R\) act on the Hilbert space of functions of \(A\) by its simultaneous spatial shift \(S\). This is an orthogonal involution. With \(P_-=(1-R)/2\), put \(v_-=P_-v,\ w_-=P_-w\). By simultaneous symmetry of the joint laws,
\[
         v(SB)=Rv(B),\qquad w(SC)=Rw(C)
\]
almost surely by disintegration, so \(v_-\) and \(w_-\) have mean zero and are odd under the respective shifts. Moreover
\[
                        |\mathbb E\langle v_-,w_-\rangle|
                                           \le C\delta .           \tag{145}
\]
To check this take the law of \((B,C)\) and the law of \((SB,C)\). The second geometry of (139) bounds their difference on all bounded scalar products tested on those pairs. Apply the sign construction in (129) to these two laws instead of comparing to independence. It applies also to vectors of norms at most one by padding to unit norm on two separate extra axes, so all cross inner products stay unchanged. The inner product with \(v_-(SB)\) has opposite sign, proving (145).

Projection contracts the squared norm difference. Expanding \(\mathbb E\|v_--w_-\|^2\) therefore gives
\[
           \mathbb E\|v_-\|^2+\mathbb E\|w_-\|^2\le 2\tau+C\delta.
\]
The squared Hellinger distance between the law of \(A,B\) and that of \(A,SB\) is **exactly** \(4\mathbb E\|v_-\|^2\), since the \(B\) marginal is unchanged. Thus their TV is at most \(C\sqrt{\tau+\delta}\). Transfer to the four actual endpoints of §1 by (144), incurring at most \(2b_*\) more TV. Use (1)'s separate bridge argument and §1, and take \(p\ge1/\varepsilon\). This proves (140), including the trivial case when the bound before taking the limit is already larger than one.

### 24.3. One spectral sufficient condition with no constraint on invariant modes

**PROVED (conditional implication).** There is a version with an exactly local dynamics, applicable also with period-dependent bare parameters. Let \(\omega\) be the joint law of the tower of links at levels \(m,\ldots,N\) and all frame and predictor tags between those levels, as in §15. Take the projection \(\mathcal I\) onto functions invariant under simultaneous translations by level-\(m\) lattice steps in the four axes. It is averaging over that finite group, which preserves \(\omega\) by the local kernel rules. For each level-\(m\) site \(x\) take a physical box \(D_x\) of a fixed radius \(R>0\) about it, containing all tower variables at positions there. Take for example \(R>10(1+R_m)\). The choice is made once and held fixed as \(P,N\) vary.

**Unproved input.** On an unbounded list of periods, eventually in \(N\) for each of them, suppose for one fixed \(K\)
\[
    \mathbb E_\omega f^2
        \le K\sum_x \mathbb E_\omega\operatorname{Var}_\omega
                  (f\mid\text{tower outside }D_x)
                               \qquad(\mathcal I f=0) .             \tag{146}
\]
Use real square-integrable functions. This is a gap for a heat-bath operator on all translation sectors **except** the invariant one. It need not give an estimate on the time to equilibrate spatially and temporally invariant variables. It does not assume a privileged choice of a vacuum phase. Under (146) the conclusion of the problem holds.

To prove the implication, the joint law with the included tags has the local product density in §15.3. Its factor ranges in physical units are bounded uniformly by §1, even if the number of variables in a box grows. Updates \(P_x\) by conditional expectation given the exterior of \(D_x\) are orthogonal projections with versions reading only a fixed physical enlargement of the box in addition to the untouched arguments of the test. They commute if boxes are disjoint with no common factor, as in §20.2. Their interaction graph has bounded degree \(d\ge1\) depending on \(m,R\) only. Construct a colored sweep \(B_0\) as in §20.2 on the boxes; (113) applies to the boxes verbatim. Let \(P_x^\perp=1-P_x\) and let \(\mathcal E(f)=\sum_x\|P_x^\perp f\|_2^2\). The operator defining \(\mathcal E\) commutes with \(\mathcal I\), since translations permute updates. In particular \(\mathcal E((1-\mathcal I)g)\le\mathcal E(g)\). For \(\mathcal I f=0\), write \(L=\|f\|^2-\|B_0 f\|^2\). As in (113) we have
\[
                   \|(1-\mathcal I)B_0 f\|^2\le K d^2 L .
\]
A sweep need not preserve the invariant projection. To control its leakage, each of the at most \(d+1\) color layers is itself an orthogonal projection. The sum of the squared changes over these layers equals \(L\), so
\(\|\mathcal I B_0 f\|^2\le \|B_0 f-f\|^2\le(d+1)L\).
Therefore \(\|B_0 f\|^2\le(1-\theta)\|f\|^2\) with \(\theta>0\) depending only on \(K,d\).

Let \(Q\) be the average of all translation conjugates of \(B_0^*B_0\). It commutes with \(\mathcal I\), is a positive contraction and has norm at most \(1-\theta\) on its orthogonal complement by the preceding quadratic estimate. For either geometry of (139), \(f=F-\tau_v F\) belongs to this complement. Its initial support is at distance at least a fixed positive fraction of \(P\) from \(G\). Every summand of \(Q\) is a bounded number of layers with a bounded physical range, so \(\langle Q^j f,G\rangle=\langle f,G\rangle\) for \(j\le c_{m,R}P\) by the support argument after (114). Expand the averages into sweeps, ignoring every update at a box disjoint from the current supports in each layer. Cauchy–Schwarz and the contraction now give \(\rho_m(P,N)\le C e^{-cP}\). This proves the assertion via (140).

An error \(K e^{-cP}\|f\|_\infty^2\) in (146) would also suffice: in the leakage argument use \(\|(1-\mathcal I)B_0 f\|_\infty\le 2\|f\|_\infty\). The resulting squared-norm estimate for \(Q f\) follows by \(\|Q f\|^2\le\langle f,Q f\rangle\). Iterate using sup norm contraction and sum the geometric series. No claim that the actual block dynamics satisfies (146), with or without this error, is made.


## 25. Simultaneous spatial and ultraviolet limits for the fixed shift

**PROVED (SU(2), S, common bare coupling).** This section removes the transverse-size restriction in (93) for the coupling in the question, with spatial sides in multiples of \(P\). In fact, for each sufficiently late fixed \(m\) and every sufficiently large allowed \(P\),
\[
 \boxed{\displaystyle
   \lim_{\substack{\min(L_x,L_y,L_z)\to\infty,\ N\to\infty\\
                         P\mid L_x,L_y,L_z}}
         d_{\rm TV}(q_{(L_x,L_y,L_z);P,N},S_2q_{(L_x,L_y,L_z);P,N})
                     =1 .}                                        \tag{147}
\]
We use §4's rectangle convention and spatial shift by one physical unit. The extra requirement, satisfied when the calendar value is used as stated and the representations hold, is a sufficiently large fixed represented \(P_0\) with \(P\ge 2P_0\) having the same bare coupling as \(P\) at each sufficiently high cutoff. It suffices to have the weaker partition bound (149) below. We make no inference that equality of bare couplings follows just from the band in the source.

**Mechanism.** We prove analyticity under time translation of *spatial averages* of the local two-time observations. This is enough to repeat the conditional reflection argument of §16 without a bound on the number of invariant phases. The ingredients are signed chessboard inequalities and Wilson transfer in the directions \(e_i+e_t,e_i-e_t\). On a periodic cube a diagonal cut has a twist. We keep it in the trace and estimate the loss of removing it. In the chessboard there are coincident projections of the copies even along diagonals. We separate these projections by moving entire groups of copies, then propagate an analytic estimate back to the original positions.

### 25.1. Diagonal Wilson transfer and its twist

**PROVED.** For the next few paragraphs work on the matching bare \(n\)-cube. By a signed coordinate symmetry it suffices to consider the direction \(e_x+e_t\). Use the planes
\[
                  a=x+t\pmod n,\qquad p=t-\lfloor a/2\rfloor\pmod n
\]
with integral lifts of \(a\). The label \(p\), together with \(y,z\), parametrizes a plane. Translation by \((1,1)\) in \((x,t)\) increments \(a\) by two, preserving the labels. Reflection in plane \(a=j\), given by \((x,t)\mapsto(j-t,j-x)\), preserves the labels when the lifts on the two sides are \(a,2j-a\). Advancing the lift by \(n\) changes the \(p\) label by \(n/2\) modulo \(n\).

Here is the transfer construction. A strip between \(a\) and \(a+1\) carries the joining links (in the \(x,t\) directions), and has \(y,z\) links on its two boundary planes. Give it half the \(yz\) energies on its two boundaries and the full energies of the \(xy,xz,ty,tz\) plaquettes between them. The remaining \(xt\) plaquettes run through three planes. Each such plaquette with middle plane \(a\) has two opposite vertices there, at consecutive \(p\)'s with the same \(y,z\). Its two paths from the first of these vertices to the second, one in each neighboring strip, have products \(u,v\). Its Boltzmann factor is
\[
                      K(u,v)=e^{-\beta s(uv^{-1})}
                                     =\langle\phi(u),\phi(v)\rangle .
\]
The last equality uses the real Gram expansion of §2 on one edge. One can take a countable Hilbert feature space using all tensor powers in that expansion, with their square-root coefficients. The features have norm one. There is one such pairing per \(p,y,z\) in the middle plane. Attach the tensor of the corresponding path features to each end of each strip, always orienting the paths in increasing \(p\) on that plane. Reflection through the plane preserves the endpoints and takes the lower paths to the upper ones.

A strip thus gives an integral operator between copies of the same Hilbert space, \(L^2\) of the within-plane link variables with values in this tensor space. Integrate the outer product of the end features against the strip weights and Haar on the joining links. Each strip operator is Hilbert–Schmidt, since the pointwise Hilbert–Schmidt norm of the operator-valued kernel is at most one. Successive contractions give exactly the missing plaquettes. Reflection gives adjoint strip operators alternating with period two. In particular two strips, starting at an even plane, have positive semidefinite transfer \(T_\Delta=B B^*\) in a suitable ordering. The trace identities are
\[
    Z_{\rm cube}=\operatorname{Tr}(J T_\Delta^{n/2}),\qquad
    Z_\Delta=\operatorname{Tr}(T_\Delta^{n/2}),                    \tag{148}
\]
where \(J\) translates the labels by \(n/2\) and so is a commuting unitary involution. The first identity is the labeling change after a circuit. The second is the partition function of the same Wilson action with period vectors \((n/2,n/2)\) and \((-n,n)\) in the \((x,t)\)-plane, the other periods still \(n\). This follows by tracking the two unchanged labels, once through the strips and once round \(p\). These contractions, also with bounded inserted functions of several consecutive strips, follow by Fubini from the feature pairings. For instance one may first project each feature tensor onto finitely many coordinates, then use norm convergence, the uniform norm bound and dominated convergence. A product of two Hilbert–Schmidt operators has the trace given by their kernel pairing.

The period vectors of this second torus can also be taken as \((n/2,n/2),(0,2n)\), by adding twice the first to the second. Ordinary \(x\)-transfer therefore bounds its partition function by \(Z(n/2,2n,n,n)\): the transverse shift is unitary and the ordinary transfer power is positive semidefinite. Thus
\[
               1\le Z_\Delta/Z_{\rm cube}
                   \le Z(n/2,2n,n,n)/Z_{\rm cube}
                   \le C(P)<\infty                                \tag{149}
\]
uniformly in \(N\) at fixed \(P\). For the last bound, both volumes equal \(n^4\) and the pressure of the rectangle is at most the pressure of the \(P_0 d_N\) cube by monotonicity. Use (103) there, with the matching \(P\)-cube as the larger torus. No size control on \(C(P)\) is needed. The first inequality follows also directly from (148).

**PROVED (analytic displacement estimate).** Use physical positions divided by \(P\) as the coordinates on the unit torus in the rest of this proof. For a diagonal direction \(e_i\pm e_t\) the corresponding plane coordinate is \(x_i\pm t\) modulo one. Consider finitely many real test functions of the bare links with magnitudes at most one. Suppose a specified group is to be translated together in this direction, the others remaining fixed. At a reference placement suppose they are localized in small neighborhoods of finitely many centers, with possibly repeated projections. Require that no projected center of the moving group equals a projected center of the stationary group. The following estimate holds if the neighborhoods and deviations from the reference placement are sufficiently small, depending on the finitely many projected centers. For motion by \(s(e_i\pm e_t)\), the product expectation at the allowed integer lattice displacements \(ns\in\mathbb Z\) is the restriction of a holomorphic function on a disk \(|s|<r_0\) bounded by \(C(P)\), for some fixed \(r_0>0\). Here each individual test is contained in one of these neighborhoods. Several tests in the same group may have different centers. All radii in this assertion can be taken uniform in a sufficiently small neighborhood of the reference placement.

Indeed choose an even \(r=2d_j\), fixed and large, with \(1/r\) much less than all nonzero separations of the distinct reference projections. It divides \(n/2\) eventually. Put a block of \(b=n/(2r)\) double strips about each distinct projected center, taking the supporting neighborhoods and displacements small enough that all required reads are strictly inside. Rounding the even-plane endpoints is harmless for large \(N\). Within each block use the product of its tests, which move together. The insertion operator \(A\) for such a block has
\[
                  \|A\|_r^r=\operatorname{Tr}(A^*A)^{r/2}
                                                   \le Z_\Delta .  \tag{150}
\]
In this trace the reflected blocks alternate with the originals, with no twist, on exactly \(n/2\) double strips. After the contractions the product of inserted functions is bounded in magnitude by one, and all ordinary Wilson weights are positive. The same construction as for a strip gives a Hilbert–Schmidt operator on integrating the interior of the block, pairing the internal features first. This proves (150) without a pointwise order on the feature-space operators.

In the trace for the cube insert \(J\) at a fixed cut in a gap. Allow the intervening powers of \(T_\Delta\) to change by \(0,\pm ns\) as required by the translations, since one double strip advances along the diagonal by one fine translation. The operators \(A\) stay fixed in the lifted coordinates. Cuts and lifts can be chosen once with a positive gap margin. If a fixed block straddled an original label seam, moving the seam into a gap just reindexes that block. For complex \(s\) in a sufficiently small disk the exponents have positive real parts \(g_l\), and those real parts together with all the \(b\)'s sum to \(n/2\). Use (150) and Hölder in the trace as in (136), with gap exponents for Hölder equal to \(n/(2g_l)\). The inserted unitary has norm one. This gives the bound \(Z_\Delta/Z_{\rm cube}\) and holomorphy as in §23.1. It proves the analytic displacement estimate.


### 25.2. Two elementary analytic observations

**PROVED (separate extensions on a dense grid).** On a fixed small real cube of parameters, suppose values are given on a product of dense additive subgroups in the coordinates. Suppose every individual variable, with the others fixed on this grid, has an extension to a fixed larger complex disk about zero bounded by \(B\). Then there is a joint holomorphic extension to a polydisk about zero of positive size, bounded by \(C B\). The radii and \(C\) here can depend on the dimension and the original sizes. We use this only for dimension two.

For a proof, Cauchy estimates give uniform coordinate Lipschitz bounds on a smaller closed real cube, hence a continuous extension there. The separate extension bounds still hold at the new real parameter values, by taking subsequences of the Taylor coefficients with the Cauchy bounds and using uniqueness. Scale the small real intervals to \([-1,1]\), chosen sufficiently small that the complex disks contain the disks of radius four. Write the resulting function with arguments \(\cos\theta_i\). It is continuous periodic in the real \(\theta_i\), and extends with the uniform bound in each individual complex \(\theta_i\) to a strip of fixed width. Shift one integration contour at a time, choosing just a coordinate with largest absolute frequency for each coefficient. This bounds the joint Fourier coefficients by \(B e^{-c\max_i|k_i|}\). Their series converges absolutely and extends to a smaller product of complex strips, with bound \(C B\). Equality on real arguments follows by uniqueness of Fourier coefficients, or density of trigonometric polynomials. Use the local complex inverse of cosine near \(\pi/2\) to return to the parameters.

To apply this argument to limits of lattice correlations, pass to a subsequence on a countable set of displacements first. In each variable in which the uniform disk bound is available at finite cutoff for all grid steps, its limit on the dense subgroup has the same bound. This follows by subsequences of Taylor coefficients on a slightly smaller disk, since every fixed finite set of the subgroup displacements belongs to the lattice eventually. In this section the subgroup of normalized positions is \(\mathcal T/P\) from §16.2, and for pure time displacements we can use \(2\mathcal T/P\). Both are dense. Two diagonal motions by \(s_+,s_-\) in directions \(e_i+e_t,e_i-e_t\) move the group by pure time \(u\) upon taking \(s_+=u/2,\ s_-=-u/2\). If both diagonal projections separate the moving group from the rest at the reference centers, the preceding argument and §25.1 give a bounded analytic extension in **pure time** near zero for the limiting correlation. Indeed the two diagonal bounds hold separately with the other real displacement sufficiently small. This needs no division by two in an odd-order fine-lattice subgroup outside the specified grid.

**PROVED (propagating smallness).** If a holomorphic function has absolute bound \(B\) on a disk about zero of radius \(R\) and bound \(b\le B\) on a fixed nontrivial closed real subinterval \(I\) in \((-R/8,R/8)\), then its value at zero has magnitude at most
\[
                            C B^{1-\theta} b^\theta                \tag{151}
\]
for some \(0<\theta<1\) depending only on the geometry. To verify this, interpolate at \(k\ge2\) equally spaced points of \(I\). The sum of absolute Lagrange coefficients at zero is at most \(C_I^k\), by bounding the numerators by \((R/8)^{k-1}\) and the denominators by the spacing to power \(k-1\) times \(j!(k-1-j)!\) at point \(j=0,\ldots,k-1\). Sum using the binomial formula and \((k-1)!\ge ((k-1)/e)^{k-1}\), from integrating \(\log x\). The remainder at zero, by Cauchy's formula on radius \(R/2\) applied with the nodal polynomial, has magnitude at most \(B\,3^{-k}\). If a node equals zero just use the value there. Taking \(k\) near \(\log(B/b)/\log(3C_I)\) proves (151) after adjusting a constant for bounded ratios. For \(b=0\) let \(k\to\infty\).


### 25.3. A bound for signed products of time differences

**PROVED.** Extract subsequential limits of the actual observations and bare tests as in §16.2, now for all three spatial sides going to infinity with \(N\). In the limiting test process let \(U_s\) denote translation in time by the normalized displacement \(s\in\mathcal T/P\), so the physical displacement is \(sP\). Use
\[
                       D=F(0,0)F(h,0),\qquad
                 4r\le h\le\lfloor 7P d_m/16\rfloor ,
\]
with §16.1's notation, so \(h\) is in level-\(m\) steps. The two test centers have normalized times \(0,H=h/(Pd_m)\). The \(r\) here is the test radius parameter of §3, unrelated to the Schatten exponent. Use any fixed spatial translate of \(D\) as well. Write \(\Pi_x\) for averaging along \(x\) by a physical distance **\(P\)**, i.e. projection to invariants under that step. We claim there exist \(a>0,\ C(P),C,c>0\) such that
\[
             \|\Pi_x (1-U_s)^k D\|_2
                    \le C(P)\,(C k |s|)^{a k}
       \quad (k\ge1,\ s\in 2\mathcal T/P,\ k|s|<c).               \tag{152}
\]
Take representatives of the small displacements near zero. The constants in this subsection may depend on the fixed mesh. Existence for **all** \(h\) in the indicated range once \(P\) is sufficiently large will be justified by compactness of the reference placements.

For the proof put \(A=(1-U_s)^kD\), interpreted first at finite cutoff by using the translated bare functions. For any distinct tiles offset by an integer number of \(P\)'s along \(x\), insert \(A\) in the first and the identical translated \(A\) in the second. Use a spatial tiling of side \(P/2\) with interior placements to be fixed below. Then
\[
 \left|\mathbb E_{\rm rect}\, A\,\tau_{lP e_x}A\right|
               \le e^{Y/4}\,|J_{\rm cub}(A)|^{1/4}.                \tag{153}
\]
Here \(Y\) is as in §19, \(lP\) is a nonzero offset modulo \(L_x\), and \(J_{\rm cub}(A)\) is the expectation of the product of the eight mirrored copies of \(A\) in the matching cube, reflecting in the spatial tile faces. Only spatial coordinates are tiled. The orientation in each of the two original tiles is the same. To prove (153) take absolute values of the integrals in the chessboard argument of §9.2. The squaring inequality by reflection still holds for real tests with signs. If the full mirrored expectation vanishes one can use a strictly larger positive number in the normalizing denominator and take a limit in the maximum argument. There are \(8q_1\) tiles in §16.1's notation. The fully mirrored numerator along each spatial direction is the trace of a power of \(BB^*\) also for signed insertions, since opposite layers are reflections. Thus the reduction to the cube in (95) applies, without discarding any test there. The full numerator is bounded by the \(q_1\)-th power of the full cube numerator. The exponent \(2/(8q_1)\) from the two original tests gives (153). In particular the right side retains the cancellation of **differences**, even for an arbitrarily long rectangle. By (103), \(Y\le C_mP^3\).

We now estimate \(J_{\rm cub}(A)\). Label the mirrored copies by \((i,j,l')\in\{0,1\}^3\), with normalized spatial centers \((a_i,b_j,c_{l'})\). Each copy of the undifferenced \(D\) has two factors at normalized times \(0,H\), with neighborhoods of radii \(O_m(1/P)\) containing their bare inputs, including the fixed spatial offset in \(F\). The reflected functions have exactly the reflected reads. First consider reference centers with \(H=H_0\) for any chosen \(H_0\in[0,7/16]\). The two possible centers in each spatial coordinate can be chosen with difference \(d\) modulo one avoiding \(0,H_0,-H_0\). Indeed with tiles \([0,1/2],[1/2,1]\), the reflected centers are \(v,1-v\) for any \(0<v<1/2\). Take such interior choices in each coordinate, staying a positive distance from the forbidden differences. This is implemented by choosing the spatial origins of the tile pattern, with at most a fine mesh rounding, then identifying the matching cube by translation. We vary the placement of the **tiles**, not the relative locations of the reads in an original copy.

For the limiting calculations we can pass to a further subsequence for the matching-cube expectations of products with separate displacements of these finitely many tests in \(\mathcal T/P\) in all coordinates. They are bounded, and the grid is countable. The same permitted placements can be used at each fixed \(k,s\) eventually. Bounds below hold for every such extraction. Write \(G\) for the limiting correlation of the eight copies of \(D\) with the translations under consideration. It is multilinear as a test integral under finite linear combinations, by passage to the limit.

* First allow small individual time offsets \(w_{i j l'}\) for the eight copies, and two additional group translations. The copies with \(j=1\) move in time by \(u\) and those with \(l'=1\) by \(v'\), additively. The moving and stationary groups for \(u\) have disjoint reference projections in both \(y+t,y-t\), by the choice of \(b_1-b_0\). For \(v'\) use \(z+t,z-t\). All small variations of the other real parameters are allowed by §25.1. Consequently §25.2 gives separate disk bounds in \(u,v'\), uniform in all sufficiently small \(w\)'s on the grid. The joint extension argument there gives a bounded holomorphic function on a polydisk. In particular on \(v'=2u\) there is a fixed disk \(|u|<R\) with bound \(C(P)\). It is important here that all the equal projections within one of these coherent groups move together.
* At \(v'=2u\) a copy has acquired the time displacement \((j+2l')u\). Choose a small nontrivial closed interval \(I\subset(0,R/8)\) so that for each real \(u\in I\), the copy \((0,0,0)\) is separated in both \(x+t,x-t\) projections from **every other copy**. At the reference positions \(H_0\) and \(w=0\), the ones with \(i=1\) are separated already at zero. For \(i=0\) and \((j,l')\ne(0,0)\), avoid the finitely many coincidences \((j+2l')u=0,\pm H_0\) modulo one. This also works for \(H_0=0\). These separations have a positive margin after shrinking the interval. Keep all the individual offsets sufficiently small. By §§25.1–25.2 in \(x+t,x-t\), the individual time displacement of copy \((0,0,0)\) now has its own analytic disk of radius \(r'>0\) with uniform bound \(C(P)\), holding the others fixed. For a uniform radius one may use finitely many neighborhoods of \(u\in I\); projections within a group are allowed to coalesce. This argument at first needs only \(u\) on the dense grid in \(I\).

These two choices and the sizes in the analytic estimates still work when \(H\) differs sufficiently little from \(H_0\), and when all the support neighborhoods and the fine rounding errors are sufficiently small. More precisely use the projections at the indicated reference placements in §25.1 to fix the blocks first, allowing all the deviations inside their positive margins. For the second choice use the finite cover of \(I\). Then restrict \(w\), the support sizes and the variation of \(H\) to meet the finitely many margins. The neighborhoods so obtained as \(H_0\) varies cover \([0,7/16]\), so a finite subcover suffices. Hence the requirements on support sizes \(O_m(1/P)\) hold for every sufficiently large \(P\) and all the indicated \(h\). The admissible small displacements and radii can also be chosen with positive lower bounds over this finite set of choices.

Use \(w_{i j l'}=q_{i j l'}s\), \(0\le q_{i j l'}\le k\), and form the alternating binomial sum in **all eight** of these indices independently. At \(u=0\) the result is the limiting \(J_{\rm cub}(A)\), because the mirrors are spatial. On the disk of radius \(R\) the sum has bound \(C(P)2^{8k}\). On the interval \(I\), first sum over the index for \((0,0,0)\). By Cauchy's derivative bound on the individual disk, its \(k\)-th difference is at most \(C(P)\, k!(2|s|/r')^k\) for \(k|s|\) small enough, by integrating the \(k\)-th derivative over \(k\) increments. The remaining seven sums cost at most \(2^{7k}\). This holds on the dense real grid in \(I\), hence on all of \(I\) by the first extension. Applying (151) gives
\[
                \limsup_N |J_{\rm cub}(A)|
                           \le C(P)\, (C k |s|)^{\theta k}          \tag{154}
\]
with some \(\theta>0\), absorbing factors exponential in \(k\) into \(C\). The limsup assertion follows since the argument worked on arbitrary subsequences after extraction. This is why separate extensions in the limiting correlation suffice.

Finally apply (153) to the squared norm of the average of \(A\) over \(M\) consecutive \(P\)-steps. Pass to the local limit first for each \(M\), using the displacements in the test process and (154). The coincident terms cost at most \(2^{2k}/M\). Let \(M\to\infty\) to obtain (152) with \(a=\theta/8\). This uses only the elementary mean projection argument of §4.1.


### 25.4. Recovering conditional positivity

**PROVED (completion of (147)).** Let \(W=\Pi_x D\). The \(k=1\) estimate of (152) gives continuity of \(s\mapsto U_s W\) at zero on \(2\mathcal T/P\). Thus this orbit extends continuously to the circle by isometry, as do translations on the closed span of the orbit, by linearity and approximation. On this span the extension is a unitary representation by continuity. The difference estimates hold for all small real \(s\) by density. For the Hilbert-valued Fourier coefficients \(W_j\) of this continuous orbit, \(U_s W_j=e^{2\pi i j s}W_j\). For \(j\ne0\) take \(s=1/(2|j|)\), and \(k\) the integer part of \(\epsilon |j|\) for a small fixed \(\epsilon>0\), when this is positive. Taking the Fourier coefficient of the orbit of \((1-U_s)^k W\) gives
\[
                   2^k\|W_j\|\le C(P)(C k/(2|j|))^{a k}.
\]
Consequently \(\|W_j\|\le C'(P)e^{-c'|j|}\). The orbit is real analytic as a Hilbert-valued function, by absolute convergence of its Fourier series in a strip and uniqueness (test against each fixed vector). This argument gives analyticity on the indicated dense subgroup by extension; there is no assumption of time continuity of the entire limiting process.

Use \([\,\cdot\,]\) as in §16.2 for averaging in \(x\) by one level-\(m\) step. Its invariant space is a subspace of the \(\Pi_x\) space. The projection commutes with time motions, so \([D]\) also has the analytic orbit just proved. The same proof works at any translated time origin in \(\mathcal T\) and any fixed transverse site. In particular for each time reflection \(t\mapsto s_0'-t\) with \(s_0'\in\mathcal T\) in physical units, \([D]\) is measurable on **either** open time half. Indeed on a nonempty real interval of normalized time displacements the two supports fit strictly in that half, by \(H\le7/16\) and the buffer bounds. At the dense subgroup displacements there the translated averages belong to the closed \(L^2\) subspace of observations on that half. Test the analytic orbit against each vector orthogonal to the subspace. The resulting scalar function vanishes identically by the identity theorem, including at zero. This proves the measurability statement. The two halves can have different intervals of allowed displacements.

The reflected average is then also measurable on either half. Time reflection positivity in the process, proved at the start of §16.3 by finite-volume transfer, implies that their odd difference is zero. Thus every \([D]\) under consideration is fixed by all the time reflections, hence by every time translation in \(\mathcal T\), including displacements outside the subgroup used to prove analyticity. This establishes exactly the invariance and half measurability needed for (97). The finite collection of transverse sites of a tile in (98) is still fixed at given \(P\) when both transverse sizes diverge. The proof of (95) was uniform in those sizes. Therefore the proof of (97)–(98), the skew-adjoint spatial statistic and the final finite-window approximation in §16.3 apply verbatim, with those sites in the infinite transverse lattice. Every local subsequential limit has the asserted separation. This proves (147).

**Scope.** In particular, if the spatial sides are all \(L\) with \(P\mid L\), the UV-first spatial liminf on these sides is one. Thus even an upper bound allowing arbitrary spatial sides and taking a spatial limsup after UV removal fails in this fixed-shift interpretation. As in §§4 and 16 this result uses all spatial links in the test and is compatible with correlations exponentially small as a function of the time period. It gives no subexponential lower bound in the equal-four-sides problem.


### 25.5. Removing the spatial divisibility restriction

**PROVED.** In fact (147) holds along **all** spatial sizes fitting the level-\(m\) grid, with the same other hypotheses. The spatial multiples condition may likewise be dropped for (93) when the fixed \(L_y,L_z\ge P\) fit that grid. Here is a useful generalization of the chessboard calculation. It also gives (108) for arbitrary aligned enlargements.

Write \(b=n/2\) in bare steps, \(L\ge n\) for one axis length in bare steps, and let \(A\) be a real insertion kernel in a strip of length \(b\) along that axis. For \(k\) nonoverlapping copies of this strip separated by gaps \(g_1,\ldots,g_k\ge0\) summing to \(L-kb\), use \(A_i=A\) or \(A^*\) in any order. Ordinary positive transfer \(T\) in that axis gives
\[
 \frac{|\operatorname{Tr}\prod_i(A_i T^{g_i})|}{Z_L}
    \le \left(\frac{\operatorname{Tr}(AA^*)}{Z_L^{2b/L}}\right)^{k/2}.
                                                                    \tag{155}
\]
Indeed take the Schatten exponents \(L/b\) on the insertions, \(L/g_i\) on nonempty gaps, omitting zero gaps. The reciprocal exponents sum to one. The insertion norm is bounded by its Hilbert–Schmidt norm since \(L/b\ge2\), and the gap norm is \(Z_L^{g_i/L}\). This proves (155) using §23.1. The numerator inside parentheses is the **unnormalized** integral in length \(n\) with the reflected pair of insertions. No integer power \(L/b\) is required.

A direct successive use of (155) on just one or two strips per axis would cost a pressure loss times the intermediate volumes, potentially very large. We first increase the number of strips **without changing the torus**. For any test strip operator \(D'\) of length \(a'\le L/2\), let \(M=\lfloor L/(2a')\rfloor\ge1\). Then
\[
 \frac{|\operatorname{Tr}D'T^{L-a'}|}{Z_L}\le
 \left(\frac{\operatorname{Tr} (D'D'^*)^M T^{L-2a'M}}{Z_L}\right)^{1/(2M)} .
                                                                    \tag{156}
\]
Cauchy–Schwarz, applied in Hilbert–Schmidt norm with \(T^{L/2}\) and \(D'^* T^{L/2-a'}\), gives the case with the first power inside and outer exponent \(1/2\). To pass from there to \(M\), expand the traces with \(D'D'^*\) to powers \(0,1,M\) in the two separate orthonormal eigenbases for \(D'D'^*\) and \(T\). The overlap weights are the squared absolute inner products. Each summand at power 1 is the geometric interpolation of the summands at 0 and \(M\), with fraction \(1/M\), using \(0^0=1\) when a power is absent. Apply ordinary Hölder. This proves (156), including zero gaps. It creates \(2M\) alternating strips with the leftover ordinary gap, and the same denominator.

Consider \(k\) copies along \(x\) of a real tile test, each in a tile of width \(b\) in each spatial direction, identical up to translation or \(x\) reflection. Use the same transverse placement. Suppose the pattern fits in an \(x\) interval of length \(a'_x\le L_x d_N/2\). In particular this applies for any fixed finite string in the limit in \(x\). Take the full pattern as one strip and apply (156) in \(x\) with \(a'_x\), then in \(y,z\) with \(a'_y=a'_z=b\). Write \(M_i=\lfloor L_i d_N/(2a'_i)\rfloor\). We have raised a normalized integral with repeated patterns to the power \(1/(8M_x M_y M_z)\). In \(x\) it has \(2k M_x\) identical or mutually reflected strips of length \(b\), since the repetitions in the other axes apply to the whole pattern. Apply (155) to these \(2k M_x\) strips, then to the remaining \(2M_y\) strips along \(y\), then to \(2M_z\) along \(z\). The final normalized integral is the full product \(J_{\rm cub}\) of the eight reflected copies on the cube. Its exponent is \(k/8\).

For the pressure factors note that a use of (155) with \(K'\) strips costs \(K' V_{\rm new}(h_{\rm new}-h_{\rm old})/2\) in the logarithm before the outer power, where the new volume is after reducing that direction to \(n\). With the outer powers included, the three coefficients of these successive pressure differences are now
\[
            \frac{k}{8}\frac{V_1}{M_y M_z},\qquad
            \frac{k}{8}\frac{V_2}{M_z},\qquad
            \frac{k}{8}V_3 .
\]
Here \(V_1=n^4(L_y/P)(L_z/P), V_2=n^4 L_z/P, V_3=n^4\). Since \(u/\lfloor u\rfloor\le2\) for \(u\ge1\), every coefficient is at most \(k n^4/2\). Monotonicity gives nonnegative differences, summing to \(Y/n^4\). Thus the original expectation is bounded in absolute value by
\[
                             e^{kY/2}|J_{\rm cub}|^{k/8}.           \tag{157}
\]
All reflection operations were on bare functions, so the mirrored placement within a layer is the geometrical one. Empty portions of layers are integrated with the usual weights.

For (153) take \(k=2\), accepting a change from \(e^{Y/4}\) to \(e^Y\), harmless in (152). For (95) we only need \(k\) tiles along a fixed \(x\) string at common transverse placement, for each **fixed** finite string before passing to the local limit. Use (157) with the reflected union of the bad events and shrink \(c_m\), since the \(O_m(P^3)\) loss is absorbed by (94) with its \(P^4\) exponent. This proves the needed version of (95) and (98). In (96) the pressure bound already allowed arbitrary enlargements. This proves both extensions of (147) and (93).

For (108) use a single tile, applying (156) in all four directions with \(a'=b\) each, and then (155) in those directions as above. The final exponent is \(1/16\); the pressure coefficients are at most \(2^3 n^4/16\) by the identical volume calculation with at most three remaining ratios. For nonnegative tests bounded by one drop the other fifteen copies on the matching cube. Thus (108) holds for every aligned enlargement with all sides at least \(P\).

## 26. Fractional traces at the same coupling, including period-dependent choices

**PROVED (SU(2), S).** Here is a further spectral estimate. This one works backwards in the period for the **same system**, going beyond the fixed log moments of (79). For the ordinary bare transfer with the three transverse sides \(n=P d_N\), write
\[
     H_T(t)=\log\operatorname{Tr}(T/\lambda_0)^t
\]
for real \(t\ge 2\). For every fixed \(0<\alpha<1\) there is a constant \(C_\alpha\) such that
\[
                     \boxed{\quad H_T(\alpha n)\le C_\alpha P^3.\quad} \tag{158}
\]
This holds for all sufficiently large represented periods and sufficiently high cutoffs. No hypothesis on the law at a **smaller** period is required. In particular it removes the common-coupling condition of (147). We will give the proof before the applications.

**Mechanism.** A large normalized trace at a shorter time would force large mutual information even across a short part of that time. Observations on that short part have bounded entropy relative to the matching cube, at a cost involving the trace at a slightly shorter time still. We divide that cost among many separated bands, at each step comparing to a *positive* local reference measure on the cube. Average screening by itself would be insufficient here, because the shorter torus might favor rare events of the cube. Instead we use an entropy estimate for exchanging two samples with **different exterior values**. A sparse exceptional set has to be paid for in the entropy, and so does a change of the distribution on an entire band. Neither payment multiplies the entropy cost by the number of bands. The gain in the number of bands at high mesh index gives a sublinear recursion for the log trace.

### 26.1. Two elementary entropy and transfer estimates

**PROVED.** Write \(D(\nu\|\mu)\) for relative entropy, with the usual value \(+\infty\) in the absence of absolute continuity. We use the chain rule from factoring the densities, and projection monotonicity from conditional Jensen. In particular
\[
       \mathbb E_\nu f\le D(\nu\|\mu)+\log\mathbb E_\mu e^f          \tag{159}
\]
by Jensen applied to \(e^f/(d\nu/d\mu)\) under \(\nu\). For a joint law of two variables, replacing its reference by the product of the two marginals gives their mutual information \(I\). In the conditional version the information is the average of these entropies under the conditioning. All finite volumes below have strictly positive densities for the link variables being compared. We use finite entropy bounds, or first bounded functions in (159).

Let \(t\) be divisible by eight, \(s=t/8\), and take the bare Wilson torus of time \(t\) with the same transfer and transverse sizes. Denote its law by \(\nu_t\). Its spatial link arrays \(\xi\) at times \(0,s\) satisfy
\[
                        H_T(t)\le 8\,I_{\nu_t}(\xi_0;\xi_s).       \tag{160}
\]
Indeed set \(w(x)=T^t(x,x)/Z_t,\ d\sigma=w\,dx\), and
\[
             U_s(x,y)=\frac{T^s(x,y)}
                         {Z_t^{s/t}\sqrt{w(x)w(y)}} .
\]
The density of eight equally spaced arrays against \(\sigma^{\otimes 8}\) is the cyclic product of the eight \(U_s\)'s. Its entropy is \(8\mathbb E_{\nu_t}\log U_s(\xi_0,\xi_s)\ge0\). But
\[
       \int U_s\,d\sigma^2=
           \langle\sqrt w,T^s\sqrt w\rangle/Z_t^{s/t}
                                     \le e^{-H_T(t)/8}.
\]
Apply (159) to \(\log U_s\) under the pair law with reference \(\sigma^2\). This proves (160). In particular one could obtain the ordinary log trace bound at \(n\) when divisible by eight directly from (77). The analogous proof works with any fixed number of equal gaps dividing the length.

**PROVED (shorter-to-cube comparison).** Fix \(0<\alpha_0<1\), and take integers
\[
          \alpha_0 n\le t\le n,\qquad
          q=t-\delta n\ge 9t/10,\qquad \delta>0 .
\]
All constants with subscript \(\alpha_0\) may depend on this fixed lower fraction. On any time interval of length at most \(t/3\), including all transverse positions, the relative entropy of the shorter law \(\nu_t\) with respect to the matching cube law \(\mu\), both restricted to that interval, is bounded by
\[
              R_* = C_{\alpha_0}\delta^{-C_{\alpha_0}}
                                   (1+H_T(q)).                    \tag{161}
\]
The same holds for any common channel out of that interval, jointly with any of the original reads. No law on a complete blocked smaller torus is needed.

To prove this, for any event there let \(A\) be its interval kernel at length \(l\le t/3\); use a positive length, including any required endpoint slices. With \(\mathcal T_0=T/\lambda_0\) put
\[
                     f(z)=\operatorname{Tr}
                     \big((A/\lambda_0^l)\mathcal T_0^{nz-l}\big).
\]
This function is holomorphic for \(\operatorname{Re}z>q/n\), bounded by \(e^{H_T(q)}\) there. In fact the bound on the entire half-plane follows by splitting the exponent at \(q/2-l\) into a Hilbert–Schmidt pair. The first factor satisfies
\[
       \| (A/\lambda_0^l)\mathcal T_0^{q/2-l}\|_{\rm HS}^2
           =\operatorname{Tr}\big((A^*A/\lambda_0^{2l})
                                     \mathcal T_0^{q-2l}\big)
           \le e^{H_T(q)} ,
\]
where the trace has nonnegative **integer** kernels dominated by the ordinary ones. This last calculation works for both parities. Use \(\mathcal T_0^{nz-q/2}\) as the other Hilbert–Schmidt factor. Holomorphy follows by spectral expansion on compact subsets, as in §23.1.

On the entire real segment \(1\le z\le2\), use \(n\) instead of \(q\) in this last splitting. Retaining one of the two event insertions, the squared norm of the first factor is bounded by \(e^{H_T(n)}\mu(E)\) for the given event \(E\). The other squared norm is at most \(e^{H_T(n)}\). Thus the bound relative to \(e^{H_T(q)}\) there is \(\sqrt{\mu(E)}\). In particular there is **no grid spacing error** in this propagation argument.

For clarity, analytic propagation from that segment to \(t/n\) costs only a power of \(\delta\) in the reciprocal exponent. Start at \(x=3/2\), and repeatedly move left by \((x-q/n)/32\), stopping with a shortened last move at \(t/n\). At every current \(x\), suppose a bound \(b_0\le1\) holds on the real interval of radius \((x-q/n)/64\) about \(x\) for \(f/e^{H_T(q)}\). For any point of the next interval use (151) on a disk of radius \(3(x-q/n)/4\) around that point. It stays in the half-plane and the old real interval lies within its inner eighth. The length of the old interval relative to the radius is fixed. Thus the new bound is \(C b_0^\theta\), capped at one, with a common \(0<\theta<1\). The initial interval lies in \([1,2]\), and the number of steps is at most \(C(1+\log(1/\delta))\). The multiplicative constants stay bounded by the geometric sum of powers of \(\theta\) in their logarithm. Since \(\nu_t(E)=f(t/n)e^{-H_T(t)}\), this proves
\[
           \nu_t(E)\le C e^{H_T(q)}\mu(E)^\gamma,
                       \qquad \gamma\ge c\delta^C .
\]
For the event where the interval density ratio exceeds \(e^u\), \(\mu(E)\le e^{-u}\). Integrate the resulting positive log tail using the bound one up to \((H_T(q)+\log C)/\gamma\). This gives (161).


### 26.2. A local positive reference with an entropy bound

**PROVED.** Use a sufficiently late level \(j\), \(b=b_j,\ d=d_j,\ V=(Pd)^4\), and the cube law \(\mu_j\) of \(X=U_j\). The following powers of \(b\) are independent of the periods and cutoff. We construct a probability \(\lambda_j\) with these properties:

* Its log density relative to Haar is a sum of finite-range terms, with range and total sup norm per anchor at most \(b^C\), plus a constant. Keep the short terms of §12.2 and the tails (67a) up to a cutoff \(b^C\). The additional terms are zero if there is no exceptional plaquette of §9.2 within \(b^C\) of their anchor.
* For any probability \(\xi\) on the cube variables, or just on any subset of them with the reference laws also projected onto that subset,
\[
          D(\xi\|\lambda_j)
             \le b^C\{ D(\xi\|\mu_j)+ V e^{-b^2}\}.               \tag{162}
\]
This includes projections onto subsets in the block tree gauge. It includes applying the same conditional channel to both reference measures and taking projections, with \(\xi\) on the resulting variables.

In (162) the term \(V e^{-b^2}\) will be divided among bands, so the estimate does not require small total error on arbitrarily large volumes. For \(j=N\) take the bare law itself. Below we give the construction otherwise.

We record a counting observation for use twice. Suppose a grid of cells of side between \(W\) and \(2W\), \(W\le b^C\), is given, with at most \(b^C\) possible mark locations assigned to each grid cell. The grid uses maximum-distance adjacency as in §9. For any \(k\) specified distinct locations assume a probability bound \(e^{-H^\eta k}\) for simultaneous marking, with fixed \(\eta>0\). For a fixed \(\epsilon>0\) call a connected set of \(s\) grid cells dense if it contains at least \(\epsilon s\) marks. Use \(L=\lceil b^4\rceil\). Let \(K_{\rm bad}\) count grid cells in the union of all dense connected sets with
\[
                            L\le s\le c_0 L
\]
where \(c_0\) is a sufficiently large fixed constant, larger also than twice the maximum grid degree plus four. Then
\[
                    \log\mathbb E e^{K_{\rm bad}/b^C}
                                     \le V e^{-2b^2}.             \tag{163}
\]
Indeed take a maximal disjoint collection among the dense sets in this size range. Their \(O(L)\)-cell-radius neighborhoods cover the union, so its size is bounded by \(C L^4\) times the number chosen. For any fixed \(a\) disjoint sets the probability they are all dense is \(\le e^{-c H^\eta La}\), by the joint mark bound and the choice of at most \(b^{O(1)}\) possible positions per cell, using \(\log b=o(H^\eta)\). More explicitly select \(\lceil\epsilon s\rceil\) positions in each set, with at most \((e b^C/\epsilon)^{\lceil\epsilon s\rceil}\) choices. There are at most \(V C^{c_0 L}\) choices of a single connected set in the range by a tree traversal. Sum over unordered disjoint collections, dividing the ordered bound by \(a!\), with \(e^a\) for the exponential moment after taking \(C\) in (163) sufficiently large. The resulting exponential series gives (163). With a fixed enlargement of the radius or with a polynomial multiplicity per cell, increase the power in (163). The same proof works on subregions and for disjointly monitored parts of a single grid.

Delete marks in the indicated union. In the remaining pattern every connected set of size \(s\ge L\) has fewer than \(\epsilon s\) marks, by the connected partition argument of §20.1. For precision, break a spanning tree into subtrees of size between \(L\) and \(1+\deg_{\max}(L-1)\) by repeatedly choosing a deepest eligible vertex. Add any final remainder of size \(<L\) to a neighboring removed subtree. Empty remainders need no assignment. This property works deterministically also for patterns obtained by taking the union of two mark lists before deletion.

Apply this with §9's two grids, larger side \(W\) as there, marks the exceptional **small cells**, assigned by their centers, and \(\epsilon=1\). The probability estimate is (43). The decision to retain each particular mark is local, within radius \(O(WL)\). We need a version of the gas expansion allowing deletion of just part of a marked component. Perform the repair of §9.3 using the **original** marked pattern, obtaining \(U^0\). From \(U^0\) restore the original links belonging to retained small cells, meaning all links contained in at least one such cell. Call the result \(U^*\). It differs from \(U\) only on links of deleted marked cells. Thus
\[
              |\log g(U)-\log g(U^*)|\le b^C K_{\rm bad}           \tag{164}
\]
by (41), with the powers accounting also for cell multiplicities.

Group the retained small cells into components by joining centers at distance at most \(10M\), with \(M\) the small cell parameter of §9.3 (sides between \(M\) and \(2M\)). In restoring any selection of these components from \(U^0\), every plaquette that changes is within one lattice unit of a restored cell. No such plaquette or incident flag vertex can be affected by two different components, by the separation of centers. The flags therefore split as the union of the individual sets for the restored components, even though a plaquette at the edge of a deleted cell need not be healthy after a neighboring restoration. Changing the activation of \(k\) small cells costs \(\le b^C k\) in the logarithm by (41). These are exactly the activation properties used in (44)–(47). In the proof there, take the enlarged component neighborhoods to include these possible boundary flags and the bounded repair range in units of \(M\). A label inventory meets precisely the required component list when its flags are restored. Changing a component affects its label value only if a restored link or queried flag can be read. The enlargement still has at most \(O(M^4)\) sites per small cell, and a network through \(k\) cells of such components still has cost \(O(Mk)\) by the specified adjacency. Thus the estimates of §9.4 and (49) apply unchanged up to constants. One can also regard the activation universe as all original cells with the restoration operations just defined on the retained list. No smallness of a gas divided by an arbitrary signed subsum is needed.

The increments of \(\log g(U^*)\), in the order of first cells as in §20.1, now have **uniform** locality up to an error \(\exp(-c L)\) per cell on the whole configuration space. Here are details on the bounds in this use of §20.1. All retained components have \(O(L)\) small cells and diameter \(O(W L)\), by the traversal and sparsity bound there, with the adjacency constant \(10\) absorbed. A larger fixed multiple of \(WL\) covers the local deletion decision and repair as well as the common geometry needed for cancellation. For inputs agreeing on this enlarged neighborhood, the comparison of two increments by the two-color argument of §20.1 uses matching retained components in its inner part. Any uncanceled network spans distance at least a fixed large multiple of \(WL\); on its connected set of \(s\ge L\) large cells the number of retained centers in the two colors together is at most \(2s\). Thus its total label cover number is at least \(c Ws/B\) by (47). Choose \(W\) a sufficiently large power of \(b\) throughout, accommodating the constants of (49) and the new adjacency. The sum of relative errors is then at most \(\sum_{s\ge L} C^s e^{-c W s/B}\), proving the assertion. The unretained cells do not occur as vertices of these networks; their only role in values is through the local repair and retention decisions. All comparisons apply to either the presence or the absence of an increment at the anchoring small cell, which is locally determined.

Take a local version of each increment by extending the input outside its read box by identities and computing that increment there. This is measurable by the choices in §20.1, bounded by \(b^C\), and zero if no original marked cell occurs near the anchor. The sum has error at most \(C V e^{-c L}\) for the repaired logarithm. Truncate the explicit tails with sup error at most \(V e^{-3b^2}\), increasing the power in the range cutoff in (67a). Subtract \(b^C K_{\rm bad}\) from the approximating log density, with \(C\) at least as large as in (164), and subtract also the uniform approximation error. The first subtraction is a sum of local terms vanishing away from exceptional plaquettes, since membership in the dense union is local. The resulting **unnormalized** density is positive, bounded above by the original, and the log loss is bounded by
\[
                        b^C K_{\rm bad}+C V e^{-3b^2}.
\]
Normalize it to define \(\lambda_j\). Since the normalizing integral could only decrease, this last bound is also an upper bound on \(\log(d\mu_j/d\lambda_j)\). By (159) and (163) it proves (162) for full data. For the projected or extended experiment lift \(\xi\) by using the original conditional of all missing variables under \(\mu_j\) with its channel. The entropy relative to this original experiment is exactly the given one. Apply the same log bound to the lift, then project. This proves (162) in all the stated versions.


### 26.3. Sharing the entropy cost over many different bands

**PROVED.** We give the step estimate for a time window on the cube. Observation positions below are in level-\(j\) sites and the spatial directions are full. Use the block tree variables of §12.1. Let \(\Lambda_i\) be disjoint time bands of these site variables, with a further band of link observations \(A_i\) well inside each of them. At each \(\Lambda_i\) let \(Y_i\) be the next coarser link observations for a band covering \(A_i\), with the following margins:

* The \(\Lambda_i\)'s are separated from each other and from the ends of the window by at least \(d^{1/2}\).
* All the finer inputs of \(Y_i\), in tree variables, are inside \(\Lambda_i\), with disjoint seeds for different bands. Every coarse link based within \(4d^{1/2}\) of \(A_i\) is observed in \(Y_i\). The raw inputs for \(A_i\) are inside \(\Lambda_i\) with margin at least \(4d^{1/2}\).

Margins may be increased by fixed factors. A window can be widened to include tree blocks needed for its boundary reads. Let \(Z\) be the remaining level-\(j\) tree data in the window outside the union of the \(\Lambda_i\)'s. Use the matching-cube joint law of the tree variables and the indicated \(Y_i\)'s as reference, and let \(\xi\) be any probability on these variables of relative entropy \(R\) with respect to it. Then
\[
                  \sum_i I_\xi(X_{A_i}; Z\mid Y_i)
                          \le b^C (R+V e^{-b^2}).                 \tag{165}
\]
One can include all \(Y_l,\ l\ne i\) in the second argument of each information on the left. The estimate will be used with many different translations of a single arrangement. We emphasize that the right side has no factor for the number of bands.

To prove the estimate, give the positive reference \(\lambda_j\) the same observation channel. Conditional on \(Z\) and all the \(Y_i\)'s its laws on the strips are independent, each given by the local density in the strip with the exterior fixed and multiplied by the likelihood of its own \(Y_i\). Indeed there is no common factor between different strips, and all reads of any touching factor are inside the window by the margins and the polynomial in \(b\) ranges. Marginalization outside the window preserves these conditional kernels. This applies in the tree variables as the gauge changes are local with the block range, and does not require the artificial reference to be gauge invariant. Write \(E_i=(Z,(Y_l)_{l\ne i})\), and \(K_i(\cdot\mid E_i,Y_i)\) for this strip kernel. By (162), conditioning and entropy relative to a product,
\[
 \sum_i D_i\le b^C(R+V e^{-b^2}),\qquad
 D_i=\mathbb E_\xi D\big(\xi(X_{\Lambda_i}^{\rm tree}\mid E_i,Y_i)
                                       \,\|\,K_i(\cdot\mid E_i,Y_i)\big). \tag{166}
\]
In fact the joint conditional entropy against the product equals this sum plus the entropy against the product of the actual conditional marginals. The notation \(X^{\rm tree}\) includes the site gauge variables.

For each \(i\) take two independent samples of \((E_i,X^{\rm tree}_{\Lambda_i})\) under \(\xi\) **given \(Y_i\)**, with the actual marginal of \(Y_i\). The two exteriors need not agree. As comparator keep the same law of \(Y_i,E_i^1,E_i^2\) and use the two independent reference kernels with these exteriors. We may add auxiliary variables generated from the same conditional law given the pins in each experiment. The relative entropy against this comparator is \(2D_i\).

The exchange estimate we prove in §§26.4–26.5 is that the two actual samples can be transformed, keeping \(Y_i,E_i^1,E_i^2\) fixed, **exactly swapping** the reads \(X_{A_i}\), with resulting entropy against the same comparator at most
\[
                    2D_i+e_i,\qquad
             \sum_i e_i\le b^C(R+V e^{-b^2}).                     \tag{167}
\]
Here and below constants in the powers may increase. Given (167), project onto \(Y_i,E_i^1,E_i^2\) and the first inner reads after the exchange. Their new conditional law given those variables is the original conditional on \(Y_i,E_i^2\). The reference conditional depends only on \(Y_i,E_i^1\). Since the two exteriors are independent given \(Y_i\), the projected entropy is at least \(I_\xi(X_{A_i};E_i\mid Y_i)\). Indeed insert the intermediate law \(\xi(X_{A_i}\mid Y_i)\) in the log ratio; the other term is an average of nonnegative entropies. Summing proves (165) from (166)–(167).

### 26.4. Exchange with prescribed boundary values

**PROVED.** We construct the transformation for (167). In this subsection a defect or a mark refers to data of the two actual samples for one strip, with the common \(Y_i\). It is important that we only charge events of **single samples** when estimating expectations; the conditional distribution given atypical pins is not assumed to be regular.

Abbreviate \(r_0=d^{1/2}\). In the strip use (67) for the non-tree links with the reference filled in from the common pins as before. Use the quadratic form of §12.2 restricted to the strip variables, extending variations by zero. This can be done by constructing the form with only these pins and taking the principal submatrix, so it still has (68). All needed regular origins near the region of sign changes below have their full data and squares. Corrections near the strip boundary will never vary. Add independent Gaussian \(y\)'s as in §12.3 with the resulting strip precision \(K'\) given the pins. This is done under the two measures in the entropy comparison, leaving the relative entropy unchanged.

We modify the shears in (70) so every exchange is legal even on a very dense set of defects. In the initial orthogonal interchange of the two vector halves in that formula, arrange the input product domain so the half sent to the \(x\)-positions lies in the product of principal balls and the other half is unrestricted. This is just an interchange and sign change. In each shear of one half by the other, with off-diagonal operator \(B'\), use on a target color vector \(a\)
\[
                       a\longmapsto a+\chi(a)\,(B' h(v))_a .
\]
Here \(v\) is the unchanged half, \(h\) clips each vector radially at \(b^{1/5}\) (or use a smooth radial clipping equal to identity up to that radius and bounded by twice it), and \(\chi\) is one on \(|a|\le b^{1/3}\), zero on \(|a|\ge2b^{1/3}\), smooth with gradient \(O(b^{-1/3})\). The subscript denotes the corresponding vector row. The row sums in §12.3 are \(H^{o(1)}\). Thus at fixed sources the perturbation in this target vector has Lipschitz constant less than \(1/2\) at late levels. The map is bijective by the contraction iteration for its inverse, identical outside that larger ball and preserving the principal ball whenever the target uses one, since its radius there is of order \(\sqrt b\). The logarithm of the absolute Jacobian determinant is a sum of bounded local terms by the triangular form in the two halves and the fixed vector dimension. Forward and inverse still have range \(H^{o(1)}\), since each inverse target solve uses only that output vector and the specified sources. Use smooth clipping for the change of variables. Denote the final input variables by \(z\) as before.

On neighborhoods with \(z\) of size at most \(H^{1/4}\) this construction is exactly the linear one locally, with the needed fixed enlargements for all three shears. Conversely if \(x,y\) are \(H^{1/16+o(1)}\) in the corresponding neighborhood the inverse is the linear inverse there, by solving the steps backwards using uniqueness. Large target coordinates beyond \(2b^{1/3}\) are left unchanged by every targeting of that half. In particular the singular log chart Jacobian near the boundary of the principal ball contributes a constant two-copy sum under exchanges, since in that region the input coordinate after the orthogonal interchange is exactly the output. More formally one can subtract from the log Jacobian of each \(x\) its value at the corresponding input after that interchange. This subtracted expression has constant pair sum, and the remaining difference is bounded, using smoothness and positivity near identity for the coordinates that can change. The vector formula applies separately to each non-tree coordinate; site gauges are left in independent Haar reference coordinates.

Give one common sign to the sites at distance \(\le r_0\) from the inner band, and fix the signs at distance \(\ge 2r_0\) to be plus. Use individual signs elsewhere. A minus sign interchanges the \(z\) and gauge data of the two samples at the site, a plus sign leaves them fixed. The common sign will be called the inner sign and the fixed region the outer region. The change from one inner sign to the other swaps all the desired reads, regardless of the intermediate signs, by the finite ranges and the common reference. The product of Lebesgue and Haar reference measures in these coordinates is invariant under all these operations. All densities are positive off null sets for every assignment. We only need to consider sign-dependent terms. All their neighborhoods, enlarged by any fixed power of \(b\) used below, are well within the region of common pins. Terms involving different fixed boundary values cannot read a variable sign. For terms depending on a group of tags the details are given below.

Make an exchange-invariant defect list on sites within \(3r_0\) of the inner band. Mark a site defect if a block of \(z\) of either copy there has norm \(>H^{1/4}\), or a coarse plaquette there has chord \(>H^{1/4}/\sqrt b\), using embedded bases. With all short ranges enlarged as in §12.4, choose \(D=H^{o(1)}\) accounting also for the modified shear maps. On every sign assignment, all origins with no nearby defect have the regular estimates of §12.2. In particular any exceptional plaquette for the local gas approximation within the sign-dependent region is near a defect, by (67). The same proof as for (71) gives the one-copy witness estimate under the original cube law with the auxiliary Gaussians, now using the inverse observation just made for small \(x,y\). It works jointly on the disjoint monitored parts of all the strips, using one original cube sample and conditionally independent Gaussian auxiliaries for the different strips. Indeed the covariance norm of the block diagonal auxiliary Gaussian is still \(H^{o(1)}\), the pin noises are independent, and separated fine plaquettes use the original cube chessboard estimate. We will only use the bound for polynomial-size grid cells, for which the witness count per grid cell is \(b^{O(1)}\) as in (71).

Here is the precise form of the interactions needed. The logarithm of the comparator pair weights as a function of the signs has the following description, modulo constants.

1. There are weak terms with radii \(D\) and total sup norm per anchor \(\le b^{-1/3}\), and the tails of (67a) enlarged by \(D\) and truncated at a power of \(b\). They are even under the simultaneous exchange of all their reads, allowing an outer fixed site as a read.
2. Additional terms are localized within polynomial-in-\(b\) distance of defects. They can be treated as **strong**, joining all sites in the indicated neighborhood deterministically. More explicitly each such neighborhood is attached to a defect and has radius at most \(b^C\), and a term for a connected family of these neighborhoods is allowed if it is unchanged upon reversing the signs on all of them together, when none touches the fixed outer region. All such terms can be removed at a specified set of defects, with the remaining neighborhoods still having this structure, at log cost at most \(b^C\) per removed defect plus
\[
            J_i=b^C\sum_{v,\ {\rm copies}} |z_v|^2
                                                 1_{\{|z_v|>b^2\}}. \tag{168}
\]
Here one may sum over all strip sites. The cost means uniform absolute change up to a sign-independent constant. All choices of which terms to remove use only the common defect list and geometry.

To verify item 1, repeat the subtraction of the local quadratic forms in §12.5. For the modified map, first separate
\[
      x^*Kx+y^*K'y
       = z^*(I+R_{\rm mat})z+
         \big[(x^*Kx+y^*K'y)-(L z)^*\operatorname{diag}(K,K')(L z)\big],
\]
with \(L,R_{\rm mat}\) as in (70). Split the bracket by the local matrix entries. Each contribution with a sign-dependent neighborhood free of defects in the required enlargement vanishes, since the map there is the linear one. The remaining contributions have polynomial bounds per anchor except for the squared-coordinate tails in (168), by the matrix bounds, the bounded shear increments and \(2|a b'|\le a^2+|b'|^2\). This is also a valid bound on the exceptional contributions of \(R_{\rm mat}\). The identity quadratic term has constant pair sum. Regular terms from the original costs after quadratic subtraction have (69). Where linear terms in \(x\) are dropped, the two-copy sum is constant on those regular neighborhoods because the map there is linear. The modified shear Jacobians are one there. These estimates give item 1, including the unchanged tail bound. The exceptional short terms are bounded as in item 2 by the explicit cost bounds and the chart subtraction. All the extra log terms of §26.2 have polynomial ranges and bounds and vanish away from exceptional plaquettes, hence away from defects after another polynomial enlargement. For any such scalar term that can be nonzero, associate it to a nearby defect by a fixed geometric tie rule, including its whole sign read set in the neighborhood. Evenness follows from exchanging copies on those reads.

For the pin likelihood, pull out the regular smooth predictions exactly as in §12.5 for all pin anchors where the defect-free test applies. In the remaining sum over independent frame tags and conditional predictors, each exceptional observed bond near a variable sign is near a defect. It reads a bounded patch of range \(\le D\), including its two frame centers. To remove such a bond, omit its group-noise likelihood in **both** samples, costing \(O(b)\) in log variation per bond including normalization, by the uniform upper and lower bounds on each noise density. The predictor then sums to one. Any frame unused by remaining bonds also sums to one. The remaining factors break up according to incidence at shared frame sites, whose locations are included in the neighborhoods. If a connected group continues to a bond in the fixed zone, the chain of overlapping neighborhoods first reaches the fixed outer region. It can be joined to that region there. Otherwise its two factors are unchanged under simultaneous exchange on the whole group, by exchanging the two tag sums. This handles also the possibility of zero probabilities for individual tag choices. It proves item 2 with the stated removal rule. In these descriptions, terms anchored sufficiently far in the fixed region can simply be left fixed, pulling out any smooth bonds in a further \(D\) margin so the incidence description at the interface applies.

Finally, the expected sum of the costs in (168) in the actual pairs is at most \(V e^{-2b^2}\) for late \(j\), increasing the constant if necessary. Each original \(x\) is bounded by \(C\sqrt b\), and each input after the inverse is a permutation with signs of \(x,y\) plus bounded increments \(O(b^{1/5}H^{o(1)})\). Conditional on **any** pins the Gaussian variance bound gives this tail, including the polynomial factors. The strips are disjoint. No moment assumption under \(\xi\) is being used here.


### 26.5. A multiplicative bound on the price of the exchange

**PROVED (completion of (167)).** Use a new grid of side in \([\Xi,2\Xi]\), with \(\Xi\) a sufficiently large fixed power of \(b\), much larger than all ranges in §26.4, including the truncations. In each strip mark grid cells containing a monitored defect. Grid cells are assigned by site, with a fixed choice on shared boundaries. We can use one grid for all strips, since the monitored regions are well separated. Only marks from the strip under consideration need be used for an individual exchange. In a **single** original cube sample with pins and auxiliaries, use the one-copy tests. The probability of marks on \(k\) specified different cells of that grid is \(\le e^{-H^\eta k}\) for some \(\eta>0\), by §26.4's witness estimate, selecting a fixed fraction of separated cells. Increasing \(\Xi\) by fixed powers costs \(O(\log b)\) per witness in that proof.

With the two lists together, remove the strong terms associated to all defects in grid cells in any dense set of (163), with threshold \(\epsilon>0\) sufficiently small and \(L=\lceil b^4\rceil\). Use the specified removal rule of §26.4. Call the number of these grid cells \(K_i^*\), counting even unmarked ones in that union. For each pair it is bounded by the sum for the two single samples with threshold \(\epsilon/2\), since any such dense set is dense for one of the two lists at that threshold. The sum of expected costs obeys
\[
                   \sum_i \mathbb E K_i^*
                         \le b^C(R+V e^{-2b^2}).                   \tag{169}
\]
Indeed the single-sample sets for different strips are in disjoint bands, and the sums for a full sample are bounded by the whole-grid count under the smaller threshold, since including other strips' marks can only enlarge that count. Each sample in the experiment for strip \(i\), averaged over pins, has the original \(\xi\) marginal on that strip with its auxiliary. For the estimate of the sum we can use **one** \(\xi\) with all these auxiliaries, comparing to the matching cube with the same channel. Its entropy is \(R\). Apply (159) and (163). This proof of (169) does not need joint control of auxiliary samples taken with different pin conditionings. At most \(b^C\) defect sites are associated to any grid cell.

The residual strong terms join sites only within the specified neighborhoods of the remaining marked cells, with chains through overlaps allowed. A deterministic connection to the outer region can use neighborhoods touching that region. The remaining marked cells have density \(<\epsilon\) in every connected grid set of size at least \(L\). We show that at fixed site data the total residual sign weight for either inner sign is at least
\[
                        \exp[-C|\Lambda_i| e^{-2b^2}]              \tag{170}
\]
times the weight for the other, where \(|\Lambda_i|\) is measured in fine sites. The exponent \(2b^2\) can be increased to \(3b^2\) below. This is a multiplicative estimate, so the area of a strip can be arbitrarily large.

Use the expansion of each weak weight \(w_a>0\) into a constant \(\inf w_a\) and the nonnegative remainder. An occupied remainder joins its whole read ball. Given the signs these choices are independent, with occupancy probabilities bounded by \(\min(1,2\|\log w_a\|_\infty)\) after dropping any constant log offset, since \(1-e^{-u}\le u\). The deterministic joins are always present. This construction also applies to an absolutely summable list by truncation, or by independent uniforms and finite expected number occupied. For configurations with no connection from the inner to the outer region, reverse the signs of the inner connected component, wiring the inner sites together. This preserves each occupied and deterministic factor: a factor involved is reversed in all its reads and cannot reach the fixed sites. The unoccupied factors are constants. Thus the no-connection weights for the two inner signs are equal. The probability of no connection given either sign is bounded below by the same probability using the independent majorants, by conditioning on all signs. It remains to lower bound this latter probability.

We detail the spatial estimate, since a uniform *additive* error with prefactor the whole volume would be insufficient. Call a grid cell random-bad if a path of occupied **weak** balls from that cell reaches distance \(\Xi/4\) from the cell, using lattice maximum distance. We may include a fixed small enlargement, for example \(\Xi/100\), in the starting cell. Use only intersections of the balls, with the starting site or endpoint included. Empty locations outside the strip carry no such balls. A single ball has radius \(<\Xi/100\) by our choice of \(\Xi\). Thus these events can be tested using independent majorants anchored in a fixed grid neighborhood, by stopping at the first exit. Their probabilities are at most \(e^{-b^4}\) after choosing the power in \(\Xi\) large enough. Indeed the weak-ball part of §12.7, with its \(L_*=\lceil H\rceil=b^{o(1)}\) grid and (74), bounds this event for a fixed starting site by \(C e^{-c\Xi/L_*}\). One follows an intersecting chain to the first exit, selects disjoint balls as there, and the sum of their radii is at least \(c\Xi\). The connected \(L_*\)-grid count and exponential Markov for (74) then apply. The radius and norm bounds are the same as there, and truncation of the tails only improves them. Sum over at most \(C\Xi^4\) starting sites. Consequently the probability that any prescribed \(u\) distinct cells are random-bad is at most \(e^{-c b^4 u}\), by selecting a fixed fraction with disjoint determining neighborhoods.

Here and in testing this path property use geometric sites for the two wired regions, before identifying the sites of each. A connection is witnessed by a path from some inner site to some outer site, stopped at the first outer contact and started at the last inner contact. It does not use wiring to move inside the corridor. Such a path gives a connected grid set with at least \(c r_0/\Xi\) cells, rooted within a bounded number of grid cells of an inner site, in which the fraction of random-bad or remaining marked cells is at least a **fixed** positive constant. To justify the count, fill deterministic joins by paths within a fixed grid distance of their marks, breaking up any overlapping family into its local joins. A weak component of diameter at most \(2\Xi\) that occurs on a path with deterministic joins is within a bounded grid distance of an incident deterministic join (use a simple path through the components). If there are no deterministic joins, a component this small cannot span the corridor. For a weak component of larger diameter, either all its sites are within a fixed grid distance of a random-bad cell, or it has diameter at most a fixed multiple of \(\Xi\). More explicitly, if the diameter exceeds \(10\Xi\), from each visited site one can reach a point of the component at distance \(>5\Xi\) from that site, hence the cell of that site is random-bad. Components of diameter at most \(10\Xi\) use the previous bounded-distance argument with that constant. These arguments apply also at the two ends of the path. Thus one can take the grid cells of a geometrically connected path, adjoining bounded-length grid paths to witnessing marked or random-bad cells. Each witness accounts for at most a fixed number of cells by bounded grid distance. This proves the assertion, with constants independent of \(\Xi\). Outer-boundary incidence of a tag group uses a chain of its individual neighborhoods, as in §26.4, so cannot make an unaccounted jump.

Now \(r_0/\Xi\gg L\). Choose \(\epsilon\) below half this fixed fraction. Connected-set counting with the stated joint probability bound gives, from any specified possible starting cell, probability at most \(C e^{-c b^4 r_0/\Xi}\) of a connecting path starting there. For this argument consider paths without the terminal wiring until contact at the ends. The events of **no** path starting at each such cell are decreasing in independent Bernoulli variables, so their intersection has probability at least the product of the individual probabilities. To see the inequality for two decreasing functions, condition on all but one bit, use the nonnegative covariance of two monotone functions of that bit, and iterate on the conditional means; apply this successively to products of indicators. Infinite lists follow by truncation. Using \(\log(1-x)\ge-2x\) for small \(x\ge0\) and at most \(C|\Lambda_i|\) starting cells proves (170).

Returning the removed terms, the ratio of the two original total weights on this sign orbit, for inner sign minus versus plus, is therefore bounded in absolute logarithm by
\[
                  b^C K_i^*+C J_i+C|\Lambda_i| e^{-2b^2}.         \tag{171}
\]
All three bounds may be taken exchange invariant. In (168) this follows by summing over both copies and using the \(z\) coordinates. No assumption on the exterior values of the two samples has entered the ratio estimate.

To finish (167) we explain precisely how to use this ratio without a freeness or conditional-density issue. At fixed \(Y_i,E_i^1,E_i^2\), the comparator has the indicated positive density \(p\) on the pair of transformed strip variables relative to an exchange-invariant reference. Average it over the subgroup of intermediate sign exchanges (inner sign plus). Denote the result by \(p_+\); if \(U\) denotes the inner interchange, the corresponding minus average is \(p_-=p_+\circ U\). Formula (171) bounds \(|\log(p_-/p_+)|\) at almost every input. Start with the actual pair, apply a uniformly random subgroup element, then \(U\), and finally resample within the subgroup using probabilities proportional to \(p\) as in §12.5. The first operation cannot increase entropy if the reference is also averaged, giving reference \(p_+\). The second maps this reference to \(p_-\). Comparing instead to \(p_+\) costs at most the expectation of (171) by the density identity for entropy. The last operation sends \(p_+\) to \(p\), by change of variables in the finite sum, and cannot increase entropy. Neither subgroup operation changes the intended inner reads. Thus the output has exactly the exchange stipulated in (167), and the error in entropy is at most the original expectation of the right side of (171). Integrate in the fixed data. By (168), (169) and disjointness, these errors sum to at most \(b^C (R+V e^{-b^2})\). This proves (167), hence (165).


### 26.6. Applying the step estimate on a shorter torus

**PROVED.** Use \(t\) divisible by eight, \(t/n\in[\alpha_0,1]\) as in (161). Take a bare window of length \(\le t/3\) about the time range from 0 to \(s=t/8\), with room on both sides. On this window of the shorter torus apply the same local channels as in the matching cube, using the grid centered at 0. In spatial directions there is exactly the same period. We require only observations whose whole finer input cones lie in the window. The local block rules, including all parameters, are those for \(P,N\), independent of the period used to sample the bare input. The entropy cost against the cube for any such observations together is at most \(R_*\) by (161). Translation of the reads and their grids by any allowed common coarse step within this construction preserves their law, by translation invariance of the shorter bare law and the local channel symmetries. In particular the argument does not require a coarsest grid dividing \(t\).

Fix \(\sigma=1/4\), and choose a sufficiently late \(m\le N\). About each of \(0,s\) take at level \(j\ge m\) a time band of half-width \(w_j=d_j^{-\sigma}\) in **physical** units, using link bases within that distance. The spatial links at bare times \(0,s\) are included at the top. Let \(I_j\) be the mutual information of the two bands under this local shorter experiment. Denote the finer bands at one step by \(A,C\) (also used for their link variables), and the coarser ones by \(Y_A,Y_C\). Their actual joint distribution is well defined from the common tower in the window. By projection and the chain rule,
\[
 \begin{split}
  I_j &\le I(A,Y_A;C,Y_C)\\
      &\le I_{j-1}+ I(A;C,Y_C\mid Y_A)
                              + I(C;A,Y_A\mid Y_C).
 \end{split}                                                       \tag{172}
\]
For example expand first with \(Y_A\) and \(Y_C\), obtaining \(I(Y_A;C\mid Y_C)\) in place of the last term, then enlarge its second argument.

We claim each added term is bounded by
\[
           \frac{b_j^C}{c_{\alpha_0}P d_{j-1}^{\sigma}}
                  \{R_*+(P d_j)^4 e^{-b_j^2}\}.                   \tag{173}
\]
Indeed translate the entire two-band pattern by \(k_j\) different common displacements on the \(j-1\) grid in an interval of length \(t/(64d_N)\) in physical units. Space the displacements by at least \(10 w_{j-1}\) and at most \(12 w_{j-1}\), possible by rounding upwards for late levels. Then \(k_j\ge c_{\alpha_0}P d_{j-1}^\sigma\). Both enlarged groups and their input buffers lie inside the window, choosing it, for instance, from approximately \(-t/16\) to \(t/4\) in bare times. The bounds on \(R_j\) of §1 allow the margins since \(R_j=O((1+J(j+1))/d_j)\) and \(w_j\gg R_j\). Use small inward rounding of the window if needed.

For the first added term center the strips \(\Lambda_i\) in (165) at the translates of the **first** band, taking half-width \(2w_{j-1}\) in physical units. Observe the corresponding translates of \(Y_A\). All its finer inputs are inside this strip including the tree-gauge reads. Its coverage exceeds the first finer band by at least
\[
               (1-3^{-\sigma}) w_{j-1}d_j-O(l_{j-1})
                           \gg d_j^{1/2}
\]
in finer sites. The same margins hold for the other requirements of (165), using \(b_j=\bar\beta+g_G\log d_j\) and S. The translates of \(C\) and of all finer inputs for \(Y_C\) are in the **common exterior** \(Z\). The latter pins can be generated from those inputs by a channel with independent seeds, so conditional information with them included is bounded by that with \(Z\). All tested information terms for the translates are identical. Use (165) with \(R\le R_*\) and divide by \(k_j\). For the other added term center the disjoint strips instead at the translates of the second band and repeat the argument. This proves (173). No assumption that the two fine bands are Markov separators for one another is being made.

At the bottom of this comparison,
\[
                         I_m\le C b_m^C P^3 d_m^4 .
\]
For \(m<N\) the number of reads of one band is at most \(C P^3 d_m^4\), and the last independent noise gives conditional density bounds exponential in \(C b_m^C\) per link, including conditional on the other distant band. Compare its likelihoods conditional on finer data and integrate. At \(m=N\) use the bounded variation of the bare energy in those links. Summing (173), and using \(d_{j-1}\ge d_j^{1-o(1)}\) by S, gives
\[
       H_T(t)\le C_{\alpha_0}
       \left[P^3 b_m^C d_m^4+
                   \frac{R_*}{P d_m^{\sigma/2}}\right]             \tag{174}
\]
by (160), (172) and projection. Indeed the sums of \(b_j^C/d_{j-1}^{\sigma}\) are \(O(d_m^{-\sigma/2})\) by geometric growth, and the volume terms after division by \(P\) sum to \(O(P^3)\) since \(b_j\) grows linearly in \(\log d_j\) with positive slope. This is where the gain from many disjoint bands matters.

### 26.7. The sublinear recursion

**PROVED (completion of (158)).** Put \(h_*(t)=1+H_T(t)/P^3\) just for this calculation. There exist constants \(C,C'\) and \(0<\theta<1\), depending on the fixed lower fraction, such that
\[
                    h_*(t)\le C\delta^{-C'} h_*(q)^\theta           \tag{175}
\]
when \(t,q\) satisfy (161) and \(8\mid t\). To see this put \(U=1+R_*/P^3\). Take the first permissible \(m\) with \(d_m\ge U^{1/12}\), using \(N\) if there is no such index before or at \(N\). For sufficiently late starting index, \(d_{m+1}\le d_m^{6/5}\) and \(b_m^C\le C d_m\), by S and the calendar. Thus \(b_m^C d_m^4\le C U^{1/2}\), increasing a constant for the first index. If the threshold is not reached at \(N\), (160) and the bottom bound alone suffice. Otherwise the second term of (174) divided by \(P^3\) is at most \(C U^{1-\sigma/24}\), since \(P\ge1\). Equation (161) gives (175), for example with \(\theta=1-\sigma/24\). All indices used may start at a fixed sufficiently late one depending on \(\alpha_0\). We only need \(N\) at least that large.

Fix \(\alpha\) in (158), set \(\alpha_0=\alpha/2\), and start at \(t_0=8\lfloor\alpha n/8\rfloor\). For \(0\le i<k=\lfloor(\log_2 n)/2\rfloor\) take
\[
          t_{i+1}=t_i-8\lfloor c_\alpha 2^{-i} n/8\rfloor
\]
with \(c_\alpha>0\) sufficiently small compared with \(\alpha\). For large \(n\) all times lie in \([\alpha_0 n,n]\) with fractional decrements between \(c_\alpha 2^{-i}/2\) and \(c_\alpha 2^{-i}\), and \(t_{i+1}\ge9t_i/10\). Take logarithms and iterate (175). It gives
\[
       \log h_*(t_0)
           \le C_\alpha'\sum_{i<k}(1+i)\theta^i
                                       +\theta^k\log h_*(t_k).
\]
The last logarithm is \(O_\alpha(\log n)\). Indeed (160) and the bare one-link bound give even \(H_T(t_k)\le C\beta n^3\) from the number of spatial links at a single time, and \(\beta=O(1+\log n)\) by the band. The last term therefore tends to zero and the sum is bounded. Monotonicity gives (158) at the real time \(\alpha n\).

### 26.8. Consequences

**PROVED.** The common-coupling qualification in (147) and its extension in §25.5 can be dropped. In (149), by monotonicity of pressure,
\[
    n^4\big[h(n/2,2n,n,n)-h(n,n,n,n)\big]
             \le 2 H_T(n/2)-H_T(n)\le C P^3                     \tag{176}
\]
by (158). This is the required bound on diagonal transfer. Thus with the frozen cube parameters of §4, for **each sufficiently large represented time period**, fixed spatial shift and the full spatial slabs, the TV tends to one jointly in the spatial sizes and the cutoff, with no restriction on their relative growth. Together with (19), this also gives the spatial limit uniformly over \(N\ge m\): a violating sequence either has a subsequence with a single cutoff or one with cutoffs tending to infinity.

Also (158) bounds \(\log\sum_i p_i^\alpha\le C_\alpha P^3\) in §14's notation. This statement uses more than the log moments there and does not follow by just summing those moments. For (107) it gives \(D(t/2,t)\le C P^3\) at \(t=n\) without a second represented period. A pressure *bootstrap to different cube sizes* still needs care if their assigned couplings are different. For instance an input about the actual law at \(P\) need not be an input for the coupling at \(2P\). The area bound in (158) by itself does not make the right side of (1) small.


## 27. A quantitative test at finite cutoff for the fixed shift

**PROVED (SU(2), S).** We can quantify the failure on rectangles. In the convention of §4 put \(M_0=\lfloor L_x/(8P)\rfloor\), taking \(x\) the direction of the fixed shift, \(L_y,L_z\ge P\), and \(L_x\ge8P\). For sufficiently late fixed \(m\), sufficiently large \(P\) and \(N\ge N_0(m)\), there are constants \(C,c>0\) with
\[
 \boxed{\quad d_{\rm TV}(q_{(L_x,L_y,L_z);P,N},S_2q_{(L_x,L_y,L_z);P,N})
       \ge 1- e^{C(P+Y+D(n/2,n))}\big(M_0^{-c}+e^{-cn}\big) .\quad} \tag{177}
\]
Here \(Y=n^4[h(n)-h(n,L_xd_N,L_yd_N,L_zd_N)]\) and \(D\) is the decrement of §18. All sizes need only fit the indicated grids. In particular the exponential prefactor is at most \(\exp(C' P^3)\) by (103), (158). Along rectangles with the cutoff removed first, a spatial side of order \(P\exp(C''P^3)\) for sufficiently large \(C''\) already suffices for TV tending to one as \(P\) grows. The prefactor with the actual pressure differences can be much smaller. The estimate has no useful consequence at spatial length \(P\) for the cube question.

The main refinement is a finite-difference argument. We will use the estimates on actual grids, including the bound on the maximal difference order. In particular this proof of joint-limit separation can be used in place of the analytic-orbit limit of §§25.2–25.4.

### 27.1. Small high differences on the rectangle

**PROVED.** Use the same bare conditional test \(F\) and \(D_0=F(0,w)F(h,w)\) as in §25.3, for each \(4r\le h\le h_*=\lfloor 7P d_m/16\rfloor\). Translated centers at any bare times are defined by translation of the input functions. For this section \(U_s\) translates in normalized time, with \(ns\) integral. Let \(W\) be the average of \(D_0\) at \(M_0\) consecutive translates by \(P\) in \(x\). It can also be any convex combination of such averages at spatially translated origins. Put \(E_*=1+Y+D(n/2,n)\). For every fixed \(B_1>0\) there exist small fixed \(a_1,a_2>0\), independent of \(P,N\), such that
\[
 \big\|(1-U_s)^k W\big\|_2\le
             e^{C E_*-B_1 k}+2^k M_0^{-1/2},\qquad
   1\le k\le a_1 n,\quad k|s|\le a_2,\quad ns\in 2\mathbb Z .      \tag{178}
\]
Here and below constants can be enlarged uniformly over fixed finite choices in the construction. The norm is under the actual bare rectangle law.

The off-diagonal terms in the square of this norm for a single average obey (157) with two copies and the indicated time differences inserted. Each pair fits in a strip of length less than \(L_x d_N/2\) by the choice of \(M_0\). For the matching-cube calculation use the same reference centers and spatial origins as in §25.3. Equation (149) has bound \(e^{D(n/2,n)}\) by monotonicity as in (176). Estimates here use the first inequality comparison there to \(D\), before bounding it by \(C P^3\).

We detail the two changes to the proof of (154).

* To separate coincident projections move the \(j=1\) copies by \(u(e_y+e_t)\) and the \(l'=1\) copies by \(v'(e_z+e_t)\), using §25.3's three binary indices. These moves keep the spatial \(x\)-coordinates unchanged. Use **two separate intervals** \(I_1,I_2\) near small generic positive \(u,v'\). They can be chosen strictly within the inner eighths of the analytic disks in the corresponding directions so that the single copy \((0,0,0)\) is separated in \(x\pm t\) from all the others throughout their product. For the copies with \(i=0\) avoid the congruences \(u,v',u+v'=0,\pm H_0\) modulo one. For the ones with \(i=1\) use the original spatial gap. The projection gaps for coherent motion of the \(j=1\) group in \(y+t\) persist for all small \(v'\); those for the \(l'=1\) group in \(z+t\) persist for all small \(u\). These are one-variable applications of §25.1 with the other variable at a real grid position. The reference-center argument and finite cover of §25.3 work with these choices and with all displacements of order \(a_2\) below. They require only a fixed lower bound on \(N\) so that the finitely many strip divisors are available, and a sufficiently large \(P\) for the support and rounding margins.
* At real grid positions in \(I_1\times I_2\) take the \(k\)-th pure time difference on the singled-out copy. Write \(U_s=U_+ U_-\) there as two commuting displacements of size \(s/2\) in the directions \(e_t+e_x,e_t-e_x\). Both are integral on the lattice by the parity assumption. Use the identity
\[
 (1-U_+U_-)^k
    =\sum_{a=0}^k\binom{k}{a}(1-U_+)^a U_+^{k-a}(1-U_-)^{k-a}.
\]
In each summand leave the **larger** of the two difference orders unexpanded. For the resulting one-direction difference of order \(b'\ge k/2\), §25.1 on a fixed disk and Cauchy's derivative bound give \(e^{D(n/2,n)}(C k|s|)^{b'}\), by the iterated integral of the derivative. The other differences have simply translated the copy by a small amount. Expanding all other copies' differences as well, we obtain a bound \(e^{D(n/2,n)}C^k (C k|s|)^{k/2}\) for the full signed product on that grid rectangle. On either full complex disk for a coherent move, with the other parameter on its real grid, the bound for the signed product is \(2^{8k} e^{D(n/2,n)}\).

To propagate to zero, use the interpolation proof of (151) with nodes **on the grid**. For \(2\le p\le c_1 n\) one can choose \(p\) of them in the specified interval with adjacent spacing at least half the equally spaced one, by rounding in a slightly smaller interval. Thus after dividing by the disk bound, smallness \(b_0\) on these grid points gives bound \(C_I^p b_0+3^{-p}\) at zero. This is the same factorial estimate as there. Apply first in \(u\) for every permitted grid value in \(I_2\), then in \(v'\) at \(u=0\). To get any specified bound \(e^{-B_2 k}\) relative to the disk bound at the end, choose \(p_2\) an integer multiple of \(k\) sufficiently large to make the last remainder at most \(e^{-B_2 k}/3\). Then choose \(p_1\) a sufficiently larger multiple to make \(C_{I_2}^{p_2}3^{-p_1}\le e^{-B_2 k}/3\). Take \(a_1\) small enough for both node counts, and \(a_2\) so small that the first bound on the grid product, including \(C_{I_2}^{p_2} C_{I_1}^{p_1}\), gives the remaining third. This uses no hypothesis on interpolation at nonintegral physical placements.

Now take \(B_2\) large enough for (178), allowing for the \(2^{8k}\), the power \(1/4\) in (157) and the square root in the norm. The \(M_0\) diagonal terms cost at most \(2^{2k}/M_0\) in the square. This proves (178), also for the convex combinations by the triangle inequality.


### 27.2. Time invariance to a quantified accuracy

**PROVED.** For any bare time reflection \(\Theta\) on the rectangle (axis at a site or between sites), and either open half \(\mathcal H\) in the reflection, (178) implies
\[
  \operatorname{dist}_{L^2}(W,L^2(\mathcal H))
        +\|W-\Theta W\|_2+\sup_{ns\in\mathbb Z}\|W-U_sW\|_2
          \le \eta,\qquad
       \eta=e^{C E_*}(M_0^{-c}+e^{-cn}).                            \tag{179}
\]
Use strict interiors for the test spaces, leaving the links crossing a reflecting plane out. The constants can change between such bounds.

Here are the details. Test against a real unit vector \(v\) orthogonal to \(L^2(\mathcal H)\) and let \(f(t)=\langle U_t W,v\rangle\) on the normalized time grid. On some interval of fixed positive length all the translated inputs fit strictly in \(\mathcal H\), so \(f=0\) there. This uses \(h/(P d_m)\le7/16\), with the support margin \(O_m(1/P)\). Differences of \(f\) at any starting point obey (178) by translation invariance.

We use the elementary fact that for a string \(f_0,\ldots,f_{2k}\), with \(|f_j|\le b_0\) for \(j<k\) and \(|\Delta^k f_j|\le b_1\) whenever defined, one has
\[
                            |f_{2k}|\le C_0^k(b_0+b_1).
\]
In fact the degree \(<k\) Newton polynomial uses initial differences of order \(a<k\) bounded by \(2^a b_0\) and binomial coefficients \(\binom{2k}{a}\). Subtract this polynomial and sum the \(k\)-th differences \(k\) times from zero initial data, costing at most \(\binom{2k}{k} b_1\). This gives an absolute \(C_0\).

Choose \(B_1>4\log(2C_0)+4\) in (178) and then fix a sufficiently small \(\ell>0\) compared with \(a_2\) and the initial zero interval length. Extend a bound \(b_0\) on an interval of length \(\ge 5\ell\) a distance \(\ell/2\) past one end as follows. For each new grid point use it as the last term of the preceding string with step an **even** number of fine steps, of normalized size in \([\ell/k,2\ell/k]\), taking \(k\le c_2 n\) for sufficiently small \(c_2\le a_1\). All first \(k\) terms lie inside the original interval. The new bound is
\[
                 C_0^k(b_0+ e^{C E_*-B_1 k}+2^k M_0^{-1/2}).
\]
This reaches both parities of target points because the initial bound held on the entire interval. At most a fixed number \(J_0\) of extensions covers the circle. Choose the successive orders \(k=2^{J_0-i}k_0,\ 1\le i\le J_0\), with \(k_0=\lfloor c_3\min(n,\log M_0)\rfloor\) and \(c_3>0\) sufficiently small. If \(k_0<1\) enlarge the constant and use the trivial bound. In the recurrence a term at order \(k\) is amplified by at most \(C_0^{2k}\) including the remaining extensions. The choice of \(B_1\) absorbs this for the first error, and taking \(c_3\) small absorbs it and \(2^k\) into \(M_0^{1/4}\) for the second. This proves the first estimate in (179) by Hilbert space duality.

The estimate applies to either half, so \(W-\Theta W\) is within twice this error of the subspace on one half. If \(u\) is odd and \(v_0\) belongs to that subspace, reflection positivity gives \(\|(1-\Theta)v_0/2\|\le\|v_0\|/\sqrt 2\). Equivalently \(|\langle u,v_0\rangle|\le\|u\|\|v_0\|/\sqrt2\), so the distance of \(u\) to the subspace is at least \(\|u\|/\sqrt2\). Reflection positivity for these functions follows by the transfer argument of §16.3 (first on functions strictly inside the half). This proves the second estimate; composition of two reflections gives the last one. In particular no conditioning on the empirical averages was treated as preserving positivity exactly.


### 27.3. Quantitative propagation of the short signal

**PROVED.** Average over a consecutive \(x\)-string of \(M_0 P d_m\) level-\(m\) sites, and over the transverse sites \(D_\perp\) of §16.3. Use \(\operatorname{av}_w\) for this spatial average, and put
\[
                      W_h=\operatorname{av}_w F(0,w)F(h,w).
\]
It is a convex combination as in (178), by separating the \(P d_m\) offsets in the string. All the \(W_h\)'s therefore satisfy (179). With \(s_0=8r\), there is a fixed \(c_0'>0\) so that
\[
                \Pr(W_{s_0}<c_0')\le C(\eta+e^{-c M_0})           \tag{180}
\]
for large enough \(M_0\). To check this take the \(2M_0\) full tiles of side \(P/2\) in the string, and use their averages including the time interval of (94). The failure bound (95) from (157) applies to any indicated subset since the string fits in half the \(x\)-circle. Thus as in §16.3 the chance that the tile average is below \(c_*/2\) is at most \(e^{-c M_0}\) for large \(P\). This holds for each translation by a level-\(m\) offset in the tile width. Average over these offsets. By Markov's inequality the chance of more than a fixed small fraction of the offsets failing the bound is \(O(e^{-c M_0})\). Taking the fraction small enough, the offset average is \(\ge c_*/4\) otherwise. The offset average of the central \(x\)-subintervals differs from the full consecutive average by \(O(1/M_0)\), by counting, or by translating the ends by at most one tile width. Finally the additional time average differs from \(W_{s_0}\) in \(L^2\) by at most \(\eta\) by (179). This gives (180) for a smaller threshold.

Choose \(0<\zeta<1/4\) below, and let \(g\) be a function of \(W_{h_*}\) equal to one for arguments \(\le\zeta\), zero for arguments \(\ge2\zeta\), with linear interpolation. Put \(p=\mathbb E g^2,\ C_h'=\mathbb E[g^2 W_h]\). For any of the open halves we can replace \(g\) by a function there of values in \([0,1]\) at \(L^2\) cost at most \(\eta/\zeta\): apply the same Lipschitz function to the conditional mean approximation of \(W_{h_*}\). And \(\|\Theta g-g\|_2\le\eta/\zeta\) by (179). Applying time reflection positivity with this half-measurable replacement gives
\[
 \begin{split}
 C_h'&\ge-C\eta/\zeta,\\
 (C_h')^2&\le C_{h-1}' C_{h+1}'+ C\eta/\zeta
                               \quad(4r<h<h_*).                   \tag{181}
 \end{split}
\]
For the first use reflection through the midpoint of the tests and sum the inequalities for the individual \(w\)'s. For the second use the two-by-two positive matrices for centers \(0,-1\) and reflection \(t\mapsto h-1-t\) in level-\(m\) times, multiplying both test functions by the **same** replacement. Sum these matrices over \(w\) with the averaging weights. Each entry differs from the corresponding \(C_{h-1}',C_h',C_{h+1}'\) by \(O(\eta/\zeta)\): the product of the replacement and its reflection differs from \(g^2\) in \(L^1\) by at most \(3\eta/\zeta\), and (179) allows the common time shifts of the \(W\)'s. The entries are bounded by one, which proves (181) by the determinant inequality. The support margins are those in (97). Also
\[
           |C_h'|\le p,\quad C_{s_0}'\ge c_0' p-C(\eta+e^{-c M_0}),
                   \qquad C_{h_*}'\le 2\zeta p.                    \tag{182}
\]

Here are details of the resulting scalar estimates. There is \(K\), depending only on the fixed mesh and constants, for which taking \(\zeta=e^{-KP}\) gives
\[
                   \Pr(W_{h_*}\le\zeta)\le p
                         \le e^{C P}(\eta+e^{-c M_0})^{1/2}.       \tag{182b}
\]
Indeed assume \(p>0\) is larger than the asserted upper bound with a sufficiently large constant in the exponent. Then \(a_h=C_h'/p\) has \(|a_h|\le1,\ a_{s_0}\ge c_0'/2\), and \(a_{h-1}a_{h+1}\ge a_h^2-\epsilon\), \(a_h\ge-\epsilon\), with \(\epsilon=C\eta/(\zeta p^2)\) for an enlarged \(C\). Fix \(A>1+\log(2/c_0')\). Choose \(K\) so that \(2e^{-KP}<e^{-2A(h_*+1)}\) for large \(P\), possible since \(h_*\le P d_m\). The assumed lower bound on \(p\), enlarging its exponential constant after choosing \(K\), ensures \(\epsilon\le e^{-8A(h_*+1)}\).

Starting at \(s_0\), the product inequality forces the previous and next entries positive whenever \(a_h\ge e^{-2A(h_*+1)}\), since each has magnitude \(\le1\) and negative parts \(\le\epsilon\). In this range
\[
     \log a_{h+1}-\log a_h
       \ge \log a_h-\log a_{h-1}- 2\epsilon e^{4A(h_*+1)}
\]
by \(\log(1-u)\ge-2u\) for small \(u\). The initial difference is \(\ge -A\), and through \(h_*\) the total decrease of the differences is \(<A\). Induction gives \(a_h\ge e^{-2A(h-s_0+1)}\) through \(h_*\), justifying the range used. This contradicts (182). It proves (182b).


### 27.4. The separating event

**PROVED (completion of (177)).** Use the observed \(B\)'s to form
\[
    M(v)=\operatorname{av}_w B(0,w) B(h_*,w+v),\qquad
    T_{\rm obs}=M(u)-M(-u),\qquad u=d_m e_x.
\]
As in §16.3 choose a common time origin to fit both tests strictly in the requested slabs. For \(v=u,2u\), the second moment of \(M(v)-M(-v)\) is \(\le C_m/M_0\) by the skew-adjoint argument of §4.4. Indeed first use the consecutive \(x\)-average at a fixed transverse site, dropping nonpositive cross terms once the support windows are disjoint in that direction. There are only \(O_m(1)\) overlapping offsets per site and the string is shorter than half the circle. Then use Jensen in the transverse sites. The variance of the error in replacing the average of \(F^{\rm obs}(0,w)F^{\rm obs}(h_*,w)\) by \(W_{h_*}\) is likewise \(O_m(1/M_0)\) by the centered seed estimate of §16.3. Its mean is zero. Finally moving the ends of the average by \(2u\) costs \(O_m(1/M_0)\) deterministically. Thus
\[
          2M(0)-M(2u)-M(-2u)=W_{h_*}+O_{L^2}(C_m/\sqrt{M_0}).
\]
Under the shifted comparison \(T_{\rm obs}\) is \(M(2u)-M(0)\) on the original process (up to the convention discussed in §4.4), hence it equals \(-W_{h_*}/2\) up to the same \(L^2\) error. The event \(|T_{\rm obs}|>\zeta/4\) has probability at most \(C_m/(M_0\zeta^2)\) before the shift, and at least \(1-p-C_m/(M_0\zeta^2)\) after it by (182b) and Chebyshev. Use (179), (182b) and \(\zeta=e^{-KP}\) to get (177), adjusting \(C,c\). For bounded \(M_0\) the asserted lower bound can just be made nonpositive. This proof uses the entire spatial extent available to the test; no growing number of separated subexperiments was assumed independent.


## 28. If the cube estimate holds, the other spatial shifts are constrained too

**PROVED (conditional implication).** Here are finite-volume consequences of the original target. They address a possible loophole in using just one half-period shift. This shift is blind to even momentum indices on that particular cube. Using the hypothesis in **two** transfer directions gives more than the power or limiting control in (27) for tests of limited spatial extent. The first part of this section needs just §1 and bare Wilson transfer. The later TV consequence uses (39), (102) for the represented field.

Set \(L=Pd_m,\ b_*=L/2,\ \delta=d_{\rm TV}(q,S_2q)\). Use level-\(m\) lattice units throughout this section. There exist absolute \(c_0,c_1>0\) with the following property, for sufficiently large \(P\) at fixed \(m\), uniformly in \(N\). Let the real tests \(F,G\) have absolute bound one. Require all the endpoints read by \(F\) to lie in
\[
                |t|\le c_0 L,\qquad |x|\le c_0 L
\]
for one spatial direction \(x\), with **no** restrictions in the other two directions. Require those of \(G\) to be in \(|t-b_*|\le c_0 L\), with no spatial restrictions. Then
\[
 \boxed{\quad
   |\mathbb E[(F-\tau_v F)G]|\le C \delta^{c_1}
       \quad\text{for every displacement }v\text{ along }x,\quad
       \text{and also for }v\text{ along time with }|v|\le c_0 L .
       \quad}                                                       \tag{178a}
\]
The time conclusion can be used along a chain of translated placements with suitable margins. We use \(c_0=1/1024\) for definiteness. No variance or density bound depending on the cardinality of either support occurs.

### 28.1. Forcing a flat middle of the reflected correlation

**PROVED.** Define \(C(j,z)=\mathbb E[F\,\tau_{je_t+ze_x}\theta_t F]\), with \(\theta_t\) reflection about time zero. The arguments of §5 hold with supports growing as here: the interval lifts have half-width at most \(2 c_0 L\) in coarse units for large \(P\), including the §1 buffers and rounding. Thus \(C(j,0)\) is nonnegative and convex on the integer interval \([L/100,99L/100]\), by the positive sum of exponentials in (18) for a reflected insertion. The expansion also gives Cauchy–Schwarz for the form
\(\mathbb E[F_1\,\tau_{je_t}\theta_t F_2]\)
on tests in a common time window with both lifted gaps positive.

Let \(O=F-\tau_{b_* e_x}F\). Its reflected correlation about time at \(b_*\) is at most \(4\delta\), by the TV hypothesis at that very separation. Here and below the observed law at the other orientations is obtained by simultaneous signed axis symmetries. The two endpoint values at \(j=\lceil L/100\rceil,\ L-\lceil L/100\rceil\) are bounded by four. Log-convexity on both sides therefore gives
\[
         |C(j,z)-C(j,z+b_*)|\le C\delta^{c_2},
                       \qquad L/16\le j\le 15 L/16               \tag{179a}
\]
with some absolute \(c_2>0\), for every \(z\). Indeed the difference is half the corresponding form on \(O,\tau_{z e_x}O\), controlled by its value at zero spatial displacement as in (26). For \(\delta=0\) use the same interpolation with an arbitrarily small positive upper bound.

At \(z=b_*\) the **two tests are in opposite \(x\)-slabs**, for every \(j\). Thus the original hypothesis with \(x\) as the separating direction and time as the shifted direction gives
\[
                 |C(j,b_*)-C(j+b_*,b_*)|\le 2\delta .
\]
Together with (179a) this gives
\[
               |C(j,0)-C(j+b_*,0)|\le C\delta^{c_2},
                        \qquad L/16\le j\le 7L/16 .                \tag{180a}
\]
This step uses no time symmetry of \(F\).

A convex sequence \(f(j)=C(j,0)\) satisfying (180a) has oscillation at most \(C'\delta^{c_2}\) throughout \([L/8,7L/8]\). To see the constants explicitly take the four points \(a,b,a+b_*,b+b_*\), with \(a=\lceil L/16\rceil,\ b=b_*-a\). The three successive secant slopes \(s_1,s_2,s_3\) are ordered, with first and last intervals of length \(l=b-a\) and the middle one of length \(v=2a\). We have \(|ls_1+vs_2|, |vs_2+ls_3|\le C\delta^{c_2}\). Therefore \(0\le s_3-s_1\le 2 C\delta^{c_2}/l\) and all three slopes are \(O(\delta^{c_2}/L)\). Inside each interval convexity gives the upper bound by the secant line, and extension of a neighboring secant line gives the lower bound. This proves the oscillation assertion. We have obtained it about **either** of the two axes, by interchanging their roles.

### 28.2. Arbitrary spatial displacements

**PROVED.** In direction \(x\), let \(C_x\) denote the reflected correlation of the same \(F\) about the \(x\) axis, with no transverse displacement. For an integer \(u,\ |u|\le L/32\), and \(L/4\le z\le3L/4\), the reflected quadratic form at \(z\) on \(F-\tau_{u e_x}F\) is
\[
                    C_x(z)-2C_x(z-u)+C_x(z-2u).
\]
It is bounded by \(C\delta^{c_2}\) by the oscillation estimate. The enlarged common window still has two positive gaps here. By Cauchy–Schwarz against the appropriately reflected other insertion (which may have any time translate), this gives
\[
               |C(j,z)-C(j,z-u)|\le C\delta^{c_2/2}.
\]
For precision in the \(x\) form the other test can be taken to be \(\theta_x\tau_{j e_t}\theta_t F\). It has the requisite small \(x\)-extent; a time translate does not affect this. Boundedly many increments now compare every \(z\) in that middle half to \(b_*\). For \(z\) outside it, \(z+b_*\) modulo \(L\) lies in the middle half, and (179a) applies. Thus
\[
             |C(j,z)-C(j,0)|\le C\delta^{c_2/2}
                     \quad (L/8\le j\le 7L/8,\ \text{all }z).     \tag{181a}
\]
The adjustment at integer endpoints uses \(4\mid L\).

Use time Cauchy–Schwarz at \(b_*\) on \(F-\tau_{v}F\) and \(\theta_t\tau_{-b_*e_t}G\). For spatial \(v\) the first quadratic form is the sum of the two differences in (181a) with opposite displacements. For a time displacement of the stated size use the second difference as in the first paragraph of this subsection, now along time. The other quadratic form is at most one. This proves (178a), for example with \(c_1=c_2/4\). In particular the power loss is independent of the mesh and of the period. The use of the second transfer direction requires the small extent in that direction on just **one** side of the covariance.


### 28.3. A TV consequence charging the boundary of the smaller test

**PROVED (SU(2), S).** Let \(A\) be a set of links whose endpoints satisfy the two extent restrictions of (178a) with \(c_0/2\). Let \(B\) be the whole band for \(G\) in that result. For an allowed \(v\) compare the law of \((X_A,X_B)\) to that of \((X_{A+v},X_B)\), identifying reads by translation. For \(m\) sufficiently late and fixed, some \(p,c,C>0\) depending on \(m\), and every \(K\ge1\), their TV distance satisfies
\[
  d_{\rm TV}\le C P^4 e^{-cP}
             + C K^{1/2}\delta^{c_1}
             + C K^{-p}\exp\!\big(C b_{\rm cut}(\alpha)\big),       \tag{182a}
\]
where in \(b_{\rm cut}\) of §17 take \(A\) versus **all** of its complement, with the fixed positive \(\alpha\) from (102). Thus if the target holds at this \(m\), every such translation is forgotten exponentially in TV for \(b_{\rm cut}(\alpha)\le c_{m,\kappa} P\) with a sufficiently small positive coefficient. For instance the smaller array can be a four-dimensional box of side a sufficiently small multiple of \(P^{1/3}\) in level-\(m\) steps. Its volume can grow faster than \(P\).

Indeed let \(D\) consist of the other links inside a \(c_0 L/4\) enlargement of \(A\), using distances to the endpoint set and allowing a one-step rounding. By (39) we may regenerate \(X_A\) by its conditional law given \(X_D\), independently of \(X_B\), at the first error in (182a). Use also the translated prescription; the complement of \(A,D\) contains \(B\) in either geometry. Let \(\sigma\) be the marginal law on \(A\) and \(u(a,D)\) the density of that conditional against \(\sigma\). It is the same function of translated reads by symmetry. By (102) and projection,
\[
                 \int u(a,D)^{1+p}d\sigma(a)\,d\mu_D
                          \le e^{C b_{\rm cut}(\alpha)}.
\]
Truncate to \(u_K=\min(u,K)\). The cost on either integral of a test of magnitude one is at most the last term in (182a). For such a joint test \(J(a,B)\), the regenerated and truncated test is the Hilbert inner product of \(u_K(\cdot,D)\) and \(J(\cdot,B)\) in \(L^2(\sigma)\). Their norms are bounded respectively by \(K^{1/2}\), by integrating the density, and one. Apply the sign construction of (129) to the two laws of \(D,B\), using (178a) to bound their scalar product-test difference. The translated \(D\) is tested by exactly the same function; use separate padding axes as in (145). This proves (182a). For the stated exponential consequence take \(K=\exp(c_1\kappa P)\) after taking account of the limsup. For a box, sum the exponential by layers from the boundary as in (103). The boundary cost in this argument prevents applying (182a) to the whole observed slab.


## 29. A pressure comparison also when several sides are shortened

**PROVED (SU(2), S).** The estimates in §§15 and 26 admit a joint extension. For any fixed \(0<\alpha<1\), at the bare coupling of the represented cube \(n=P d_N\), **every** rectangular Wilson system with integer sides \(s_i\ge\alpha n\) satisfies
\[
          \boxed{\qquad n^4 |h(\mathbf s)-h(n)|\le C_\alpha P^3 .\qquad}   \tag{183}
\]
Here \(P\) is sufficiently large, uniformly in sufficiently high \(N\), and \(h\) has the meaning of §7. In particular this gives estimates for cubes and rectangular boxes **smaller** than the one with the represented history, at exactly its coupling. For a transfer with transverse sides \(s_1,s_2,s_3\ge\alpha n\) it gives
\[
       H_{T_{\mathbf s}}(\alpha n)\le
                C_\alpha P^3\,\frac{s_1s_2s_3}{n^3}.               \tag{184}
\]
The answer at the surface scale \(P^3\) still has the growth problem explained after (176).

A seam in one transverse direction prevents applying (161) to the full cross section. The proof uses local boxes and separates each from remote data by a shell. One can make the **same geometric shell** narrower and narrower with increasing mesh index. At any one index there are many disjoint choices for this shell. The entropy cost can thus be divided by a large factor at each finer step, as it was for time bands in (173). This requires the step estimate also for testing *tags* and in the presence of frozen data. We prove the needed version.

### 29.1. A local version of (165) with tested tags

**PROVED.** Fix \(j\) as in §26, and work in fine sites at this step, \(d=d_j,\ r_0=d^{1/2}\). Use a window of level-\(j\) tree variables in the cube, including site gauges. We can take the entire cube. Include the observations of any collection of \(Y=U_{j-1}\) bonds and of step tags \(\Gamma_j\), provided all their input neighborhoods in those tree variables lie in the window. In specifying these neighborhoods include both incident frame patches for each predictor tag. The reference is the cube experiment on these variables. Let \(\xi\) be an arbitrary law on them of relative entropy \(R\) against that reference. Missing tags may always be added using the reference conditional if an enlarged list is needed only on the right hand side of a data processing bound.

Let \(A_i\) be sets of positions and \(\Lambda_i\) any surrounding regions of tree variables. Require \(\Lambda_i\) to contain the \(6 r_0\)-neighborhood of \(A_i\), and the \(\Lambda_i\)'s to be at distance at least \(r_0\) from each other and from the complement of the window. Let \(Y_i\) be disjoint lists of observed bonds based in the respective \(\Lambda_i\)'s which include **all** coarse bonds within \(4r_0\) of \(A_i\). Take these lists with their input neighborhoods in their own \(\Lambda_i\). A deterministic subset \(J_i\) of the tree variables in \(\Lambda_i\) may be frozen. Use the same notation for the observations of that subset. Write \(D_i^0\) for any of the following data together at positions in \(A_i\): raw links, tree variables, and observed tags of this step. For any predictor tag tested include its two frame tags as well, allowing the corresponding one-block margin. One may project these extra observations away.

Let \(E_i\) contain the following data:

* the window's tree variables outside the union of the \(\Lambda_l\), and \(J_l\) for \(l\ne i\),
* all observed \(Y\) bonds except \(Y_i\),
* any common list of observed tags at distance at least \(3r_0\) from **every** \(A_l\).

Then
\[
                   \sum_i I_\xi(D_i^0;E_i\mid Y_i,J_i)
                           \le b^C(R+V e^{-b^2}).                 \tag{185}
\]
This also holds for sublists of the indicated external observations. Distances allowing additional \(O(l_{j-1})\) margins for tag endpoints cause no change if the given gaps are increased slightly.

Here is the proof, specifying the changes to §§26.3–26.5. Generate all relevant tags and pins also in the \(\lambda_j\) experiment of (162). Include among the common distant tags, by enlarging the experiment if necessary, every frame and predictor tag used for the observations at distance \(\ge3 r_0\) from all \(A_l\), as long as its full patch is available. In this enlargement it suffices to include the tags used in generating the indicated bonds and tag observations, so these patches are available by the window condition. Given the tree data outside all regions, all \(J_l\), all observed bonds and these distant tags, the free interiors including their tested tags have a product conditional law under this reference. Indeed the finite-range terms of the reference and the individual factors of the tag-and-noise likelihood touching one interior have all their reads in the window, and read no other interior. Tag variables not fixed which enter these factors are also specific to that interior, since any such tag lies within \(3r_0\) of some \(A_l\) and the actual tag patches have range \(o(r_0)\). The conditioning is the common collection \((Y_i,J_i,E_i)\) written from the viewpoint of each \(i\). As in (166) the sum of the mean divergences of the actual conditional interior marginals from these kernels is \(\le b^C(R+V e^{-b^2})\). Here the interior variables include their tested tags, and we may integrate out all other unfixed tags.

For each term take a pair given \(Y_i,J_i\), keeping the two possibly different \(E_i\)'s fixed in the sign comparison. Use the principal submatrix on the free non-tree coordinates in \(\Lambda_i\) as in §13.1, constructing the matrix with the common \(Y_i\) only, and the modified shears of §26.4. Check also the frozen non-tree logarithms for the \(H^{1/4}\) bound at the monitored positions. In each copy the defect bound on the reference cube is the one in §26.4. For frozen logarithms use the first two witnesses of §12.4, which bound them directly there. For free ones and the auxiliary variables the inverse-map argument works on the principal subspace. Its Gaussian covariance bound and the ranges are unchanged up to the same uniform upper bounds. For (169), each single-copy experiment has the original \(\xi\) marginal for that strip and its pins, including the frozen reads. Thus we still use only one \(\xi\) with auxiliaries for the expectation bound on all the strips. In particular (185) takes the average also over \(J_i\). As in §13.1 the full local quadratic subtractions on a regular neighborhood give a free-free form, a linear term with common coefficients and a constant. On that neighborhood the sum of the linear terms is invariant since the modified map is the linear map there. In a defect neighborhood the frozen logarithms are bounded by \(C\sqrt b\) and their terms obey the same polynomial bounds. Frozen site gauges are simply kept fixed.

Assign the **tested** tags of the pair the inner sign, interchanging them when it is minus. This is a measure-preserving operation for the two counting references together. We justify the sign comparison in the possible presence of zero tag probabilities. All masses of tested frame tags, and those of tested predictors given their two tested frames, have constant product in the two copies. Their whole fine read neighborhoods, including the tag data in the case of a predictor, are swapped together since their conjugate positions in the two copies have the same frozen data and common pins. The corresponding fixed outer tag masses which use only fixed outer tags as inputs are also constant. The terms just mentioned can be dropped on feasible orbits. For any fixed outer predictor using an unfixed frame, that frame and all of its input neighborhoods are in the fixed-sign region, at distance at least \(3r_0-O(D)\) from \(A_i\). Group these outer mass constraints with the corresponding frame sums. In particular the feasibility of all hard mass constraints is independent of the intermediate signs. To see this directly, with all group likelihoods removed, frame weights are independent and every unspecified predictor sums to one. Constraints from tested tags are internal to the exchanged set. Those from fixed distant tags involve only fixed-sign data. Restoring the group likelihoods preserves the support since every noise density is positive. Thus the domain of positive density at the fixed exteriors is invariant under the exchanges, up to the Haar chart null sets.

On that domain the same regular likelihood factors as in §26.4 can be pulled out. In particular a smooth observed bond whose tags are specified uses the same predicted value as on an unspecified tag. The remaining bonds are grouped by frame incidence. A tested frame may be treated as fixed inside its sum and moved with the inner swap. Whenever such a frame value is used by one of the remaining likelihoods influenced by a variable sign, include its site in the corresponding defect neighborhood. Its sign is already the inner sign. Outer fixed constraints touch only the outer region and group up there. Deleting a likelihood still costs \(O(b)\) in log variation, because this estimate compares the same tag sum with and without a uniformly positive bounded factor, irrespective of which tags are specified. The remaining dependencies in the tag sums can be joined through shared frames exactly as in §26.4. Indeed any constraint between two otherwise free frames from an observed predictor has both frames fixed in the tested case, and lies in the fixed region in the distant case. Such a constraint cannot make a jump through the variable-sign corridor. This proves the same weak and strong term description and removal bound (168).

The geometric estimate (170) used only the distance \(r_0\) between inner and outer regions and the number of possible starting cells. Use the inner neighborhood of radius \(r_0\) of \(A_i\) and the outer set at distance at least \(2r_0\), with the intermediate sites free to exchange. Thus (169)–(171) apply verbatim in these geometries. In the last orbit operation of §26.5 one can take all density ratios on the invariant positive domain, since the actual law is absolutely continuous there. It swaps \(D_i^0\) including its tags. Projecting as in (167), this time with the common data \((Y_i,J_i)\), proves (185).


### 29.2. The local entropy cost of changing several periods

**PROVED.** Fix \(a>0\) small compared with the \(\alpha\) of (183), for instance \(a=\alpha/4\). For \(a\le v\le1\) use
\[
           M(v)=1+\frac{n^4}{P^3}[h(\lfloor vn\rfloor)-h(n)]\ge1 ,
\]
where one length in \(h\) means a cube. Take \(a\le v-\delta<v\le1\), \(0<\delta\le a/100,\ \delta n\ge 100\). Use a rectangle with sides between \(vn\) and \(n\), with its **bare** law at the represented coupling. Write \(u=aP/10^4\) in physical units. Its law on a box of radius at most \(100u\), embedded also in the matching cube, has entropy relative to the matching cube marginal bounded by
\[
                    R_0=C_a\delta^{-C_a}P^3 M(v-\delta).            \tag{186}
\]
Joint application of the same channel to the box preserves this bound. The box may wrap a coordinate origin provided it is taken in a local lift. In particular the claim applies to any local data generated by the forward tower inside such a box, with the alignment chosen to agree with the matching cube.

Indeed lengthen each of the up to four shortened directions to \(n\) in succession. For a current length \(t\) to be increased, take \(q=t-\lfloor \delta n/2\rfloor\) and denote the current transverse volume by \(B'\). For its transfer, positivity and monotonicity give
\[
 \begin{split}
  H_T(q)&\le 2H_T(q)-H_T(2q)=2qB'\,[h(q,\text{transverse})-h(2q,\text{transverse})]\\
        &\le 2n^4[h(\lfloor(v-\delta)n\rfloor)-h(2n)]
                                      \le C P^3 M(v-\delta)
 \end{split}
\]
by (103). The event estimate in the proof of (161) holds in this direction for these transverse sizes, since its proof used only the one-direction transfer. The box fits well inside an interval of length \(t/3\). Thus each probability is bounded by \(C\exp(C P^3 M(v-\delta))\) times the next probability to a power \(\ge c_a\delta^{C_a}\). Composing at most four such inequalities gives the same form with changed constants. The density-tail integration after (161) proves (186). We have not used a triangle inequality for relative entropy.

### 29.3. A transmission estimate on a smaller cross section

**PROVED.** Keep these length conditions. For now assume the three transverse sides are multiples of \(d_N/d_m\) for a sufficiently late \(m\le N\). Call the remaining side \(t\), with \(8\mid t\). Then
\[
       H_{T_{\rm trans}}(t)
                   \le C_a\left(P^3 b_m^C d_m^4+
                                     \frac{R_0}{P d_m^{\sigma/2}}\right),
                   \qquad \sigma=1/4 .                             \tag{187}
\]
Only the alignment **transverse** to the time axis of this estimate is required. We prove this using the bands in §26.6 about times \(0,t/8\), with their full transverse sides, keeping a time window wide enough to generate them and all the local enlargements below. Positions in this argument will be in physical units, so \(t/8\) in bare sites means a displacement \(t/(8d_N)\). Blocks close in the transverse directions. In the time window we use the same grid as on the matching cube, with a chosen lift around time zero. For any required local box choose its embedding by matching the coordinate grids, which is possible by the transverse divisibility and the use of an open time window.

Take \(w_j=d_j^{-\sigma}\) for the half-widths as before. Generate the two bands on all levels by the ordinary local channels. We may generate extra variables in their neighborhoods at the same time. Concretely, for lower reads include all successive patch inputs on the higher levels and use the forward product, sharing each frame draw once. All ranges for producing a fixed level \(j\) are bounded by \(R_j\) of §1, including enlargements by \(O(1/d_{j-1})\) when using the tree variables for \(j>m\). In particular \(R_j+1/d_{j-1}=o(w_j)\) for these steps. We can include entire transverse bands up to distance \(80u\) in time around both centers and their finer inputs, still far from closing the time circle. Taking \(P\) sufficiently large ensures \(w_m\ll u\). A local box of radius \(50u\) centered about either original time, with the channels used within it and the required inputs, is covered by (186), since the extra margins cost less than \(u\). The law of such a box does not depend on which further outputs outside it were also generated.

Use (172) for the two full bands, again denoting them at step \(j>m\) by \(A,C\), with \(Y_A,Y_C\) the bands of width parameter \(w_{j-1}\) on the coarser grid. We prove
\[
          I(A; C,Y_C\mid Y_A)
             \le \frac{C_a}{P}
                 \sum_{k=j}^N \frac{b_k^C}{d_{k-1}^{\sigma}}
                            \{R_0+(P d_k)^4 e^{-b_k^2}\} .          \tag{188}
\]
The same proof works interchanging the two bands. The second time center need not be a coarse grid point. We keep all shifts of it on the same grid by translating the arrangement by integral coarse steps.

**Breaking up the first band.** Enlarge \(A\) to the tree variables of \(j\) with time half-width \(w_j+O(1/d_{j-1})\), sufficient for the raw reads. Partition this enlarged band into transverse boxes of side at most \(u\), using at most \(C_a\) boxes, by splitting each transverse period into equal real intervals and assigning variables by position. Use the information chain rule with these pieces in a fixed order. For a piece write \(X\) for its tree variables, \(J\) for all earlier pieces. The summand is \(I(X;C,Y_C\mid Y_A,J)\).

Place the origin of a local chart at the time center of \(A\) and the spatial center of this piece. Translate the whole two-band experiment in time by \(k_j'\ge c_a P d_{j-1}^\sigma\) offsets in \([0,u]\) that are multiples of the level-\((j-1)\) mesh and spaced between \(10w_{j-1}\) and \(12w_{j-1}\). All the summands for this piece are identical by translation of the bare field, grid and seeds. For this use it is enough that the actual variables at \(j,j-1\) be translated in law, irrespective of lower levels. Denote the translates by subscript \(i\). Use for \(\Lambda_i\) the spatial enlargement of the piece by \(2w_{j-1}\) with time half-width \(2w_{j-1}\) about its translated center. Take for \(Y_i\) the bonds of \((Y_A)_i\) with base in the spatial enlargement by \(w_{j-1}\), and for \(J_i\) just the part of the translated past in \(\Lambda_i\). In the following use of \(J_i\) the subscript always denotes this **restricted** past. All margins in (185) hold for late levels, since
\[
           (w_{j-1}-w_j)d_j\ge (1-3^{-\sigma}) w_{j-1}d_j
                                          \gg d_j^{1/2}.
\]
Any cost of order \(l_{j-1}\) fine sites is absorbed.

In (185) use the window of radius \(30u\) in this chart, observe **all** \(Y\) with bases at radius at most \(29u\), and include exterior step tags at radii between \(5u\) and \(29u\). Here and below radius of a position means its maximum distance to the chart origin. In particular this leaves all tag neighborhoods used for the external observations inside the window. Take \(E_i\) as in that lemma (we can project away any additional tags used in its proof). Write \(S_i^0=(Y_i,J_i,E_i)\). By (186) and (185),
\[
            \sum_i I(X_i;E_i\mid Y_i,J_i)
                        \le b_j^C\{R_0+(P d_j)^4 e^{-b_j^2}\}.     \tag{189}
\]
We need to include observations even outside this window. We do so by a second use of (185), now going **up** from level \(j\).

**The surrounding shell.** Choose a real radius \(r\in[8u,12u]\). For each \(k=j+1,\ldots,N\), take as \(Q_k(r)\) all raw \(U_k\) links by base and all \(\Gamma_k\) step tags by position at radii in
\[
                              [r-w_k,r+w_k].
\]
We may include the endpoints' frame tags for these predictors. The choice of \(r\) is common to all levels. At level \(j\) the conditioning data \(S_i^0\) already give all tree variables and step tags in such a shell and beyond it up to radius \(28u\), and also all \(Y=U_{j-1}\) there. In particular \(S_i^0\) determines **raw** level-\(j\) bonds throughout the shell.

Given \(S_i^0\) and the \(Q_k(r)\), the variable \(X_i\) is conditionally independent of all the remaining data needed for the translated summand outside the chart. Here is a direct verification. The joint density on the tower of interest, including tags, is the product of Wilson factors and the individual step factors, just as in §15.3. If we need only a time window, at each step include the samples needed by the next, together with the extra observations specified above, integrating out unused outputs. Equivalently take full bands at the successively enlarged widths with their required endpoint frames. The top is the whole bare torus. Every touching factor of the step down from \(k\) has diameter \(O((1+J(k))/d_{k-1})=o(w_k)\) near this shell, and touches levels \(k,k-1\) only, with \(w_{k-1}\ge w_k\). For the step down from \(j\) use the observed shell data of \(S_i^0\). The change of coordinates at \(j\) increases the two incident ranges by \(O(1/d_{j-1})\), also \(o(w_{j+1})\) by S. Bare plaquettes have diameter at most a mesh step. Consequently after the shell variables have been fixed, no factor has unfixed inputs both inside and outside the shell. Each remaining variable can be assigned inside or outside according to radius less or greater than \(r\), and the conditional density factors. Conditioning on any additional already specified individual coordinates on either side does not change this product property. This is the reason for including the tag data in the shells.

For explicit bookkeeping, the part of the translated \(J\) in the chart outside \(\Lambda_i\) is in the window exterior of all \(\Lambda_l\), because the other \(\Lambda_l\)'s have disjoint time ranges from this past. The local part of \((Y_A)_i\) out to radius \(29u\) is included. The second band with its coarser observations is far outside the shell. Thus each desired observation is known or exterior, apart from \(X_i\) itself and \(Y_i,J_i\). Move any conditioning observations beyond \(Y_i,J_i\) into the second argument of information, which is an upper bound by the chain rule. Add \(E_i\) and all \(Q_k(r)\) there. By the product property just proved we obtain the bound on the translated summand
\[
 I(X_i; E_i\mid Y_i,J_i)
       +\sum_{k=j+1}^N I(X_i;Q_k(r)\mid S_i^0,Q_{j+1}(r),\ldots,Q_{k-1}(r)).
                                                                    \tag{190}
\]
If \(j=N\), the sum is empty. The fixed shell comparison is valid without averaging.

**Paying for the shells.** For a given \(k>j\) let \(Y^r\) be the raw \(U_{k-1}\) bonds with bases at radii in \([r-w_{k-1},r+w_{k-1}]\). They are determined by the conditioning of the summand of (190), including for \(k=j+1\). Let \(Y^{\rm box}\) be all \(U_{k-1}\) bonds out to radius \(38u\). Conditional on this box, \(X_i\) and the conditioning data in the summand can be generated by a channel independent of \(Q_k(r)\). In fact they are all at levels at most \(k-1\) and involve only tags **down** from those levels. Their full input neighborhoods at \(k-1\) fit by the forward range bound, since the greatest required radius at the coarser levels is at most \(30u\) before including the buffers. This argument applies to the actual local forward construction from the smaller torus. The chain rule and data processing therefore bound the summand by
\[
                          I(Q_k(r);Y^{\rm box}\mid Y^r).            \tag{191}
\]
Indeed first include all the other conditioning data together with \(X_i\) in the second argument, retaining only \(Y^r\) in conditioning.

Average (191) over uniform \(r\in[8u,12u]\). For any list of such radii spaced by at least \(10w_{k-1}\) take \(\Lambda\)'s the corresponding shells of half-width \(2w_{k-1}\), now at level \(k\). Their inner tests are \(Q_k(r)\), with pins \(Y^r\) and no frozen variables. Use (185) with the box of radius \(45u\) and the observed bonds \(Y^{\rm box}\). All its margin conditions hold as before, and (186) supplies the same cost \(R_0\). This bounds the **sum** of (191) over the list by \(b_k^C(R_0+(P d_k)^4 e^{-b_k^2})\). Partition the integral over \(r\) by its residue modulo \(10w_{k-1}\), using the resulting list at each residue. Division by \(4u\) bounds the mean by
\[
                \frac{C_a b_k^C}{P d_{k-1}^\sigma}
                               \{R_0+(P d_k)^4 e^{-b_k^2}\}.
\]
The shell sets change at only finitely many radii at each fixed system. This integral estimate works for each \(k\) even though we used a common \(r\) in (190). Average (190) in \(r\) and then over \(i\), using (189) for the first term. Finally sum over the bounded number of spatial pieces. This proves (188).

Sum (188) and its counterpart for \(C\) over \(j=m+1,\ldots,N\) as in (172). Each \(k\) appears at most \(k-m\) times, absorbed in a power of \(b_k\) since \(d_k\ge3^k\). The bottom information is bounded by \(C P^3 b_m^C d_m^4\) exactly as in §26.6. Using (160), the same summations as in (174) give (187).


### 29.4. Closing the estimate and removing divisibility

**PROVED.** For \(v,\delta\) as in §29.2, now with \(\delta n\ge200\), we have
\[
                  M(v)\le C_a\delta^{-C_a}M(v-\delta)^\theta ,
                  \qquad \theta=1-\sigma/24<1 .                    \tag{192}
\]
Use \(U=1+C_a\delta^{-C_a}M(v-\delta)\) with constants covering (186) also at \(v-\delta/2,\delta/2\). Take \(m\) the first sufficiently late index with
\[
                  d_m\ge \max(20/\delta,U^{1/12}),
\]
assuming first \(m\le N\). Round \(\lfloor vn\rfloor\) down to \(s\) a multiple of \(d_N/d_m\). Then \(s\le\lfloor vn\rfloor\) and \(8\lfloor s/8\rfloor\ge(v-\delta/2)n\), since \(d_N/d_m\le\delta n/20\). Bound \(h(\lfloor vn\rfloor)\) above by \(h(s)\). Increase the four sides from \(s\) to \(n\) one after another. At fixed transverse sizes the pressure drop of each step is at most \(H_T(s)/(s B')\), by canceling the largest eigenvalue and using \(H_T(n)\ge0\). Monotonicity bounds \(H_T(s)\) by its value at \(8\lfloor s/8\rfloor\), where (187) applies with the indicated \(v-\delta/2,\delta/2\). The other sides are \(s\) or \(n\). Since \(s B'\ge a^4 n^4\), it follows that
\[
                 M(v)\le 1+C_a\{b_m^C d_m^4+U d_m^{-\sigma/2}\}.
\]
As in §26.7 the first term inside braces is at most \(C_a(\delta^{-6}+U^{1/2})\) by the bound \(d_{m+1}\le d_m^{6/5}\) and \(b_m^C\le C d_m\). The second is at most \(U^\theta\). If the threshold is not reached by \(N\), take \(m=N\) for the rounding, which then requires no adjustment at all until we shorten by fewer than eight sites. Use the bottom bound only, \(C_a b_N^C d_N^4\), by (160) and the conditional bare energy bound. This is again at most \(C_a(\delta^{-6}+U^{1/2})\). This proves (192).

Start at \(v_0=\alpha\), use \(v_i-v_{i+1}=c_a2^{-i}\) for a sufficiently small \(c_a>0\), up to \(k=\lfloor(\log_2 n)/2\rfloor\). The conditions of (192) hold for large \(n\). The trivial bound \(\log M(v_k)=O_a(1+\log n)\) follows for instance from the bound \(C\beta\) on the magnitude of the bare log partition per site. Thus \(\theta^k\log M(v_k)\to0\). The same geometric sum as after (175) gives \(M(\alpha)\le C_\alpha\). For an arbitrary rectangle with \(s_i\ge\alpha n\), this bounds its pressure above by \(h(\lfloor\alpha n\rfloor)\le h(n)+C_\alpha P^3/n^4\). For the lower bound use (103) on a coordinatewise larger rectangle with all sides at least \(n\). This proves (183). Finally apply (183) at \(\alpha/2\) to time \(\lfloor\alpha n\rfloor\) and twice that, with the stated transverse sides, and use the first line of the estimate after (186). Monotonicity proves (184) at the real time. This completes the comparison, using only one represented system at its own bare coupling.


## 30. Uniformity down to a fixed physical length

**PROVED (SU(2), S).** Even the fixed-fraction restriction in (183) can be removed. For the **one** given bare coupling of a represented \((P,N)\), uniformly in large \(P,N\), we have
\[
  \boxed{\quad d_N^4 |h(\mathbf t)-h(n)|\le C/S
               \quad\text{if}\quad 1\le S\le P,\quad t_i\ge S d_N .\quad}
                                                                    \tag{193}
\]
In particular a cube of physical size \(S\) on this same lattice has a log partition error of order at most \(S^3\) against the pressure on the large cube, even for \(S\ll P\). In (193) the lower limit 1 can be replaced by any fixed positive length with its own constant. The new argument is a repeated insertion estimate for **entropy per copy**. We give the details since estimating the probability of one insertion in the large cube would lose a large power of the aspect ratio.

Put \(d_*=d_N\) and
\[
 B(L)=1+\sup_{L\le S\le P}
             S d_*^4\,[h(\lfloor S d_*\rfloor)-h(n)]
                  \qquad(1/4\le L\le P).
\]
Here \(N\) is sufficiently large that all lengths used in this definition exceed eight. We will prove for \(1/2\le L\le P,\ 0<\delta\le1/100\),
\[
                     B(L)\le C\delta^{-C} B((1-\delta)L)^\theta ,
                    \qquad \theta=1-\sigma/24<1 .                 \tag{194}
\]
As in (192), \(\sigma=1/4\).

### 30.1. Exact average marginals on many patches

**PROVED.** Fix \(L\le S\le P\) and a bare rectangle with sides \(t_i\) satisfying
\[
                (1-\delta/4) S d_*\le t_i\le \min(3 S d_*,n).
\]
Assume \(d_m\ge C_0\delta^{-8}\) at a sufficiently late \(m\le N\), with \(C_0\) a sufficiently large absolute constant. Let \(D_*=d_*/d_m\), and choose the following integer widths and multiplicity:
\[
   s=D_*\lfloor \delta S d_m/100\rfloor,\qquad
   M=2\lfloor n/(2s)\rfloor,\qquad r'=n-Ms,\qquad Q=M^4.
\]
Thus \(s\asymp\delta S d_*\), \(M\asymp P/(\delta S)\), \(M\ge2\), \(0\le r'<2s\). Take a bare box in the smaller system of radius at most \(100u\) in physical units, now using
\[
                                u=10^{-7}\delta S .
\]
We may use any local lift of the box. Put \(\omega\) for its law and \(\mu\) for the represented bare cube law. There are \(Q\) disjoint copies of the box in the cube, with pullback maps \(\pi_b\) on configurations to the original box, and a law \(\zeta\) on the cube satisfying
\[
             \frac1Q\sum_b (\pi_b)_*\zeta=\omega,\qquad
             D(\zeta\|\mu)\le C Q S^3 B((1-\delta)L).             \tag{195}
\]
Copies are by signed axis reflections and translations, respecting every grid at levels \(j\ge m\) in the local lift. Their distances from one another are at least a fixed positive multiple of \(s\) in bare sites. Local centers need not be on the coarsest grid.

Here is a one-direction inequality. Let \(f\) be real continuous on the bare reads in the box. At a given step write \(t\) for the side being increased to \(n\), and write \(f'\) for the sum of the test insertions obtained in the preceding coordinate steps, initially \(f\). The support may already span those other directions but it is still in a common short interval of the current direction. Translate it into the middle of a step interval of length \(s\), with margin \(s/4\) on either side, using an integral multiple of \(D_*\). This is possible since \(s\gg D_*\) and the tested length is much smaller than \(s/4\). Equivalently first choose the lifted box in this position by translation of the bare law. Such a choice need preserve the observation grid only locally about that box. Let \(A\) be the interval kernel with \(e^{f'}\) inserted, divided by \(\lambda_0^s\) for this transfer. Write \(T_0=T/\lambda_0\). The current expectation is
\[
           e^{-H_T(t)}\operatorname{Tr}(A T_0^{t-s}).
\]
In a real orthonormal eigenbasis of \(T_0\), denote its eigenvalues by \(u_i\). Then
\[
 \begin{split}
 |\operatorname{Tr}(A T_0^{t-s})|
 &\le \sum_i \langle i,A^*A\,i\rangle^{1/2}u_i^{t-s}\\
 &\le \big[\operatorname{Tr}((A^*A)^{M/2}T_0^{r'})\big]^{1/M}
                        \exp\{(1-1/M) H_T(q)\},\\
 q&=\frac{M(t-s)-r'}{M-1}=t-\frac{n-t}{M-1}.
 \end{split}                                                       \tag{196}
\]
In the displayed inner product \(i\) denotes the corresponding unit vector. Use Hölder with exponent \(M\), splitting off \(u_i^{r'/M}\), and Jensen on the spectral resolution of \(A^*A\) for the power \(M/2\). At zero padding \(T_0^0=I\). The kernels with the bounded insertion are Hilbert–Schmidt, and all positive times in the remaining traces are large. This proves (196) including for nonsymmetric insertions.

The first trace in (196) is \(e^{H_T(n)}\) times the new expectation of \(e^{f''}\) at length \(n\), where \(f''\) is the sum of \(M\) successive reflected copies of \(f'\). This follows by gluing, since the adjoint is the interval with the reflected insertion. The gap of length \(r'\) is empty of tests. The reflections preserve the grids since \(s\) is an integral multiple of \(D_*\). No divisibility of \(n\) by \(s\) is required. As \(H_T(n)/M\le H_T(t)\), the old log expectation is bounded by \(1/M\) times the new log expectation plus \(H_T(q)\).

In this estimate \(q\ge t-2s\ge(1-\delta)S d_*\). Indeed \(n/(M-1)\le2s\) since \(M\) is large and \(r'<2s\). Use \(\lfloor q\rfloor\) for an upper bound on \(H_T(q)\). If \(p\) directions have already been increased, the transverse volume is at most \(n^p(3S d_*)^{3-p}\). The estimate by pressure after (186), with (103) on a larger cover for the lower pressure, gives
\[
              H_T(q)\le C S^3 (P/S)^p B((1-\delta)L).
\]
Specifically the pressure difference is at most \(B((1-\delta)L)/[(1-\delta)S d_*^4]+C/(P d_*^4)\), and the multiplier is at most twice \(3S d_*\) times the stated transverse bound. Use the four steps in succession. The cost at step \(p+1\) is divided by \(M^p\) by the preceding inequalities. By Jensen at the start,
\[
         \omega(f)\le C S^3 B((1-\delta)L)
                 +\frac1Q \log\mu\!\left(\exp\sum_b f\circ\pi_b\right).
                                                                    \tag{197}
\]
All geometry can be chosen independently of \(f\), by using the full allowed box and one placement in each direction.

For completeness, (197) implies (195) by convex duality on compact spaces. Map any cube probability \(\rho\) to \(A_*\rho=Q^{-1}\sum_b(\pi_b)_*\rho\). The set of pairs \((A_*\rho,x)\) with \(x\ge D(\rho\|\mu)/Q\) is convex and closed in the weak topology on measures times the ordinary real topology. Indeed \(A_*\) is continuous, probabilities on the compact metric configuration space are weakly compact, and relative entropy is the supremum of \(\rho(g)-\log\mu(e^g)\) over continuous \(g\). The upper direction of that formula is (159). For the lower use the logarithm of \(d\rho/d\mu\) clipped above and below at \(\pm k\) and let \(k\to\infty\), approximating bounded measurable tests in \(L^1(\rho+\mu)\) by continuous ones of the same bound using regularity. The negative part is integrable, the positive part increases and the exponential integrals converge to one. A singular part gives infinite supremum by testing a null carrier with arbitrarily large multiples of its indicator and the same approximation.

If \((\omega,C S^3 B((1-\delta)L))\) were outside that closed convex set, strict separation by a continuous linear functional would give a separating test \(\nu(f)-a x\) with \(a\ge0\) (the set is upward closed). Here continuous linear functionals of measures in the weak topology use a continuous test by definition of the topology. We can take \(a>0\), since if \(a=0\) one can perturb it slightly, using \(x\ge0\) on the set. Divide by \(a\). The supremum of \((A_*\rho)(f)-D(\rho\|\mu)/Q\) over \(\rho\) equals the last term of (197), by taking the density proportional to \(\exp\sum_b f\circ\pi_b\). This contradicts (197), proving (195).


### 30.2. Using (185) on the average law

**PROVED.** In the situation of (195) consider a local application of (185) at level \(j>m\) to the output of forward channels from the smaller bare system. Require the full input cones of the experiment in a box as there, with all ranges well within the indicated separation of copies. Then in (185) we can use the right hand side
\[
               C b_j^C\{S^3 B((1-\delta)L)
                                  +(S d_j)^4 e^{-b_j^2}\}.         \tag{198}
\]
In particular there is no residual positive power of \(P/S\). One cannot infer this by merely averaging upper bounds on conditional mutual information. We give the comparison of the conditional kernels.

First we can use an invariant choice of \(\lambda_j\) for (162), by taking the geometric mean of its densities over cube translations and signed symmetries and normalizing. In fact the normalizing integral of the geometric mean is at most one by the arithmetic mean bound. Thus the entropy of any law relative to the new reference is bounded above by the average of its entropies to the transformed references. Use the invariance of \(\mu_j\), the level-\(j\) law of the represented cube. The statement with a common channel still follows by lifting as in (162). Moreover the local estimates for the logarithm continue to hold. The explicit short part and the truncated tails can be taken invariant before any averaging, by cutting the row and atom lengths as there, and regular supports by their cover numbers, using the signed channel average and the moves in RG/Activities.lean lines 86–111. Alternatively an average just on the extra local log terms has the same ranges up to a constant for link reversal, the same polynomial total bounds per anchor up to a constant, and still vanishes away from exceptional plaquettes. Their values need no derivatives in the proof of (185). This establishes the required properties of the invariant reference.

Generate one large cube field \(X=U_j\) from the tilted bare law \(\zeta\) using the actual downward transitions, and compare to the experiment starting from \(\mu\). Use the \(Q\) pulled-back windows in the level-\(j\) field. In each window take its own tree coordinates in the indicated orientation, then generate the next pins and the required tags in that chart by independent seeds across the copies. The **average** of the resulting local laws is exactly the desired smaller-rectangle experiment. Indeed the tower down to \(X\) is equivariant in law for the signed operations, the cones do not leave their copies, and the last channel is applied in the given orientation. We are not assuming a symmetry of an arbitrary enumeration of discrete tags. Data processing bounds the entropy of the entire observed array against the same large-cube experiment from \(\mu_j\) by \(D(\zeta\|\mu)\). Tree changes cause no problem here. They can be made on disjoint full centered blocks, adding a block margin within each copy before projecting. Blocks across the cuts of a tested region use only the stated extra local ranges. The alignment follows from the definition of \(s\).

Use the symmetrized \(\lambda_j\) and (162) on the large cube. The entropy compared to this reference with the same channels is at most
\[
                   b_j^C\{D(\zeta\|\mu)+(P d_j)^4 e^{-b_j^2}\}.
\]
Condition as in (185) on the union over all the windows of their exteriors, pins, distant tags and frozen observations. Its reference conditional law factors over **all** the free regions in all copies, since all relevant factor reads are in the individual windows. The ranges \(b_j^C\) fit here for every \(j>m\) by \(d_m\ge C_0\delta^{-8}\), the calendar growth and the separation of copies. The same local conditional kernel for each region \(i\) works in each pulled-back window. To see this, the group density is invariant, and its conditional in a region is a function of the local exterior by its finite range. Therefore in reflected and translated charts the kernels, in the same local coordinates, agree. One may use the normalized local product with any common completion of the exterior, since terms away from the region cancel. For tree coordinates, first take the common local coordinate change in the chart on all needed blocks, which preserves Haar. All pin and tag factors are also the same in these coordinates. Null conditioning data are immaterial, by the positive group density and absolute continuity for the experiments.

By the argument of (166) this bounds the sum, over \((b,i)\), of the mean conditional divergences. We can first project the conditioning in each divergence to just that window's data, since the reference kernel uses only them. For each \(i\) pass to the average over \(b\). In detail, for a fixed kernel \(K\) the function of a law \(\rho\) of \((Z,X)\)
\[
                        D(\rho\|\rho_Z K)
\]
is convex, by keeping the mixing index on both sides, applying the entropy chain rule and projecting out the index. It is exactly the mean conditional divergence. Hence after division by \(Q\) the **sum** of those mean divergences under the desired average law is bounded by (198), using \(Q=M^4\) and (195).

There is one more use of the law in (185), namely the expectation of the single-sample dense-set costs in (169). For each copy draw its individual auxiliaries in the corresponding chart as in §26.4. These can be added by common channels with no increase in the divergence from the large-cube experiment with \(\mu_j\). Summing the counts of (169) across all the copies in one sample, the exponential-moment proof of (163) still applies with \(V=(P d_j)^4\). In fact in every chart the witness proof uses separated original plaquettes, independent pin noises and Gaussian auxiliaries of uniformly bounded covariance in the sense of that proof. For the simultaneous bound, separate the specified cells by bounded-degree selection in each patch. Distinct patches already have distance much greater than any of these polynomial-in-\(b_j\) ranges. The original plaquettes in the common field are therefore separated as required in §9.2, including after reflecting their orientations. The noises use independent seeds and the Gaussian covariance estimate applies blockwise. The number of possible roots over all patches is \(O((P d_j)^4)\). Dense sets in the counted size range can be enlarged by their needed neighborhoods inside the available margins, or use the disjoint union of the local grids in the count, with only monitored sites allowed as witnesses. Thus (159) gives the same bound with \(D(\zeta\|\mu)\) for the sum before division by \(Q\). The individual-sample expectations are linear in the law, including the common kernels for the auxiliaries, so division by \(Q\) gives the bound in (198). This handles the two samples of the averaged law by the separate-list argument of (169), with no need to couple their copy indices. The Gaussian tail term (168) and the last term of (171) have volume at most \(C(S d_j)^4\) per window. Now all the conditional-kernel and sign comparisons in (185) apply **to the average law itself**, proving (198).


### 30.3. Pressure at every intermediate scale

**PROVED.** We record the resulting version of (187). For a system as in §30.1 with aligned transverse sides and time \(t\) divisible by eight,
\[
       H_{T_{\rm trans}}(t)\le C\delta^{-C} S^3
              \{b_m^C d_m^4 + B((1-\delta)L)d_m^{-\sigma/2}\}.     \tag{199}
\]
Here are the scale details to check the application. Repeat §29.3 with \(u=10^{-7}\delta S\), replacing the local bound in its uses of (185) by (198). Around the two band centers use time windows of radius \(80u\), separated since \(t/(8d_*)\ge(1-\delta/4)S/8\). All required local boxes of radius at most \(50u\) about either center, with their input cones, fit the radius \(100u\) of §30.1. The entire pair need not fit. Indeed \(w_m=d_m^{-1/4}\le C_0^{-1/4}\delta^2\), much smaller than \(u\) by taking \(C_0\) sufficiently large. This also gives room for all the polynomial ranges in the conditional estimates, which are \(o(d_j^{1/2})\) in fine sites. The number of transverse pieces is \(O(\delta^{-3})\) since each physical transverse length is \(\le3S\). At level \(j\) the number of time translations is at least \(c\delta S d_{j-1}^\sigma\). Averaging the radii of the shells at level \(k\) similarly gives a factor at most \(C/(\delta S d_{k-1}^{\sigma})\). Within each use of (189) or of the sum of (191), the needed experiment is an actual forward experiment in **one** local box of the stated size. In particular the proof of conditional separation by the shells uses the genuine smaller-rectangle law, and only its local information terms are bounded by (198). This avoids treating the large tilted law as a Gibbs law.

Consequently in (188) the prefactor becomes \(C\delta^{-4}/S\), and the braces become \(S^3 B((1-\delta)L)+(S d_k)^4 e^{-b_k^2}\). The bottom cost is \(C S^3 b_m^C d_m^4\), by the transverse volume bound and the last noise or the bare energy. The same summations as in (187) prove (199), using \(S\ge1/2\) to drop one \(1/S\) if needed.

To prove (194), take the first sufficiently late \(m\) with
\[
                  d_m\ge\max(C_0\delta^{-8}, B((1-\delta)L)^{1/12}).
\]
If it is reached by \(N\), for \(L\le S\le P\) put \(S'=\min(2S,P)\). Round \(\lfloor S d_*\rfloor\) down to a multiple of \(D_*=d_*/d_m\), and \(\lfloor S' d_*\rfloor\) up to such a multiple (so at most \(n\)). Increase one coordinate at a time between these rounded cubes. In the transfer estimate for each drop one can round the shorter time further down to a multiple of eight. All the sizes for the transfer bound then obey the inequalities in §30.1 since \(1/d_m+8/d_*\le\delta S/4\). Thus (199) bounds each drop, after dividing by the shorter side before time rounding times the transverse volume. The latter product is at least \(c(S d_*)^4\). By monotonicity, with \(B_-=B((1-\delta)L)\),
\[
 \begin{split}
  S d_*^4[h(\lfloor S d_*\rfloor)-h(\lfloor S'd_*\rfloor)]
       &\le C\delta^{-C}\{b_m^C d_m^4+B_- d_m^{-\sigma/2}\}\\
       &\le C'\delta^{-C'} B_-^\theta .                           \tag{200}
 \end{split}
\]
Use again \(b_m^C d_m^4\le C d_m^5\), \(d_m\le d_{m-1}^{6/5}\) beyond a fixed threshold, and the choice of the first admissible \(m\). If the threshold is not reached by \(N\), increase sides directly between the two unrounded cubes of integer lengths. As in §29.4 each log trace is at most \(C\beta(S d_*)^3\) by the single-slice bound at time rounded down to a multiple of eight. The left side of (200) is at most \(C\beta d_*^3\), bounded by the same last expression by the missed threshold. This includes the case where \(\delta\) would be too small for a repeated insertion at this cutoff.

Telescope (200) over the successive lengths \(S'= \min(2S,P)\), using the same \(B_-\) for all of them since the initial \(S\) is \(\ge L\). The sum of the weights given by the initial length divided by the current length is bounded by two for the successive drops. Taking the supremum proves (194).

Finally take \(L_0=1,\ \delta_i=2^{-i}/100,\ L_{i+1}=(1-\delta_i)L_i\). Then \(L_i\ge1/2\). The quantities \(B(L_i)\) are bounded at each fixed finite system by the bare pressure bound. Iterating (194) after taking logs, \(\theta^k\log B(L_k)\to0\) as \(k\to\infty\) with that system fixed. The remaining bound is a constant times \(\sum_{i\ge0}\theta^i(1+i)<\infty\), independent of the system. This gives \(B(1)\le C\). Use monotonicity for the upper pressure in (193) and the comparison (103) to a coordinatewise larger cover for the lower pressure. For a different fixed positive starting length replace the lower bounds \(1,1/2,1/4\) in this argument by that length and its successive halves, increasing the fixed constants in the range and rounding requirements, and in absorbing \(1/S\). This proves (193).

**PROVED (example of scope).** For every fixed \(S_0>0\), there is \(C_{S_0}\) such that for any transfer with transverse integer sides \(L_i\ge S_0d_*\), at this same bare coupling,
\[
           \log\operatorname{Tr}(T/\lambda_0)^{S_0d_*}
                  \le C_{S_0} L_1 L_2 L_3/d_*^3 .
\]
Apply (193) at \(S_0/2\) to the time \(\lfloor S_0 d_*\rfloor\) and its double as in (184). In particular the fractional trace comparison now works all the way from \(P\) to any fixed positive physical time. There is no dependence on how the actual couplings might be changed if the source were asked to represent the smaller period separately.


## 31. A shorter product-test argument via an almost idempotent transition

**PROVED (SU(2), S).** The entropy comparison in §22 can be avoided for ordinary product tests. With exactly the two-versus-four-band quantity \(\eta_m(P,N)\) of (124), write \(\bar\eta=\limsup_N\eta_m(P,N)\). For any fixed output level one has
\[
  \boxed{\quad
  \limsup_N d_{\rm TV}(q_{P,N},q_{P,N}^{(1)}\otimes q_{P,N}^{(2)})
       \le C_m P^3\log(2+P)\sqrt{\bar\eta+e^{-c_m P}} .
  \quad}                                                           \tag{201}
\]
Here \(m\) is the sufficiently late fixed level used in the **test**. All periods are sufficiently large depending also on the output level. No common-coupling hypothesis is needed. Moreover the left side can be replaced by \(\limsup_N M(n)\) of §18 when the right side is sufficiently small, with an adjustment of the constant. The mechanism is to pair equal-distance slices on opposite sides of a center. Three such pairs are a Markov chain. If their pair laws barely move then the associated transition is close to its square in mean row variation. We use an estimate for this situation on a general probability space with a kernel density. It does not use an entropy bound or a count of the number of states.

### 31.1. A stability estimate

**PROVED.** Let \(K\) be a stationary reversible Markov kernel with density \(k(x,y)\) relative to its probability marginal \(\pi\). Write \(\|D\|_{\rm av}=\int\!\int |d(x,y)|\,d\pi(x)d\pi(y)\) for a kernel with density \(d\). Write \({\bf J}\) for the constant density 1. Set
\[
  e=\|K^2-K\|_{\rm av},\qquad
  \eta_0=\sup_{D,F}|\langle 1_D,(K-{\bf J})1_F\rangle_\pi|
\]
over measurable sets. There is a numerical \(C\) such that
\[
                       \|K-{\bf J}\|_{\rm av}\le C(e+\eta_0).       \tag{202}
\]
One cannot just treat the mean row norm as a submultiplicative algebra norm. We first restrict to most of the probability space.

Fix a sufficiently small numerical \(\tau>0\) as specified by the inequalities in the proof. We may assume \(e+\eta_0\) sufficiently small in terms of \(\tau\), since the left side is at most two. Start a discarded set \(D\) with the points where the absolute row integral of \(K^2-K\) exceeds \(\tau\). This initial set \(D_0\) has mass at most \(e/\tau\). Repeatedly add disjoint sets \(F\) from the remainder of mass at most \(\tau/4\) satisfying
\[
                      \int_F K(x,D\cup F)\,d\pi(x)>\tau\pi(F).
\]
At each step choose such an \(F\) of mass greater than half the supremum of possible masses, stopping if none exists. Throughout, \(\pi(D)\le\tau/4\). Indeed in a first crossing step the new mass \(b'\) would be at most \(\tau/2\). Summing the charges of all the disjoint additions gives
\[
                 \tau(b'-\pi(D_0))\le (b')^2+\eta_0 ,
\]
by the single set test of the enlarged \(D\) against itself. This implies \(b'\le 2\pi(D_0)+2\eta_0/\tau\), excluding a crossing. The same estimate applies to every partial set. Use their union in case of infinitely many additions. There is no further allowable \(F\) then, since a strictly admissible set at the limit would have been admissible at all sufficiently late steps by monotone convergence, contradicting summability of the chosen masses. In particular
\[
             \pi(D)\le 2(e+\eta_0)/\tau,\qquad
                    K(x,D)\le\tau\quad\text{a.e. on }G=D^c .
\]
For the latter, the set \(F\subset G\) where the bound fails has \((\tau-\pi(D))\pi(F)\le\eta_0\), so if positive it is itself an allowable addition. This reasoning also covers atoms.

Compress to \(G\), keeping \(\pi\) unnormalized there, and write \(P_1\) for the compressed kernel. Its row sums lie in \([1-\tau,1]\). For any \(F\subset G\) of mass at most \(\pi(G)/2\),
\[
              \int_F P_1(x,G\setminus F)\,d\pi(x)\ge c\,\pi(F)
\]
with a fixed \(c>0\), say \(c=1/4\) for sufficiently small \(\tau,\eta_0/\tau\). For \(\pi(F)\le\tau/4\) this follows by termination of the additions. Otherwise the mean mass staying in \(F\), divided by its probability, is at most \(1/2+4\eta_0/\tau\). This expansion implies
\[
      \langle f,(I-P_1)f\rangle\ge(c^2/2)\|f\|_2^2
                     \quad\text{when }\int_G f\,d\pi=0.
\]
For a nonnegative \(g\) supported on mass at most \(\pi(G)/2\), integrate the expansion over superlevel sets of \(g^2\). It gives \(\int |g(x)^2-g(y)^2|\,d\pi(x)P_1(x,dy)\ge2c\int g^2\,d\pi\). Cauchy–Schwarz and row sums at most one bound the left side by \(2\|g\|_2(\int (g(x)-g(y))^2\,d\pi(x)P_1(x,dy))^{1/2}\). Apply to the two parts above and below a median of \(f\), with the lower part taken positive. The squared differences sum to at most the squared difference for \(f\), and their squared norms sum to at least \(\|f\|_2^2\) at zero mean. Half the difference integral for \(f\) is at most \(\langle f,(I-P_1)f\rangle\), by the row bound. This proves the assertion.

Let \(E=P_1^2-P_1\). Its maximum absolute row integral (essential supremum) is at most \(2\tau\), since the new error in squaring loses paths through \(D\), of mass \(\le K(x,D)\). Its mean absolute row integral is at most \(e+\pi(D)\) by stationarity. By symmetry the operator norm on \(L^2\) is also at most \(2\tau\), by weighted Cauchy–Schwarz. Define
\[
        Q_1=\tfrac12\{I+(2P_1-I)(I+4E)^{-1/2}\}.
\]
Use the convergent power series with coefficients of absolute value at most one for \((1+z)^{-1/2}\) and \(8\tau<1\). As \((2P_1-I)^2=I+4E\), this is an orthogonal projection. It satisfies
\[
            \|Q_1-P_1\|_{2\to2}\le C\tau,\qquad
            \|Q_1-P_1\|_{\rm av}\le C(e+\pi(D)).
\]
In the second estimate the series for the difference begins with one factor of \(E\), so it gives an actual integral kernel. For \(E^k\) the mean absolute bound is \((2\tau)^{k-1}(e+\pi(D))\) by successive maximum row bounds. Left multiplication by \(2P_1-I\) costs at most three by the column bound. Thus the series converges also in the mean absolute norm, and gives the same operator by testing bounded functions. The constants can be taken uniform for \(8\tau\le1/2\).

Choose \(\tau\) small enough that \(C\tau<c^2/2\) in the operator estimate. The projection has rank at most one, since otherwise its range would have a nonzero mean-zero vector, contradicting the expansion estimate. Extend by zero off \(G\) and use \(h=Q_1{\bf1}\). We have \(\|h-1\|_{L^1(\pi)}\le C(e+\eta_0)\), by the mean estimate and the total lost row mass of \(P_1\), at most \(2\pi(D)\). For \(e+\eta_0\) sufficiently small its integral is greater than \(1/2\). Thus the rank is one, and the projection has density \(h(x)h(y)/\int h\,d\pi\), since \(\int h=\|h\|_2^2\). This density differs in \(L^1(\pi^2)\) from 1 by at most \(C(e+\eta_0)\), by expanding the product difference and using the \(L^1\) bound on \(h\). The triangle inequality, adding back at most \(2\pi(D)\) for the kernel entries outside \(G^2\), proves (202).

### 31.2. Applying the estimate

**PROVED.** The movement estimate (126) holds with no assumption on the coupling at any smaller period. Indeed it used (118) only at a fixed fraction of \(n\), now supplied by (158); use the same fractional trace in (120) and §22.1. Take
\[
 a=\lfloor n/12\rfloor,\qquad b=n/4,\qquad c=n/2-a,\qquad
                 Y_r=(\xi_{-r},\xi_r)\quad(r=a,b,c).
\]
The two arrays in each pair are ordered as written. By conditioning on the two middle spatial slices, \(Y_a,Y_c\) are independent given \(Y_b\), with identical conditional laws. In fact time reflection \(j\mapsto n/2-j\) fixes the middle slices pointwise on spatial links and exchanges the other two pairs **in the given order**. Thus \(Y_a,Y_c\) have common marginal \(\pi\) and a symmetric joint law \(\pi K\) for a kernel \(K\) as in (202). For the pairs \(a,b\) and \(b,c\) the cyclic order of the four labeled slices is the same as for \(a,c\), using inner pair first. All gaps are \(\ge n/6-O(1)\). Therefore by (126) their laws both differ from \(\pi K\) by TV at most
\[
                   d=C P^3\log(2+P)\sqrt{\eta_m(P,N)+e^{-c_mP}}
                                        +o_{N;P}(1).
\]
The Markov law of \(Y_a,Y_b,Y_c\) differs from the stationary three-step list with start \(\pi\) and two successive kernels \(K\) by at most \(3d\) in TV. First replace the first pair at cost \(d\), keeping the actual last conditional. Comparing the latter conditional under \(\pi\) to \(K\) costs at most \(2d\) by the last pair estimate and the marginal estimate for \(Y_b\). Hence \(\|K^2-K\|_{\rm av}\le6d\) by projecting on the two ends. The product-test quantity \(\eta_0\) of (202) for these ends is bounded by \(C(\eta_m(P,N)+e^{-c_mP})\) by the first paragraph of §22.2. Applying (202) proves TV to product \(O(d+\eta_0)\) for the outer pairs.

These pairs are the endpoint slices of intervals centered at \(0,n/2\) with half-width \(a\). Given both pairs, the configurations in those two intervals can be filled in by separate bare bridge kernels which are also the single-interval conditional kernels. The intervals include all needed bare input cones for the requested observables for large \(P\), at **any** fixed output level. Applying also the separate forward channels proves (201). Projection to any slices inside the two intervals, in particular their center slices, gives the same TV bound and hence the assertion about \(M(n)\) by (105).


### 31.3. Improved polynomial tests with a common bare coupling

**PROVED (conditional implications).** The exponents \(12,9,6\) of §18 can be reduced to \(9,6,4\), respectively. For this improvement keep the common-coupling hypothesis. In the first of the four increments from the \(t\)-cube to the \(L\)-cube use the **actual** directional trace at \(t\). It gives
\[
             t^4[h(t)-h(L,t,t,t)]\le\log(1+M(t))\le u .
\]
Here \(u,W,q_0\) are as in §18.2 and \(t\le L\le 2t\); the formula follows by canceling \(\log\lambda_0\). The distance from the ceiling \(h(q_0,t,t,t)\), multiplied by \(t^4\), is then at most \((1+2e)u\). Thus only **three** multipliers in (104) are required thereafter, giving
\[
                t^4[h(t)-h(L)]
                         \le C u(1+W(L-t)/t)^3.                   \tag{203}
\]
For \(L=2t\) the cost is now \(C_m u P^9\) since \(W=O_m(P^3)\) for the inputs used here. This gives the first improvement in exactly the argument after (107).

On the grids of §18.3 we get
\[
             X(P)\le C(P/G)\,u(1+WG/P)^3
\]
by summing (203). Use \(u=\varepsilon P^{-6}\) for \(G=P\), or \(u=\varepsilon P^{-4}\) for \(G=4\), and \(A=1+16 X(P/2)+X(P)\) as there. If \(W\le P/G\) the right side tends to zero. If \(A<1+\log(1/u)\) it also tends to zero, since then \(W=O_\varepsilon(\log P)\). In the remaining case \(W\le 2A\) and the right side is bounded by \(C u W^3 (G/P)^2\le C_m\varepsilon A\) using \(W^2\le C_m P^6\). Absorb and iterate as in §18.3 to get the second and third improvements. These arguments need only the corresponding little-oh bounds on \(\limsup_N M(Pd_N)\), supplied for example by (105)–(106) with those bounds on \(\bar\epsilon_m\).

By (201), a new sufficient test in (124)'s geometry is
\[
 \begin{array}{ll}
  \bar\eta_m(P)=o(P^{-24}/\log^2 P)&\text{on an unbounded represented list},\\
  \bar\eta_m(P)=o(P^{-18}/\log^2 P)&\text{on a represented dyadic sequence},\\
  \bar\eta_m(P)=o(P^{-14}/\log^2 P)&\text{on all large multiples of four, represented}.
 \end{array}                                                       \tag{204}
\]
In particular \(a>48,36,28\), respectively, suffices in (131). For the pinned version (111), \(a>12,9,7\), respectively, now suffices by (116). None of these inputs has been proved here. There is no change to the distinction between common and period-dependent bare parameters in a bootstrap to many sizes.

### 31.4. Sharper shift-specific control

**PROVED (SU(2), S).** Let \(\rho'_m\) have the definition (139) but with at most **four** bands allowed for \(G\) in the time-translation geometry. Keep the two for \(G\) in the spatial-shift geometry. One has, without common coupling,
\[
  \boxed{\quad
    \limsup_N d_{\rm TV}(q_{P,N},S_2 q_{P,N})
       \le C_m P^6\log(2+P)\sqrt{\limsup_N \rho'_m(P,N)+e^{-c_mP}} .
  \quad}                                                           \tag{205}
\]
The conclusion still applies with any other fixed output level. Compared to (140) there are two new points. The fractional trace estimate now permits direct subtraction of two identical derivative scores. Also the shift variation in a row of a nearly idempotent transition is nearly zero or nearly one on average, which avoids a square-root loss when passing from squared Hellinger distance to TV. We do not apply (202) with just a shift covariance.

Write \(\delta=C_m(\rho'_m(P,N)+e^{-c_mP})\). Reuse (126) for the motions of §31.2, with bound
\[
              d=C P^3\log(2+P)\sqrt\delta+o_{N;P}(1).
\]
Indeed in the unit move, choose both probe intervals of the **same** length \(2\lfloor n/32\rfloor\), placing the second at a time translation of the first by a multiple of \(d_N/d_m\) steps. The loss from centered placement is at most \(1/d_m\) in physical units, well inside the separation margins for large \(P\). In the derivative formula of §22.2, the two scores are now exactly time translates. Their difference after identical truncation is tested against the function of at most four marked slices. The reverse comparison with the narrower \(P/2048\) bands uses translated copies of the same conditional kernels, as in §24.1. Hence the term \(M\eta\) for that derivative is replaced by \(C M\delta\), with the same tail estimate (125) now using (158). The Taylor remainder and summation of the unit moves are unchanged. This proves the asserted bound for all the needed two- and four-slice laws. In particular the kernel \(K\) of §31.2 still satisfies \(e\le6d\). We can enlarge the right side defining \(d\) to ensure \(d\ge e^{-c'P}\) for a fixed \(c'>0\).

For an ordered list of two or four slices with these macroscopic gaps, write \(f\) for its density against the product of the single-slice laws \(\sigma\). There is an exponential log tail under that list's own law:
\[
         \Pr\big(|\log f|>C_m P^3+v\big)\le C e^{-c v}
                          \qquad (v\ge0).                         \tag{206}
\]
For the negative part use the integral against the product law. For the positive part take \(T_0=T/\lambda_0,\ w=d\sigma/dx\). For integer gap \(l\) the positive semidefinite kernel gives
\[
       T_0^l(x,y)\le\sqrt{T_0^l(x,x)T_0^l(y,y)} .
\]
For example use the positive semidefinite bilinear form on approximate point masses and continuity, or split at the middle with the positive one-step form in the odd case. Integrate diagonal kernels using the ordinary integer trace. The expectation of \(T_0^l(x,x)/w(x)\) under \(\sigma\) is \(e^{H_T(l)}\le e^{C_m P^3}\) by (158). Bound the cyclic product for \(f\) by the product of these one-coordinate bounds to power \(1/2\) over both ends of each gap, dropping the denominator \(\operatorname{Tr}T_0^n\ge1\). A union bound and Markov's inequality prove (206).

Use \(A=Y_a,\ B=Y_b,\ C=Y_c\) of §31.2 here. The mutual information difference
\[
            I(A;B)-I(A;C)=I(A;B\mid C)
                                \le C_m P^3 d                       \tag{207}
\]
follows as follows. Equality uses the exact conditional independence \(A\perp C\mid B\). The difference is \(D(AB)-D(AC)-D(B)+D(C)\), using entropy relative to the product of all indicated single-slice marginals. For the two comparisons of the same slice count use the movement estimate and the pointwise inequality in §22.3. On the part \(f>f'\), bound the integral of \((f-f')(1+|\log f|)\) by \(d(1+C_mP^3+v)\) plus the integral of the excess above the log threshold in (206); do the same with roles interchanged. Take \(v=C'\log(2/d)\) when \(d\le1\), which costs at most \(O_m(P)\) by the floor in \(d\). This gives (207). For \(d>1\) the desired TV assertion is trivial.

With \(v(B),w(C)\) the square-root posteriors of \(A\) as in §22.4, we have \(\mathbb E\|v-w\|^2\le I(A;B\mid C)\), again using the exact separation by \(B\). Project on the spatial-shift-odd subspace and use (145) on \(B,C\), by the second geometry of \(\rho'_m\). This proves
\[
                   \mathbb E\|w_-\|^2\le C_m(P^3d+\delta).
\]
Here the conditional law of \(A\) given \(C=x\) is \(K(x,dy)\) by reversibility. Put \(R h(y)=h(Sy)\) for the simultaneous spatial involution on the two slices of the state, and \(Q_-=K(I-R)/2\). This operator has density \((k(x,y)-k(x,Sy))/2\) relative to \(\pi\), where \(K\) has density \(k\). The kernel commutes with \(R\) by simultaneous symmetry, so \(Q_-\) is symmetric and
\[
                 \|Q_-^2-Q_-\|_{\rm av}\le e .
\]
Write \(p(x)=\int |Q_-(x,y)|\,d\pi(y)\), using the same symbol for the density. This is precisely the one-row shift TV, hence \(0\le p(x)\le1\), and \(p(x)^2\le4\|w_-(x)\|^2\) by Cauchy–Schwarz on the difference of two squares. On the other hand
\[
      \int p\,d\pi\le e+\|Q_-^2\|_{\rm av}
              \le e+\int p^2\,d\pi ,
\]
by taking absolute values in the product kernel and using symmetry. Thus the mean \(p(1-p)\) is at most \(e\) and in particular the mean \(p\) is bounded by \(C_m(P^3 d+\delta)\). This is the full shift TV of \(Y_a,Y_c\). Use the same bridge and forward channels as in §31.2 and let \(N\) tend to infinity. The trivial TV bound covers the case of a large right side. This proves (205).


## 32. A signed transition estimate without the entropy loss

**PROVED (SU(2), S for the application).** With precisely the translation-difference tests of §31.4, the factor \(P^6\log(2+P)\) of (205) can be reduced to \(P^3\log(2+P)\). The mechanism is an estimate on a symmetric signed kernel whose absolute row sums are at most one. In particular the estimate does not need to count the shift-invariant sectors, or even to control their mixing.

**PROVED (general kernel inequality).** Use the norm conventions of §31.1. Let \(Q\) be a symmetric real kernel with density \(q(x,y)\) relative to a probability \(\pi\), with \(p(x)=\int |q(x,y)|\,d\pi(y)\le1\) almost everywhere. Then
\[
 \boxed{\quad
   \|Q\|_{\rm av}\le C\left(\|Q^2-Q\|_{\rm av}
          +\sup_{|f|,|g|\le1}|\langle f,Qg\rangle_\pi|\right) .
   \quad}                                                         \tag{208}
\]
Here \(C\) is numerical. The scalar functions in the supremum are real. We give the proof on the standard probability spaces used here, or with separable \(L^2\).

Set \(e'=\|Q^2-Q\|_{\rm av}\), \(b(x,y)=|q(x,y)|\), \(B\) the kernel with that density, and \(M=\int p\,d\pi\). Since \(B^2\ge|Q^2|\) entrywise and \(\int p^2\le M\),
\[
           M-\int p^2\,d\pi\le e',\qquad
           \|B^2-B\|_{\rm av}\le2e'.
\]
For the second bound the integral of the nonnegative difference between \(B^2\) and the absolute density of \(Q^2\) is at most \(e'\). All products below are integrable by the row bounds and Cauchy–Schwarz.

We first show
\[
             M\le C(e'+W),\qquad
 W=\int b(x,y)\sqrt{b(x,z)b(y,z)}\,d\pi(x)d\pi(y)d\pi(z).           \tag{209}
\]
On ordered triples abbreviate \(a=b(x,y),\, h=b(y,z),\, c=b(x,z)\). Use the positive path measure \(d\lambda=a h\,d\pi^3\) of mass \(\int p^2\,d\pi\). Then
\[
                \lambda(c\ge h)\le W,\qquad
                \lambda(c\ge a)\le W.
\]
Indeed on the first event \(a h\le a\sqrt{c h}\), and use reversal for the second one. For \(p(x)>0\) let \(m_x\) be a lower quartile of the density value \(b(x,y)\) with \(y\) sampled from \(b(x,y)d\pi(y)/p(x)\). Thus at least a quarter of the row mass has value \(\le m_x\) and at least three quarters has value \(\ge m_x\). The usual infimum quantile, equivalently using rational thresholds, is measurable, finite and positive on such rows. Set it to zero on the null-mass rows.

The mass of paths crossing the threshold of the first vertex downwards obeys
\[
        \lambda(a\ge m_x,\ c<m_x)\le 2e'+W.
\]
In fact \(\lambda(a\ge m_x)\) is at most the integral of \(b(x,y)1_{\{a\ge m_x\}}\) since \(p(y)\le1\). The mass \(\lambda(c\ge m_x)\) is at least that same integral minus \(2e'\) by the \(B^2-B\) bound. Any crossing upwards has \(c\ge a\).

Now the edges \(a\ge m_x,m_y\) carry at least \(M/2\) of the measure \(a\,d\pi^2\), by symmetry and the two quartile bounds. At least \(M/4\) also have \(m_x\ge m_y\), by reversing an edge. From these oriented edges, the mass of paths with \(h\le m_y\) is at least
\[
                          (M/4-e')/4 ,
\]
since the last step contributes at least \(p(y)/4\) and \(\int a(1-p(y))\,d\pi^2\le e'\). But on these paths either \(c<m_x\), a downward crossing, or \(c\ge m_x\ge m_y\ge h\). Their mass is at most \(2e'+2W\). This proves (209). It is useful that a different threshold can be used at every vertex. The argument gives a fixed fraction of overlap even for densities spread over arbitrarily many sizes.

To restore the signs set \(s(x,y)=\operatorname{sign}(q(x,y))\), with value zero at zero, and \(v_x(z)=s(x,z)\sqrt{b(x,z)}\) in real \(L^2(\pi)\). These vectors have norms at most one. We have
\[
  \int s(x,z)q(x,y)q(y,z)\,d\pi^3 \ge M-e'.
\]
Subtract from \(\int a h\,d\pi^3\le M\). On the region where the product of the three signs is negative this difference of integrands is \(2a h\), and elsewhere it is nonnegative. Thus the \(a h\) mass of that region is at most \(e'/2\). By symmetry the same bound holds with \(a c\). Since \(\sqrt{c h}\le(c+h)/2\), we get
\[
           W\le e'+\int q(x,y)\langle v_x,v_y\rangle\,d\pi^2 .
\]
Apply the sign proof of (129), with separate padding axes if needed, to the signed integral against \(q\,d\pi^2\). Fubini applies since its variation is finite. This bounds the last integral by a numerical constant times the scalar supremum in (208). Together with (209) this proves (208).

**PROVED (application).** Apply (208) to \(Q_-=K(I-R)/2\) of §31.4. Its absolute row integrals are at most one since they are TV distances. The first term in (208) is at most \(6d\) by the near-idempotence in §31.2 with §31.4's movement estimate. The scalar term is at most \(C\delta\) by the second geometry of \(\rho'_m\), since the states here are the two end pairs \(Y_a,Y_c\) and all four time slices are separated. Finally \(\|Q_-\|_{\rm av}\) is the full shift TV between those pairs. By the separate bridges and forward channels we obtain
\[
 \boxed{\quad
   \limsup_N d_{\rm TV}(q_{P,N},S_2q_{P,N})
    \le C_m P^3\log(2+P)
                     \sqrt{\limsup_N\rho'_m(P,N)+e^{-c_mP}} .
    \quad}                                                        \tag{210}
\]
No entropy continuity or posterior comparison in (206)–(207) is needed here. The unproved input for this route is still decay for the specified translation-difference products, including the time differences.


## 33. Shortening a gap costs only a bounded probe, except for an exponentially small error

**PROVED (SU(2), S for the applications).** The square root in the ordinary product estimate (201) can be dropped, along with the logarithm, and the one in (210) can be dropped at the cost of logarithms. Moreover **two bands against two bands** suffice for a test of the full dependence. First we give the new transfer argument. It works with the actual coupling of the one cube.

### 33.1. Reversing one step of a bridge

**PROVED.** Normalize \(T\) by its largest eigenvalue, and denote its integer power kernels by \(K_j=(T/\lambda_0)^j\). Take \(t\ge16\), \(s_0=\lceil t/4\rceil\), \(1\le u\le t/8\) integral, \(k=\lfloor(t-2s_0)/u\rfloor\), and \(D(x,y)=\sqrt{K_{2s_0}(x,x)K_{2s_0}(y,y)}\). We have
\[
         K_{t+2u}(x,y)\ \ge\
           K_t(x,y)\left(\frac{K_t(x,y)}{D(x,y)}\right)^{2/k}.     \tag{211}
\]
Here \(k\ge t/(4u)\), and \(K_t(x,y)\le D(x,y)\) by positivity of the form and monotonicity of the diagonal. The latter follows by writing a diagonal entry at length \(v\ge2\) as \(\langle K_1(x,\cdot),K_{v-2}K_1(x,\cdot)\rangle\) with the zeroth power the identity. This estimate is pointwise for the positive continuous kernels of §2.

Fix \(x,y\) and put \(F_s(z)=K_s(x,z),\ G_s(z)=K_{t-s}(z,y)\). Let \(P_s\) have density \(F_s G_s/K_t(x,y)\); these are the bridge marginals. Write \(L_s=\mathbb E_{P_s}\log(F_s/G_s)\). For \(s=s_0,s_0+u,\ldots,s_0+(k-1)u\), take two successive selected positions \(z,w\) in this bridge with density
\[
                  F_s(z)K_u(z,w)G_{s+u}(w)/K_t(x,y).
\]
Its expectation of
\[
                  \frac{F_{s+u}(w)G_s(z)}{F_s(z)G_{s+u}(w)}
\]
equals \(K_{t+2u}(x,y)/K_t(x,y)\), by symmetry of the middle kernel and gluing in the order \(x,w,z,y\). Its expectation of the **logarithm** is \(L_{s+u}-L_s\). Thus Jensen and summation give a lower bound \(L_{s_0+ku}-L_{s_0}\) on \(k\) times the log of the kernel ratio. Jensen again gives
\[
 L_{s_0}\le\log\{K_{2s_0}(x,x)/K_t(x,y)\},\qquad
 -L_{s_0+ku}\le\log\{K_{2s_0}(y,y)/K_t(x,y)\},
\]
using \(t-s_0-ku\ge s_0\) and diagonal monotonicity. This proves (211). The reverse step uses reversibility of a positive kernel, without a differential generator.

**CHECKED by this solver (failed alternative).** A midpoint lower bound on \(\langle h,K_l h\rangle\) at a single length \(l\) does not interpolate to the required lower bound between \(0\) and \(l\) by log convexity. The log-convex interpolation inequality is an upper bound. The bridge argument avoids this sign problem.

**PROVED (shortening probe).** Return to the \(n\)-cube. Inside an empty gap take a probe interval of length \(a=2\lfloor n/32\rfloor\). For its endpoint arrays \(x,y\), put
\[
            R_v(x,y)=K_{a-v}(x,y)/K_a(x,y)
\]
for nonnegative **even** \(v\le c_0 n/P^3\), with a sufficiently small fixed \(c_0>0\). Uniformly for these choices, the positive variable can be clipped above at a constant \(C_0\) with
\[
                   \mathbb E(R_v-C_0)_+\le C e^{-c P^3}.           \tag{212}
\]
For \(v>0\) use (211) at \(t=a-v,\ u=v/2\). In the cube measure weighted by \(R_v\) the two endpoints have unnormalized density \(K_t(x,y) K_{n-a}(x,y)/\operatorname{Tr}K_n\). The integral of \(D(x,y)/K_t(x,y)\) against that measure is at most
\[
          \int D(x,y) K_{n-a}(x,y)\,dx\,dy
                  \le\operatorname{Tr}K_{2s_0}\le e^{C P^3}.
\]
Here the first integral is the quadratic form of a contraction on \(x\mapsto\sqrt{K_{2s_0}(x,x)}\); use (158). By (211) the event \(R_v>C_0\) implies \(D/K_t>C_0^{k/2}\), with \(k\ge c P^3/c_0\). Taking \(\log C_0\) large enough proves (212). At zero the ratio is one. This is a bound under the **weighted** law. Controlling just the original probability of clipping would be insufficient.


### 33.2. Linear dependence on ordinary product covariances

**PROVED.** Write \(\eta_m^{(r)}(P,N)\), \(r=2,4\), for §22's \(\eta_m\) with up to \(r\) bands for the second test, so that \(\eta_m^{(4)}=\eta_m\). For the first test it suffices here to allow two bands. As in (126), consider any two placements of \(r\) ordered bare slices, with the same cyclic order and gaps \(\ge n/6-O(1)\). We have
\[
            d_{\rm TV}(\pi,\pi')\le
              C_m P^3(\eta_m^{(r)}(P,N)+e^{-c_mP})+o_{N;P}(1).
                                                                    \tag{213}
\]
Write \(\delta_r=\eta_m^{(r)}(P,N)+e^{-c_mP}\) with a suitable small \(c_m\). For any test \(G\) of the \(r\) slices, \(|G|\le1\), place the probe of §33.1 inside a gap, centered to the nearest step. Both ends meet the separation requirements of §22.2. By (212) and that comparison with the coarse bands,
\[
                     |\operatorname{Cov}(G,R_v)|\le C_m\delta_r.
\]
The normalized tilted expectation of \(G\) is exactly the expectation in length \(n-v\) with that gap shortened, at unchanged coupling and transverse sizes. The normalizing factor is \(\mathbb E R_v=\operatorname{Tr}K_{n-v}/\operatorname{Tr}K_n\ge1\). Thus this change costs at most \(C_m\delta_r\).

For two placements at the original length \(n\) differing by motion of a single mark by \(v\), shorten the decreasing gap in the original placement by \(v\), and the increasing gap in the new placement by \(v\). Both operations give the **same** list of gaps at length \(n-v\), so the desired change costs at most \(2C_m\delta_r\). Only covariances on the original torus were used. Interpolate the positions linearly as after (126), now in \(O(P^3)\) equal increments, rounding to the original parity of each position at each stage. Move each changing position separately per increment. Choose the implicit constant sufficiently large that each change is at most \(c_0 n/P^3\) for large \(N\) at fixed \(P\). During an increment all gaps are at least \(n/6-O(n c_0/P^3)-O(1)\), retaining the strict separation margins used for the probes. The final parity corrections of at most one step per mark cost \(o_{N;P}(1)\) by (133) and its first difference consequence in §24.1. This proves (213).

Use (213) with \(r=4\) in §31.2. The product covariance of the outer pairs there is bounded by \(C_m\delta_4\) as before. Thus
\[
 \boxed{\qquad
   \limsup_N d_{\rm TV}(q_{P,N},q_{P,N}^{(1)}\otimes q_{P,N}^{(2)})
       \le C_m P^3(\limsup_N\eta_m^{(4)}(P,N)+e^{-c_mP}).
   \qquad}                                                        \tag{214}
\]
The same estimate holds for \(\limsup_N M(n)\) when the right side is small enough, by projection to the two center slices and (105). Consequently the polynomial tests (204) under **common** bare coupling improve to
\[
 \begin{array}{ll}
  \bar\eta_m^{(4)}(P)=o(P^{-12})&\text{on an unbounded represented list},\\
  \bar\eta_m^{(4)}(P)=o(P^{-9})&\text{on a represented dyadic sequence},\\
  \bar\eta_m^{(4)}(P)=o(P^{-7})&\text{on all large multiples of four, represented}.
 \end{array}                                                       \tag{215}
\]
Here and below a bar on a test quantity means the limsup over \(N\). In (131) it now suffices to take \(a>24,18,14\), respectively. This follows from the same propagation \(O(P^{-a/2})\) in §22.5. The common coupling is used for the bootstrap in §31.3; neither (213) nor (214) needs it.


### 33.3. Permuting six slices from two-slice data only

**PROVED.** Take the six slices \(X_i\) of §22.3, with joint law \(\nu\). Let \(d\) bound the TV distances between **all the two-slice laws**, ordered in either direction. We can take \(d\) from (213) with \(r=2\); a two-slice law is symmetric by reflection. For every permutation \(\psi\) of the six slots,
\[
                    d_H^2(\nu,\psi_*\nu)
                             \le C_m P^3 d + C e^{-cP^3}.          \tag{216}
\]
The reason that only two-slice laws enter is that the logarithm of the cycle density is a sum of two-slice terms. We must control the negative parts of those terms under *other* placements, where small kernels could cause a problem. We give a truncation proof.

Let \(w\) be the positive density of the common one-slice law \(\sigma\) against Haar, and for each of the six gap lengths \(l\) put
\[
          k_l(x,y)=K_l(x,y)/\sqrt{w(x)w(y)}.
\]
These are kernels on \(L^2(\sigma)\) unitarily equivalent to \(K_l\) by multiplication by \(\sqrt w\). Thus the density of \(\nu\) relative to \(\sigma^6\) is the cyclic product of the six \(k_l\)'s divided by \(\operatorname{Tr}K_n\). Increase each \(k_l\) to \(k_l+e^{-P^3}\) and normalize, obtaining \(\nu^+\). Its unnormalized integral differs from the old one by at most \(C e^{-P^3}\). Indeed each new term contains at least one constant kernel, a projection of rank one, and the remaining operators have norm at most one. Hence
\[
           D(\nu\|\nu^+)\le C e^{-P^3},\qquad
                       d_H^2(\nu,\nu^+)\le C e^{-P^3}.
\]
The logarithms of the new factors are bounded below by \(-P^3\). On any pair with marginals \(\sigma\), the positive excess of a log above \(C_m P^3\) has expectation at most \(C e^{-cP^3}\) for a large enough constant. Indeed use
\[
                k_l(x,y)\le\sqrt{k_l(x,x)k_l(y,y)},\qquad
          \int k_l(x,x)\,d\sigma(x)=\operatorname{Tr}K_l\le e^{C P^3}
\]
as in (206), then Markov's inequality and integration of the log tail. The added constant kernel changes the upper estimate by at most a constant in the positive log bound.

Subtract \(D(\nu\|\nu^+)\) from \(D(\nu\|\psi_*\nu^+)\). Normalizers cancel, leaving differences of expectations of the same six two-slice logarithms on two placements each. Truncate above at \(C_m P^3\), use the preceding excess bound, and compare each truncated expectation by \(d\). We obtain \(D(\nu\|\psi_*\nu^+)\le C_m P^3 d+C e^{-cP^3}\). The Hellinger triangle inequality proves (216). This proof avoids an assumption of exchangeability or of uniformly bounded negative log likelihoods of the original kernels.

Use pairs
\[
              A=(X_0,X_1),\qquad B=(X_5,X_2),\qquad C=(X_3,X_4)
\]
and let \(\psi\) interchange \(B,C\) as ordered pairs. Under \(\nu\) the conditional law of \(A\) given \(B,C\) is a function of \(B\) alone by the exact two flanking slices. Under \(\psi_*\nu\) it is that same function of \(C\). Write \(v(B)\) and \(v(C)\) for their square-root densities in \(L^2(\mathcal L_\nu(A))\). Versions on all needed arguments are supplied by the strictly positive densities. We have
\[
                 \mathbb E_\nu\|v(B)-v(C)\|^2
                       \le 4 d_H^2(\nu,\psi_*\nu).
\]
In fact first change just the marginal on \(B,C\) of the permuted law back to the original one, keeping its conditional kernel. The Hellinger cost of that marginal change is at most the Hellinger distance of the full laws by projection. Now square the triangle inequality.

The covariance between tests of \(B\) and of \(C\) is bounded by \(C_m\delta_2\). Apply (129). Then
\[
   1-\langle\mathbb E_\nu v(B),\mathbb E_\nu v(C)\rangle
                            \le C_m(P^3d+\delta_2)+C e^{-cP^3}.
\]
Since the two vector means have norm at most one, \(1-\|\mathbb E_\nu v(B)\|^2\) satisfies the same bound up to a factor two. The last part of §22.4 applies to \(A\) against the **whole** of \(B,C\), as the true posterior there is \(v(B)^2\). Projecting to \(X_0,X_3\) controls the center-slice affinity. Also \(A,C\) are the endpoint pairs of two opposite intervals of length \(\lfloor n/6\rfloor\), sufficient to include the cones for the requested slabs after a common integer time translation on the bare grid. The conditional bridges are separate. We conclude
\[
 \begin{split}
 \limsup_N d_H^2(q_{P,N},q_{P,N}^{(1)}\otimes q_{P,N}^{(2)})
             &\le C_m P^6 (\bar\eta_m^{(2)}(P)+e^{-c_mP}),\\
             \limsup_N M(n)&\le C_m P^6 (\bar\eta_m^{(2)}(P)+e^{-c_mP})
                             \quad\text{when the bound is small}.
 \end{split}                                                       \tag{217}
\]
The first line uses Hellinger contraction under a channel, also obtained by conditional Jensen. Thus, with common coupling, the analogues of (215) for **two against two** have exponents \(15,12,10\), respectively. This test requires only the probe against a pair and the indicated two pairs against one another. We will reduce the latter requirement further below.


### 33.4. Two prescribed half-period shifts suffice in product tests

**PROVED (conditional estimate).** Denote by \(\alpha_S\) the supremum in the original **two slabs** of the scalar tests
\[
            \left|\mathbb E[(F-S F)G]\right|,\qquad |F|,|G|\le1,
\]
with \(F\) on one slab and \(G\) on the other, at the sufficiently late test level \(m\). Use a second number \(\alpha_t\), with just one geometry. At an arbitrary time \(w\), take \(F\) on two narrow bands about \(w\pm P/48\), and \(G\) on two about \(w\pm r\), \(P/19\le r\le P/2-P/19\). Each narrow band has half-width \(P/512\). Put
\[
                 \alpha_t=\sup|\mathbb E[(F-\tau_{P/2} F)G]| ,
\]
where \(\tau_{P/2}\) is the **time shift** by half the period. Use the same scalar bounds. The centers can be specified in physical time as in §22. This additional test is restricted to pairs symmetrically placed about the probe center. The four bands of the two copies of the probe are separate from the two of \(G\). Let
\[
        \Delta_t=\limsup_N\alpha_t+e^{-c_mP},\qquad
        \Delta_S=\limsup_N\alpha_S+e^{-c_mP}.
\]
Then, for any fixed output level on the left,
\[
 \boxed{\qquad
       \limsup_N d_{\rm TV}(q_{P,N},S_2q_{P,N})
             \le C_m\sqrt{\Delta_S+
                P^6\log(2+P)\,(1+\log_+(1/\Delta_t))^2\,\Delta_t}.
       \qquad}                                                     \tag{218}
\]
Here \(\log_+ r=\max(0,\log r)\). In particular these **two** product-test bounds at exponential rate suffice. A static spatially and temporally translation-invariant mixture of independent groups is not charged. The temporal test is an additional unproved input; it is not a test of a spatial shift in the original pair of slabs.

**Proof of the motion estimate.** Use length \(a=2\lfloor n/48\rfloor\) for (212). Its proof is unchanged at this fixed fraction. Consider two marked slices with both gaps \(\ge n/9-O(1)\), and a probe of length \(a\) centered inside each gap. The centers are **exactly** antipodal, even after rounding if both are rounded the same way. Both pairs of endpoints and the marks have all inter-center distances \(>n/32\) with a fixed margin, since \(1/18-1/48>1/32\). The rounded centers and the two marks are within \(O(1)\) bare steps of the positions in the definition of \(\alpha_t\), with one common origin \(w\). Use smaller subbands of those test bands for the reverse reconstruction and translate the same channel by \(P/2\) for the second probe (as in §24.1). At large \(N\) the rounding differences fit in the allowed band widths. With \(G\) any fixed test of the two marks and \(\delta=\alpha_t+e^{-c_m P}\), we obtain
\[
            |\mathbb E[(R_v^{(1)}-R_v^{(2)})G]|\le C_m\delta ,
                    \quad 0\le v\le c_0 n/P^3,\quad v\text{ even},  \tag{219}
\]
by (212), where superscripts index the two probes. We need a derivative of this difference. Ordinary product covariances are not used in (219).

For \(i=1,2\) write \(f_i(z)\) for the same expectation with the single probe \(K_{a+nz}/K_a\) at \(i\), interpreting complex lengths as in §21. Both have a common disk of radius \(c/[P^3\log(2+P)]\) about zero with absolute bound \(C\), for sufficiently large \(N\) at fixed \(P\). Indeed condition \(G\) on the two probe endpoints under the **original** law, a test of absolute value at most one, and use exactly the half-disk proof of (125) with (158). Conditional integration outside the probe just supplies its \(W_0\) there. Put \(f=f_1-f_2\). Choose
\[
                        r_1=c'/[P^3\log(2+P)]
\]
with \(4r_1\) inside this disk and \(r_1\le c_0/P^3\). On \([-r_1,0]\), (219) gives \(|f|\le C_m\delta\) at the grid points \(-v/n\) of even numerator. By the Cauchy derivative bound \(O(1/r_1)\) the same estimate with a larger constant holds on the whole interval eventually in \(N\), since \(\delta\) has a fixed positive floor at each \(P\). The Taylor polynomial of degree \(D=\lceil C(1+\log_+(1/\delta))\rceil\) approximates \(f\) there to \(O(\delta)\), by the factor \(4^{-D}\). Its derivative at zero is exact for \(D\ge1\). By the polynomial endpoint derivative bound proved in §23.1, Step 4,
\[
                  |f'(0)|\le C_m r_1^{-1}D^2\delta .              \tag{220}
\]
This step uses the estimate for negative increments only, avoiding any bound for a large positive likelihood ratio at longer times.

By §22.2's derivative formula the left side is exactly the magnitude of the length-preserving derivative for moving one mark. The second derivative on a one-step move is \(O_P(1)\) as there, using (158) at a smaller fixed fraction. Summing \(O(n)\) steps, the pair laws have distances at most
\[
          d=C_m P^3\log(2+P)\,(1+\log_+(1/\delta))^2\delta
                                               +o_{N;P}(1).         \tag{221}
\]
This holds for all ordered pairs with gaps \(\ge n/9-O(1)\), by centering and moving one position, with no change of the actual time length. In passing to the limsup, the factor \((1+\log_+(1/\delta))^2\delta\) can be bounded by a constant times its value on the limsup: it is increasing near zero, and replacing it by its increasing majorant elsewhere costs only a numerical constant.

**Proof of (218).** Use a modified list of six bare times, now
\[
      0,\quad a_1=\lfloor n/6\rfloor,\quad
      a_2=a_1+\lfloor n/9\rfloor,\quad n/2,\quad n/2+a_1,\quad n/2+a_2 .
\]
Keep the notation \(X_i\) for the six slots and \(A,B,C\) from §33.3. All gaps are at least \(n/9-O(1)\), so (216) and its proof hold with \(d\) in (221). In particular \(\mathbb E\|v(B)-v(C)\|^2\le C_m P^3d+C e^{-cP^3}\). The same estimate holds with
\[
                       B'=(X_1,X_2),\qquad C'=(X_4,X_5)
\]
in place of \(B,C\), and in the reverse direction for any bounded nonnegative squared norm used below. More precisely for any such function \(0\le H\le4\) of the slots and any permutation,
\[
         \sqrt{\mathbb E_\nu H}\le \sqrt{\mathbb E_{\psi_*\nu} H}
                                               +2d_H(\nu,\psi_*\nu),
\]
by the \(L^2\) triangle inequality with the multiplier \(\sqrt H\). No extra square root on the error for squared norms is lost. Here \(v\) always means the same function defined by the original flanking kernel, not the posterior conditional on the new pair.

Use the projection to the shift-odd vectors of §24.2. The kernel satisfies \(v(Sb)=Rv(b)\) on all the pair arguments by simultaneous symmetry, using the positive density versions. The pairs \(B',C'\) lie in opposite intervals of length \(<n/8\) with fixed fractional slack, so their scalar shift products are bounded by \(C_m(\alpha_S+e^{-c_mP})\) by (75) and its version for the tested bands. To apply (75) one can translate the pair of intervals on the **bare** grid to lie strictly inside the specified slabs before reconstructing, since only the law of bare arrays is used and \(S\) commutes with this translation. Apply (145) to \(v_-(B'),v_-(C')\). Expanding the square of their difference gives
\[
             \mathbb E\|v_-(B')\|^2+\mathbb E\|v_-(C')\|^2
                          \le C_m(P^3d+\alpha_S+e^{-c_mP}) .
\]
Transfer the bound back to \(B\) by the preceding multiplier inequality. Since the posterior of \(A\) given \(B,C\) is \(v(B)^2\), the squared Hellinger distance for shifting \(A\) alone in the six-slice law is \(4\mathbb E\|v_-(B)\|^2\). Project onto \(A,C\), the actual endpoint pairs of the required wider opposite intervals. Shifting \(A\) alone has the same cost as shifting \(C\) alone by simultaneous invariance and involutivity. Fill in the separate bridges, and then apply the forward channels as in §33.3. This proves (218).

**PROVED (ordinary counterpart).** In (217) it is enough to bound two ordinary scalar covariances: the original slab product covariance of §21, and the covariance of the first probe \(F\) at \(w\pm P/48\) against \(G\) at \(w\pm r\) in §33.4. Use their sum in place of \(\eta_m^{(2)}\). Indeed the single-probe covariance gives (213) for gap fractions at least \(1/9\) by its shortening proof with the new \(a\). The probe can be centered in either gap by the choice of \(w\). For clarity about interpolation here, one can keep the first slice fixed and move just the other from its initial to its final distance on the interval \([n/9-O(1),8n/9+O(1)]\), so no successive movement error reduces the margins. For the last product use \(B',C'\) as just above, bounding \(\mathbb E\|v(B')-v(C')\|^2\) by permutation and the covariance of the original slabs by the same reconstruction. The argument of §33.3 bounds \(1-\|\mathbb E v(B')\|^2\); transfer to \(B\) by using the bounded squared norm \(\|v(B)-\mathbb E v(B')\|^2\) and minimizing over constant vectors. The center and endpoint projections then give (217) with this sum.


**PROVED (linear estimate for the shift with up to four opposite-test bands).** For completeness the stronger test \(\rho'_m\) of (205) gives, with \(\Delta=\limsup_N\rho'_m(P,N)+e^{-c_mP}\),
\[
      \boxed{\quad
        \limsup_N d_{\rm TV}(q_{P,N},S_2q_{P,N})\le
                C_m P^3\log(2+P)(1+\log_+(1/\Delta))^2\Delta .
      \quad}                                                       \tag{222}
\]
Indeed repeat (219)–(221) in §31.4's placements of two or four marks with gaps at least \(n/6-O(1)\), returning to its \(a\) and allowing its time translations between probes. Keep the two probe placements translates on the coarser grid as there. Every step applies with \(G\) the arbitrary function of the list of marks, since its conditional expectation on either pair of probe endpoints is still bounded by one. This supplies the new \(d\) in §31.4, so (208) gives (222). The same reasoning as in §33.4 gives (217) and (218) with a positive exponential floor uniform on the permitted list of periods.

**Unproved.** None of (215), the two ordinary covariance bounds in the ordinary counterpart, or the half-period input bounds of (218) has been established for these histories. The new bridge inequality (211) controls shortening a transfer interval. Its proof does not estimate the statistical dependence of the shortening probe on a remote test.


## 34. Recovering the transfer spectrum from the limiting tower at fixed period

**PROVED (SU(2), S).** Here is a cutoff-free description of the spectral obstruction. Fix a sufficiently large represented \(P\). Take any subsequential limit of the joint tower as in §11. For a time \(t\) on the physical circle define the right and left fields
\[
  \mathcal B_t^+=\bigcap_{\epsilon>0}\mathcal F((t,t+\epsilon)\times\mathrm{space}),
 \qquad
  \mathcal B_t^-=\bigcap_{\epsilon>0}\mathcal F((t-\epsilon,t)\times\mathrm{space}).
                                                                    \tag{223}
\]
Recall that membership in the open-set fields includes the buffers in §11. A variable measurable on one side at arbitrarily small positive distances will be called a one-sided germ. The two one-sided germ fields in (223) coincide modulo null sets. For two distinct times \(t,t'\), the pair of these fields separates the open time arcs, i.e. their observation fields are conditionally independent given this pair.

There is a common state space for the germs. On it there is a positive self-adjoint transfer semigroup with trace-class operators at every positive time, reproducing the limits of the normalized bare traces, both ordinary and spatially shifted. The entire semigroup can be recovered from the law of the two **antipodal germs** with the identification by time translation through \(P/2\). In this assertion and its proof it suffices to use \(t\) in \(\mathcal T\) of §16.2, a countable dense group, but we give the construction also at other specified times. No assumption of a simple leading eigenvalue in the limit will be needed.

### 34.1. Compact coordinates for the slice laws

**PROVED.** Write
\[
          b_{i,N}=(\lambda_{i,N}/\lambda_{0,N})^{d_N},\qquad
                 Z_N^0=\sum_i b_{i,N}^P .
\]
Use decreasing order with multiplicity on the nonzero spectrum and real orthonormal eigenfunctions \(\varphi_{i,N}\) in the slice Haar space. Take them also as eigenfunctions of the spatial shift \(S\), with signs \(\epsilon_{i,N}\). The letter \(b\) with two indices here is a spectral value, unrelated to the calendar. We can pad lists by zeros if necessary. By (193) and the last paragraph of §30, at every fixed \(s>0\)
\[
                     \sup_{N\ {\rm sufficiently\ large}}
                         \sum_i b_{i,N}^s <\infty .                \tag{224}
\]
For clarity about the quantifiers: for \(s<P\) use the proof of (193) starting at \(s/2\) with the constants enlarged there. The lower bound needed on \(P\) is the one for (103) and \(P\ge s/2\); the small-length requirements are met by increasing \(C_0\), the lower mesh index and \(N\) at that fixed \(s\). For \(s\ge P\) use monotonicity. Passing to a further subsequence we can assume \(b_{i,N}\to b_i\) and the signs stabilize individually for \(b_i>0\); denote the latter by \(\epsilon_i\). Write \(I=\{i:b_i>0\}\). There is no lost trace mass: from (224) at \(s/2\) the sorted tail of \(\sum_i b_{i,N}^s\) after \(k\) indices is \(O_{s,P}(1/k)\), by bounding the largest omitted \(b_{i,N}^{s/2}\) by the sum divided by \(k\). Thus the traces converge, including with signs and with \(s_N\to s>0\), by using a smaller positive exponent for the uniform tails. Write \(Z^0=\sum_{i\in I} b_i^P\), \(p_i=b_i^P/Z^0\), and \(p_{i,N}=b_{i,N}^P/Z_N^0\).

Let \(\sigma_N=w_N\,dx\) be the one-slice law. Relative to it the normalized transfer power at integer length \(l\) has kernel
\[
  k_{l,N}(x,y)=\frac{(T/\lambda_0)^l(x,y)}{\sqrt{w_N(x)w_N(y)}},
      \qquad \phi_{i,N}=\varphi_{i,N}/\sqrt{w_N}.
\]
The density \(w_N\) is \((T/\lambda_0)^n(x,x)/Z_N^0\) by gluing. Expanding the half-power in a squared \(L^2\) row norm gives
\[
                 \sum_i p_{i,N}\phi_{i,N}(x)^2=1
                                       \quad \sigma_N\text{-a.e.}
\]
Indeed the row coefficients are the half-time eigenvalues times the corresponding eigenfunctions almost everywhere by the integral eigenvalue equation. Nullspace coefficients vanish. These assertions suffice without pointwise convergence of an eigenfunction series on a diagonal.

Use the coordinates \(z_{i,N}=\sqrt{p_{i,N}}\phi_{i,N}\) on a single bare slice; their joint values lie in the compact countable product \([-1,1]^{\mathbb N}\). Extract a limiting law \(\sigma\), dropping zero-weight coordinates, which vanish in \(L^2\). On this space \(\phi_i(z)=z_i/\sqrt{p_i}\) for \(i\in I\) are bounded orthonormal functions and \(\sum_{i\in I}z_i^2=1\) almost surely: the partial sums are bounded by one and their integrals tend to one. In particular \(\sigma\) is supported on the indicated unit sphere up to null sets. Spatial \(S\) acts on these coordinates by the measure-preserving involution \(Rz=(\epsilon_i z_i)_i\).

Define on \(L^2(\sigma)\)
\[
             k_s(z,z')=\sum_{i\in I} b_i^s\phi_i(z)\phi_i(z'),
          \qquad \mathcal K_s h=\int k_s(\,\cdot\,,z')h(z')\,d\sigma(z')
                             \quad(s>0).
\]
These positive semidefinite operators obey the semigroup rule and are trace class by (224). The kernels are **nonnegative** almost everywhere. Indeed for integer \(l_N\) with \(l_N/d_N\to s\) the finite kernels \(k_{l_N,N}\) have the same expansion with the corresponding finite-level data, converging in Hilbert–Schmidt norm for each \(N\). The tail after \(k\) terms has uniformly vanishing \(L^2(\sigma_N^2)\) norm as \(k\to\infty\), by (224). In comparing terms with limiting zero weight, drop a fixed finite number of such terms using their vanishing norms. The other finite sums are continuous functions of the coordinates with coefficients converging to their limits. Thus for nonnegative continuous tests on the product coordinate space, pass to the limit in the kernel integrals to get the assertion, using density or regularity. We shall use this mode of approximation below also for nonsymmetric insertions.

In fact the \(\phi_i\) are **complete**. The strong limit of \(\mathcal K_s\) as \(s\downarrow0\) is the orthogonal projection \(Q\) onto their closed span. It preserves nonnegativity. If \(f\) is real in its range then \(Q|f|\ge |Q f|=|f|\), so equality holds by contraction. Thus the range is closed under finite maxima and minima. Finite partial Euclidean norms of \((z_i)\) are in the range by taking suprema over finite increasingly dense sets of unit linear forms including zero as an additional test, then passing in \(L^2\). Hence \(1\) belongs to the range by monotone convergence of the squared norms. The range contains all continuous piecewise linear functions of each individual coordinate by the absolute value operation, and thus indicators of coordinate intervals by approximation including limits at endpoints. Intersect finitely many by taking minima, then use density of simple cylinder functions. This proves completeness and strong continuity at zero with \(\mathcal K_0=I\). The argument rules out an unobserved zero-time projection in this construction. No conclusion that \(1\) is a ground eigenfunction is intended.

**PROVED (cyclic laws).** For every finite list of distinct times on the circle, rounded to bare times with physical errors tending to zero, the coordinates on those spatial slices converge jointly in law to states \(Z_t\) with density
\[
                  (Z^0)^{-1}\prod_{\text{cyclic edges }i}
                      k_{s_i}(z_i,z_{i+1})                         \tag{225}
\]
relative to the product of \(\sigma\)'s, where \(s_i>0\) are the successive time gaps. Here the list contains at least two times; the one-time marginal is \(\sigma\). The proof is by the preceding finite-sum approximation. On the finite system the law on the original arrays has this product formula with \(k_{l,N}\) against the product of the single-slice measures. The integral of an absolute cyclic product is bounded by the product of Hilbert–Schmidt norms, by the trace inequality or iterated Cauchy–Schwarz with entrywise absolute values. This permits telescoping the errors, also with an arbitrary test bounded by one. On finite sums use weak convergence of products on the compact coordinate spaces, discarding the vanishing-weight terms first. The same proof gives the following additional fact: the TV of a finite list of **bare arrays** to its version shifted by \(S\) on any specified sublist converges to the TV in (225) for \(R\) on those states. Indeed apply the absolute value to the difference of the two product densities before integrating. The common product prior is shift invariant, and the finite continuous functions for the shifted terms just use the corresponding signs. Hellinger distances converge as well, by the bound of squared Hellinger by variation, or the corresponding square-root integrals with nonnegative parts of the approximants.

Use simultaneous extraction with the tower on any countable time set containing \(\mathcal T\), by compactness on countable products. The cyclic process is continuous in mean square on bounded continuous coordinate tests, in the sense
\[
              \mathbb E |f(Z_{t+h})-f(Z_t)|^2\longrightarrow0 .
\]
Indeed expand the two-time formula first on the long gap \(P-h\), \(h>0\). The product expectation is
\[
         (Z^0)^{-1}\sum_i b_i^{P-h}
            \langle f\phi_i,\mathcal K_h(f\phi_i)\rangle
                          \ \longrightarrow\ \int f^2\,d\sigma
\]
by (224), strong continuity and the diagonal sum with coefficients \(p_i\). The same holds on the other side. Approximation in \(L^2(\sigma)\) gives continuity for all square-integrable \(f\). In particular the coordinates extend from the countable dense group to each real time by \(L^2\) limits on the same probability space. Their laws are (225) by continuity at strictly positive gaps, and rounding to nearby bare positions on another extraction gives the same joint variables by this argument. These statements concern specified times and do not claim continuous sample paths.


### 34.2. The states are measured by arbitrarily thin one-sided observations

**PROVED.** First recover \(z_i(Z_t)\) at each \(t\in\mathcal T\) from observations on any open arc about \(t\). Here \(z_i(Z_t)\) means coordinate \(i\) of the state. Take \(t'\ne t\) very close to \(t\) in the same countable group. At finite cutoff let \(f,z'\) denote the same \(i\)-th coordinate on the two bare slices; both are bounded by one. At a fixed large index \(j<N\) take \(Y\) to be the level-\(j\) band of half-width \(w_j=d_j^{-1/4}\) about \(t\). Its entire observation with the required buffers fits inside the given arc for sufficiently large \(j\).

For each fixed separation of \(t,t'\), once \(w_j\) is sufficiently small the law of the two slices and \(Y\) is within \(\epsilon_j\to0\) in TV of the law resampling the first slice independently of the second given \(Y\), with the **true** conditional. The errors are uniform in \(N>j\) here. This is the one-band argument of (134): at levels \(k>j\) keep widths \(w_k=d_k^{-1/4}\) down to the bare slice, and a far region containing the other slice with the successive buffer margins \(w_{k-1}-w_k\). Their total is less than \(w_j\). The margin in level-\(k\) sites is at least \(c d_k^{3/4}\) before negligible rounding. Equations (66), (83), (84) therefore cost at most
\[
              C\sum_{k>j} (P d_k)^4\exp(-c d_k^{3/4}/b_k^C)=o_j(1).
\]
The same disintegration as there restores the true conditional and joint marginal. Only the actual grid is needed. Consequently with \(g_N(Y)=\mathbb E[f\mid Y]\) we have
\[
 \mathbb E(f-g_N)^2=\mathbb E[(f-g_N)f]
                 \le 2\|f-z'\|_2+4\epsilon_j .                    \tag{226}
\]
The part with \(z'\) in place of \(f\) on the right of the inner product vanishes in the resampled law.

For fixed \(j,P\) the functions \(g_N\) have bounded equicontinuous versions on the compact band space. The likelihood of \(Y\) conditional on the whole bare field has uniformly bounded log increments in each of its finitely many link variables, by the last product noise as in §23.1. Taking the conditional expectation of the bounded \(f\) by likelihood tilting gives this equicontinuity, since the normalized densities at two band values differ by ratios bounded by the exponential of twice the log-increment bound. Thus along a further subsequence the left side of (226) converges to the squared distance to some function of the same observation, by uniform convergence and joint weak convergence. The norm on the right converges by the two-time laws. First choose \(t'\) close by mean-square continuity, then \(j\) large, to see that the limiting state coordinate belongs to the closed \(L^2\) subspace for the arc. This conclusion on the extracted law does not require identifying the functions obtained on different subsequences. For every real \(t\), approach it from inside either neighboring open interval by such grid times and use continuity once more. We have proved
\[
                     \sigma(Z_t)\subset \mathcal B_t^\pm            \tag{227}
\]
with completions. In this formula \(\sigma(Z_t)\) denotes the generated sigma field, distinct from the one-time probability \(\sigma\).

### 34.3. Conditioning the open arcs

**PROVED.** Consider \(t,t'\) with clockwise gaps \(s,P-s\). Let \(D,E\) be real continuous cylinder tests of the tower, of absolute bound one, with the prescribed buffers strictly inside the respective open arcs. We justify that conditioning on \(Z_t,Z_{t'}\) makes these tests independent. On the finite system each test becomes a bare insertion by conditional averaging, with the product of the averages for their product. Relative to the one-slice prior in §34.1, use the same kernel normalization for an insertion over a bare interval of length \(l\): divide the insertion kernel by \(\lambda_0^l\sqrt{w_N(x)w_N(y)}\). Its absolute value is bounded by \(k_{l,N}\); its operator norm is at most one. Leaving positive physical margins at both ends of the arc, the entire insertion is
\[
              k_{l_1,N}\, A_N\, k_{l_2,N}
\]
as an operator, with \(l_i/d_N\) tending to fixed positive lengths and \(\|A_N\|\le1\). Choose the inner endpoints at fixed physical positions with vanishing rounding error.

The two margin factors give the same finite-sum approximation used in (225). In fact the error of truncating either one in Hilbert–Schmidt norm controls the resulting error in the full insertion in that norm, by the operator norm bounds. For the remaining finite matrix of \(A_N\) in the \(\phi_{i,N}\) coordinates pass to convergent subsequences. Its limit defines a contraction \(A\) by testing finite coordinate vectors and using completeness. This gives a limiting kernel
\[
                 a=\mathcal K_{s_1} A\mathcal K_{s_2},
                  \qquad s_i=\lim l_i/d_N ,
\]
with \(|a(z,z')|\le k_s(z,z')\) almost everywhere, by testing nonnegative continuous functions on the product coordinates as in §34.1. Similarly obtain \(e\) with \(|e|\le k_{P-s}\) on the reverse arc. For a bounded continuous test \(J\) of the two endpoint states, the expectation of its product with the two arc tests is
\[
              (Z^0)^{-1}\int J(z,z')a(z,z')e(z',z)\,
                                             d\sigma(z)d\sigma(z').
\]
This follows from the finite trace gluing, the finite-sum limits and the product Hilbert–Schmidt estimate. For just one test replace the other kernel by its ordinary arc kernel. With (225) these three formulas give the two conditional expectations \(a/k_s,\ e/k_{P-s}\) and their product, on the positive joint density set. Extraction for a given pair of tests suffices, since the resulting identities are for the joint law already extracted. If the endpoints are at other real times, add them at the start of the extraction, using mean-square continuity as in §34.1. Density of continuous cylinders extends the conditional independence to the whole two open-arc fields. In particular this holds without a lower bound on a limiting kernel.

**PROVED (no extra one-sided germ).** We prove the reverse inclusion in (227). Take \(t=0\) as notation for the time in question, and let \(G\) be any bounded continuous tower cylinder of absolute bound one whose buffers lie in the punctured time interval \((0,P)\). For small \(h>0\), it lies in \((h,P)\). Then
\[
           \mathbb E[G\mid Z_0,Z_h]\ \longrightarrow\
                       \mathbb E[G\mid Z_0]\quad\text{in }L^2 .     \tag{228}
\]
Here \(h\) can tend to zero through a fixed countable sequence. To check the convergence choose once and for all an inner interval enclosing the reads of \(G\) with endpoints at distances \(a_0,b_0>0\) from \(0,P\). Pass to a further common subsequence for the middle contraction \(A\) as in §34.3; it is the same at every \(h<a_0/2\). The numerator of the conditional formula on the long arc is the kernel of \(\mathcal K_{a_0-h} A\mathcal K_{b_0}\), evaluated at \((Z_h,Z_0)\). Its denominator is \(k_{P-h}(Z_h,Z_0)\). The numerator converges in \(L^1\) to the diagonal value at \(Z_0\) of \(\mathcal K_{a_0} A\mathcal K_{b_0}\), defined by the eigenfunction series. In detail the series uses coefficients \(b_i^{a_0-h}b_l^{b_0}\langle\phi_i,A\phi_l\rangle\); each product \(\phi_i(Z_h)\phi_l(Z_0)\) has \(L^1\) norm at most one by the marginals. Thus (224) gives summable uniform tails and each fixed term converges by mean-square continuity. The denominator converges similarly to \(\sum_i b_i^P\phi_i(Z_0)^2=Z^0\) almost surely as a diagonal identity, with convergence of the off-diagonal evaluations in \(L^1\). The ratios therefore converge in probability to a function of \(Z_0\), and in \(L^2\) by their bound one. Conditioning again on \(Z_0\) identifies that limit, proving (228).

If \(H\) is bounded in the right-hand germ it belongs to \(\mathcal F((0,h)\times\mathrm{space})\) for each such \(h\). Conditional independence of the arcs gives
\[
         \mathbb E[H G]=\mathbb E[H\,\mathbb E(G\mid Z_0,Z_h)]
                      =\mathbb E[H\,\mathbb E(G\mid Z_0)]
\]
where the last equality uses the limit in (228). These punctured-arc tests are dense in the punctured-arc space containing \(H\), so \(H=\mathbb E[H\mid Z_0]\) in \(L^2\). The left-hand argument reverses the two arcs. This proves
\[
                     \mathcal B_t^+=\mathcal B_t^-=\sigma(Z_t)
                          \quad\text{modulo null sets}.            \tag{229}
\]
It follows also that the intersection of the fields of two complementary open arcs is exactly the field of their two endpoint states, since that field is contained in both by (229), and conditional independence makes any variable measurable on both sides conditionally constant. These statements about one-sided fields do not require a claim that a larger two-sided germ contains no extra variables.


### 34.4. Intrinsic reconstruction and full-variation comparisons

**PROVED.** At times \(0,P/2\), the identification of the two germ fields by a shift of time by \(P/2\) is intrinsic to the tower. Indeed this displacement is on every grid, and on finite systems it takes each slice coordinate function to that same function at the translated time. The joint limiting law preserves simultaneous translation of the fields and coordinates, by passage through continuous cylinder tests; now use their measurability in (229). The same proof identifies the spatial \(S\) acting on the germ with \(R\). The tower law alone therefore gives the following construction, up to measure-space identification. Use any countable generators of the time-zero germ modulo null sets for a state variable, and their time translates for the antipodal one. Such generators exist by (229), or by separability. Denote the common measure by \(\sigma\) in these coordinates. The square root of the density of that pair relative to \(\sigma^2\), as an integral operator \(L\), obeys
\[
       L=(Z^0)^{-1/2}\mathcal K_{P/2},\qquad
       \mathcal K_s=(L/\|L\|_{\rm op})^{2s/P},\qquad
                        Z^0=\|L\|_{\rm op}^{-2}.                  \tag{230}
\]
Indeed (225) gives the square of the first kernel and nonnegativity fixes the root; \(\mathcal K_{P/2}\) has norm one since \(b_0=1\). Use spectral powers for the second identity. A change of generating coordinates induces the same \(L^2\) identification on both ends. This proves (230) including when the individual eigenfunctions had to be selected by a further subsequence.

In particular, along the original tower subsequence, for every integer \(l_N\) with \(l_N/d_N\to s>0\) the two traces
\[
           \operatorname{Tr}(T/\lambda_0)^{l_N},
                  \qquad \operatorname{Tr}\big(S(T/\lambda_0)^{l_N}\big)
\]
converge to \(\operatorname{Tr}\mathcal K_s,\ \operatorname{Tr}(R\mathcal K_s)\), respectively, writing \(R\) also for its composition operator. Every further extraction gives the same answer by (224), (229), (230), using the order and sign data or the intrinsic construction. The same reasoning gives convergence for arbitrary positive real exponents with the stated limit of the rescaling. This recovers the normalized bare spectrum with its shift parities using only observations at finite levels of the limiting tower. For example an odd spectral component at finite \(P\) must survive: by §3 we have strictly positive limiting shift TV for a sufficiently late fixed output level. If \(R\) were trivial, (225) would have zero relative shift TV on any separated pair of endpoint groups, contradicting §1 and the endpoint convergence in §34.1. The conclusion is at each sufficiently large represented \(P\); it gives no uniform bound on the weight of this component from below independent of \(P\).

**PROVED.** For \(0<a<1/4\), denote by \(\mathcal D_P(a)\) the shift TV between the states at times \(-aP,aP\) and the pair at their antipodes, in (225). It can be computed with just (230) and the germ shift. It is also the shift TV on the two open-arc tower fields for the arcs of half-width \(aP\) about zero and \(P/2\). In one direction use (229) to read both pairs of endpoints from those open arcs. In the other direction apply the conditional independence of §34.3 first to one arc and then the other. The other pair of endpoint states belongs to the complementary field by (229). This gives the joint law by separate kernels depending on each arc's own endpoint pair, equivariant under \(R,S\) by simultaneous symmetry. The same argument using finite observations and approximation suffices for the TV on the generated sigma fields. Formula (1) holds in the limit as well, either by convergence of the kernel integrals with absolute values in §34.1 or directly by the semigroup property in (225), with ratios assigned zero on zero even kernels.

For each tower subsequence the actual bare TV \(\delta_N(a)\) of (75) tends to \(\mathcal D_P(a)\) at fixed \(P\). Indeed the bare slab with outgoing time edges lies between intervals including both spatial endpoints, of half-widths tending to \(aP\), with an extra mesh step if needed. Their comparisons reduce exactly to endpoints, and both converge by §34.1. Thus all further extractions give the same limit by (230). The function \(a\mapsto\mathcal D_P(a)\) is continuous on the open interval by Hilbert–Schmidt continuity at positive lengths and the product integral bound.


### 34.5. A quantitative comparison with no change of width

**PROVED (SU(2), S).** For \(0<\xi\le1/2\), fixed \(0<a<1/4\), sufficiently late \(m\) and sufficiently large \(P\), we have
\[
      \limsup_{N\to\infty}|\delta_N(a)-\delta_m(a)|
          \le C_{a,\xi}\{P^2 d_m^{-1+\xi}
                           +P^4 \exp(-c_\xi d_m^{\xi/2})\}.         \tag{231}
\]
The constants do not grow with \(m\). Thus at each such \(P\) the limit over observation levels of the cutoff limsup equals the bare limsup at that **same** width. The statement holds also for the liminf, or along any tower subsequence with the bare limit \(\mathcal D_P(a)\). The error of (231) need not be small as \(P\to\infty\) with \(m\) fixed.

To prove it, first vary the positions of a bounded number of ordered bare slices with fixed positive fractional gaps. Changing one position by one step changes the law by at most \(C P^3/n\) in TV, for large \(N\) at each \(P\). In fact keep the other slices fixed and use the scalar function of complex displacement \(nz\) in the proof of (126), with any test of absolute bound one. It is bounded by \(\exp(C P^3)\) on a fixed disk by (158) and the cyclic product Hilbert–Schmidt bound. On the real grid its absolute value is at most one. The Taylor and polynomial argument of §23.1, Step 4, with degree \(C'P^3\), bounds its first derivative on a smaller fixed interval by \(C''P^3\): approximate to error one also in the first derivative, control the polynomial maximum on a fixed interval by the grid when \(n\ge C'''P^6\), then use the **interior** first derivative bound there. Constants may depend on the gap fractions. This proves the unit-move assertion uniformly over the tests. Applying it to the four endpoint laws and using §2, changing the bare interval half-width by \(w\) in physical units costs at most \(C_a P^2(w+1/d_N)\) in the shift TV for a small enough relative change. The same bounds sandwich the difference if one uses outgoing links as in §34.4.

Now use \(w=d_m^{-1+\xi}\). It covers the §1 enlargement from the observed to bare law for sufficiently late \(m\), by S. In reverse use the proof of (75) with total **physical** buffer \(w\) to get from the level-\(m\) slabs to the bare slabs of half-width \(aP-w\). At step \(j>m\) reserve \(w\,2^{-(j-m)}\). After the block margins there remains an exponent of at least \(c\,w\,2^{-(j-m)}d_j/b_j^C\) in the estimate there. Using geometric growth and \(b_j^C\le C_\xi d_j^{\xi/4}\), this dominates \(c_\xi d_m^{\xi/2}(d_j/d_m)^{c_0}\) for an absolute \(c_0>0\): use \(2^{j-m}\le(d_j/d_m)^{\log 2/\log 3}\) and \(1-\xi/4>\log 2/\log 3\). The prefactors \(d_j^4\) can be absorbed with a smaller constant in the exponent and the remaining series summed by the same growth. This gives the second term of (231), uniformly for large \(m\); the bare interval change gives the first upon taking the limsup. No interchange using a rate of convergence of the actual level parameters is required.


## 35. A uniform energy–momentum bound in local limits

**PROVED (SU(2), S, without assuming the target).** In an infinite-volume and ultraviolet local limit, the reflected two-point spectra of local observations are supported on
\[
                               E\ \ge\ c\|\mathbf p\|_\infty       \tag{232}
\]
for a fixed \(c>0\), in physical units. This holds even for bare tests varying along the sequence with a fixed bound on their physical supports and magnitudes, in the sense below. Momentum in (232) can refer to the **unfolded** bare translation group. On a fixed observation grid it can also be reduced to the nearest representative modulo \(2\pi d_m\) in each coordinate. In particular the assertion about invariant fields in §5.1 already holds without the target. We give also an estimate on the cubes before taking \(P\) to infinity.

The mechanism is a combination of two different analytic continuations in the spatial displacement. The diagonal estimate with signed reflections first gives a strip of width proportional to the time distance, at an exponential cost in the cube of that distance. Ordinary transfer gives a bound one on two vertical lines just outside the spatial support. Between these lines the effect on the **logarithm** of the bound coming from the horizontal edges decays exponentially in the ratio of time distance to spatial support. This removes the cost for (232).

### 35.1. Spectra and a first bound on momenta

**PROVED.** Work with the represented bare cube, write \(d=d_N\), and use physical units for the translations below. Take a real bare test \(F\) bounded by one with its reads, endpoints included, within maximum radius \(R\ge1\) of the origin. Denote by \(\theta\) the time reflection, \(U\) translation of reads, and let
\[
 C(s,\mathbf x)=\mathbb E\big[F U_{s e_t+\mathbf x}\theta F\big].
\]
Take a time \(T\) on the bare grid, \(C_0 R\le T\le P/16\), with \(C_0\) a sufficiently large fixed constant. There is a finite positive measure \(\mu_T\) such that
\[
 C(s,\mathbf x)=\int e^{-(s-T)E+i\mathbf p\cdot\mathbf x}
                               \,d\mu_T(E,\mathbf p),
         \qquad  3R+1\le s\le P-3R-1 .                            \tag{233}
\]
Here and below positions in finite-system correlation identities are on the grid. To see this use §5 with a bare time interval symmetric about zero, and take a simultaneous complex eigenbasis for the positive transfer eigenvalues and the three commuting lattice translations. The insertion for the reflected test is the adjoint. At zero spatial displacement the terms are squared moduli of the matrix entries times the two transfer powers divided by the partition function. Spatial displacement multiplies each by a character, a quotient of two eigencharacters by conjugation of the insertion. Use representatives \(p_i\in[-\pi d,\pi d]\) of the corresponding frequencies \(2\pi k_i/P\), fixing one convention at the endpoints. The energy is \(d\log(\lambda_i/\lambda_j)\) in the order giving (233), of either sign on the finite torus. Use the weights at \(T\) as the masses. The two gaps are positive for large \(d\). Total mass, also after reweighting at any allowable \(s\), is at most one. All choices of reference time for this same insertion amount to the displayed reweighting.

We first claim, for each spatial axis, say \(x\), that for some \(a>0\)
\[
                     \int e^{aT |p_x|}\,d\mu_T\le e^{C T^3}.        \tag{234}
\]
We give the finite-cutoff details because restricting the difference argument to even grid moves could leave a second low-frequency window near \(\pi d\).

For every fixed \(B_1>0\) there exist small constants \(a_1,a_2>0\) such that
\[
 \left|\mathbb E F U_{T e_t+z e_x}(1-U_{h e_x})^k\theta F\right|
       \le \exp(C T^3-B_1 k),\quad 1\le k\le a_1 T d,\quad
             |z|+k|h|\le a_2 T,\quad dz,dh\in\mathbb Z .           \tag{235}
\]
For this, choose a smaller bare cube with side \(L\) grid steps, \(L=8Td+O(1)\), divisible by a fixed multiple of four so that all the finitely many strip divisors used below are available. We can use \(L\le Pd\). The smaller cube uses precisely the same bare coupling. There is no represented-history hypothesis on it. The four-axis argument at the end of §25.5, with \(b=L/2\) in all directions, gives an upper bound on the left of (235) by
\[
          e^{C T^3}|J|^{1/16}.
\]
Here \(J\) is the expectation on the smaller cube of the product of the sixteen mirrored copies of the **signed** test in (235), using any placement strictly inside the initial half-side tile. Indeed the pressure cost is bounded by \(C L^4[h(L)-h(n)]\) in the logarithm, from (155)–(156), and then by \(CT^3\) using (193). In the same way, (148) and the untwisted comparison in (149) cost at most \(e^{C T^3}\), by (193) at length \(L/(2d)\) for the ordinary rectangle and cube. Thus the analytic displacement bounds of §25.1 on the smaller cube cost at most \(e^{C T^3}\) for products of bounded tests. This includes ordinary coordinate motion for separated projections by (136), without the twist. For the smaller cube, first choose all the fixed projection margins in the argument below and take a fixed sufficiently large even strip divisor for each use, then choose the multiple for \(L\). All rounding errors in normalized coordinates are \(O(1/(Td))\).

Here are details of the projections, with lengths divided by \(L/d\). Choose reference centers for \(F,\theta F\) in the tile with common spatial coordinates \(v_1,v_2,v_3\in(0,1/2)\), and times \(v_0,v_0+1/8\) in \((0,1/2)\). There are four distinct reference times including the reflections. Choose the spatial coordinates so that \(1-2v_i\) avoids every signed difference of those times modulo one, including zero. There are only finitely many excluded values. The sixteen copies have four bits, one per coordinate, replacing a coordinate by its reflection \(1-v\) when the bit is one. For the three spatial bits \(i=1,2,3\), translate the whole group with that bit one by
\[
                              u_i(e_i+e_t).
\]
In the projection \(x_i+t\), each such group is separated from the rest at the reference positions. This persists for all small other parameters. Thus there are three fixed disks for the individual analytic estimates in the \(u_i\), holding the others at real grid positions sufficiently close to zero. Repeated projections within a group can be kept inside the same block, as in §25.1.

Choose three closed positive intervals of nonzero length in the inner eighths of these disks, small enough that on their product the single translated \(\theta F\) test of the all-zero copy is separated from **all** other individual tests in each of \(t\) and \(x_1+t\). Indeed, another test with no spatial bits has a different time. For the remaining tests the increments in these two projections are respectively \(\sum_i b_i u_i\) and \(2 b_1u_1+b_2u_2+b_3u_3\), with nonzero bit vector \(b\). Choose a small positive point avoiding the finitely many equalities and then intervals about it. All requirements are open with fixed margins. They hold for \(T\ge C_0R\), sufficiently small \(a_2\), and large \(d\), including the reads after all small translations in the difference calculation. In implementing the coherent moves one uses first the larger original projection margins for the blocks, and only at the separated placements needs the finer strip divisors for the singled-out motion.

Use \(x=x_1\). In the singled-out test write \(U_{h e_x}=U_{h(e_x+e_t)}U_{-h e_t}\). The binomial difference identity of §27.1 leaves at least \(k/2\) differences in one of these directions. Both displacements are on the grid, even for \(dh\) odd. By Cauchy's estimate on fixed disks for these motions and the iterated derivative integral, the bound at grid points of the product of intervals is
\[
                          e^{CT^3} C^k(Ck |h|/T)^{k/2}.
\]
Here we expanded all differences on the other fifteen copies in absolute value. On each original coherent disk the full signed expression is bounded by \(2^{16k} e^{CT^3}\), by expanding all differences. Apply the grid interpolation argument of §27.1 in the three variables successively to go to zero. Explicitly, relative to the disk bound, each step takes a bound \(b'\) on its real grid interval to \(C_i^{p_i}b'+3^{-p_i}\) at zero. Choose \(p_3,p_2,p_1\) in that order to be large integer multiples of \(k\), so each remainder including the subsequent multipliers is at most \(e^{-B_2 k}/4\), for a prescribed \(B_2\). The grid provides the nodes by taking \(a_1\) sufficiently small. Next make \(a_2\) sufficiently small to pay for all three multipliers in the first term. Taking \(B_2>16(B_1+\log 2)\) proves (235) after the sixteenth root.


For \(0<q\le\pi d\) with \(Tq\) large, set \(k=\lfloor c_1 Tq\rfloor\), with \(c_1\) small, and let \(h=j/d\), \(1\le j\le H_1=\lfloor a_2 Td/(4k)\rfloor\). By (233) and (235),
\[
             \int |1-e^{i p_x h}|^{2k}\,d\mu_T
                    \le e^{CT^3-2B_1 k}
\]
since the integrand is \((-1)^k e^{-ikp_x h}(1-e^{ip_x h})^{2k}\). Choose \(c_1\) small enough that \(2k\le a_1 Td\) and \(H_1\ge 2\pi d/q\), using \(q\le\pi d\). For \(|p_x|\ge q\), the average of \(e^{i p_x j/d}\) has magnitude at most \(1/(H_1|\sin(p_x/(2d))|)\le1/2\) by the geometric sum. The average of \(|1-e^{i p_x j/d}|^2\) is thus at least one, and so is the average of its \(k\)-th power by convexity. This gives
\(\mu_T\{|p_x|\ge q\}\le \exp(CT^3-c_2 Tq)\), also for bounded \(Tq\) after enlarging the constant. Integrating the tail with \(a<c_2\) gives (234).


### 35.2. Removing the exponential cost

**PROVED.** For any fixed \(R,T\) as above, in the limsup as \(N\to\infty\), with \(P\) fixed or growing and \(T\) rounded on the grids, we have
\[
        \limsup_N \int e^{\pm a' T p_x}\,d\mu_T
                        \ \le\ \exp(C T^3 e^{-c' T/R})             \tag{236}
\]
for fixed \(a',c'>0\), uniformly in the tests. In such expressions we use the rounded \(T\) on the left, with \(T\le P/16\), and the limiting length on the right.

Indeed (234) gives a holomorphic interpolation of \(C(T,z e_x)\) on \(|\operatorname{Im}z|<aT\), bounded by \(e^{CT^3}\), by the Fourier integral. On each of \(3R<\pm\operatorname{Re}z<5R\) a **different** interpolation bounded by one comes from transfer along \(x\), with no restriction on \(\operatorname{Im}z\). For this take the two equal-width enclosing intervals in \(x\), of width \(2\lceil Rd\rceil/d\), as for (27). The absolute series bound at a real grid value is one by Cauchy–Schwarz on the matrix entries with the two gap powers. The squared sums are reflected trace integrals with tests bounded by one. The same bound between grid values follows by Hölder on the nonnegative terms, with both gaps positive also on the neighboring grid points for large \(d\). At complex values the absolute terms depend only on the real part. These estimates give holomorphy by using neighboring real values as majorants on compact substrips. The argument for negative positions uses the reversed spatial direction.

Take subsequences converging uniformly on compact subsets of the three open strips, by Cauchy estimates and diagonal extraction. The limits coincide on the real overlaps since the grids become dense and there is local uniform convergence. By the identity theorem they coincide on the whole overlaps. Thus for the limit \(f\) of the Fourier interpolation, on the rectangle
\[
                |\operatorname{Re}z|\le4R,\qquad
                |\operatorname{Im}z|\le a T/2
\]
the vertical sides have bound one. The horizontal sides have log bound \(C T^3\). Multiply \(f\) by
\[
       \exp\!\left(-\frac{2C T^3\cos(\pi z/(16R))}
                              {\cosh(\pi a T/(32R))}\right).
\]
This product has bound one on all four sides and thus in the interior. At \(z=\pm i aT/4\) this proves (236), with \(a'=a/4\), since these evaluations are positive integrals. Any subsequence can be treated this way. In particular this argument does not assume equality of interpolations away from the grid at finite cutoff.

**PROVED (a cube estimate).** Take \(T=P/16\) and any \(R\le c_3 P/\log P\) for a sufficiently small constant \(c_3\). At each large \(P\), in the limsup over cutoffs, the integral in (236) is bounded by two for either sign. The same bound holds with \(\mu_T\) reweighted to any time
\[
                        P/16\le s\le 15P/16 .
\]
Indeed at \(P-T\) reflect time, using \(\theta F\) as the original test, and then apply Hölder between the two times. For the endpoint reflection the spatial masses at the two times are identified by (233) and the real grid values, which determine the Fourier weights on the finite group. Hence for any \(q>0\) the mass at \(\|\mathbf p\|_\infty\ge q\) at those times has limsup at most
\[
                               12 e^{-a' P q/16}.                 \tag{237}
\]
In particular this holds for a test on a fixed output grid, with its bare buffer included, by using its conditional expectation on the bare links in (233). For disjoint cones the reflected products on the output grid are precisely the bare products by §1. Frequencies on that grid are obtained by reducing the bare frequencies, which can only decrease the maximum of their nearest absolute representatives. The same argument bounds the variation of the **cross** Fourier coefficients restricted to these momenta for any two such tests by Cauchy–Schwarz on the two matrix entries with the common weights. The spatial localization assumption in this estimate matters. Also, (237) allows order-one mass at the lowest nonzero momentum.


### 35.3. Infinite-volume consequences

**PROVED.** Along any sequence \(N,P\to\infty\) and any such tests of uniformly bounded radius, fix a reference \(T_0>C_0R+2\), rounded to the grid. The measures \(\mu_{T_0}\) are tight. For momentum use (234), and for energy use (233) at times \(T_0\pm1\). Pass to a subsequential limit \(\mu\). For every fixed \(s\ge T_0\), at grid times converging to \(s\) the reweighted measures converge weakly to \(e^{-(s-T_0)E}d\mu\). This follows by truncation using (233) also a unit earlier and later for the energy tails, and (234) for momentum at the fixed reference time. In particular (233) holds in the limit at all such times and all fixed real spatial displacements by approximation on the grids. By (236) and truncation,
\[
                  \int e^{-(s-T_0)E\pm a'sp_x}\,d\mu
                                         \le 2
\]
for all sufficiently large \(s\), since \(R\) is fixed. A set of positive mass with \(-E\pm a'p_x>0\) would contradict this by Fatou as \(s\to\infty\). Use both signs and the other axes. This proves (232). Iterated local limits are included by diagonal selection on the countable observed grids. The constant is independent of the test. There is no assertion about the full set of bare eigenvectors without observation weights.

**PROVED.** For a local limit on any fixed level the coordinate-invariant fields coincide and the axis reflections are trivial on the common invariant field. To prove this, use (233) for a continuous local observable \(D\) via its conditional bare test, normalizing by its bound. Along the extraction the reflected correlation for \(H=D-\tau_{e_k}D\) at zero spatial offset has the extra multiplier \(|1-e^{i p_k/d_m}|^2\) in the limiting integral, where \(\tau_{e_k}\) is one step on the level-\(m\) grid. The multiplier vanishes on \(E=0\) by (232). Dominated convergence gives decay to zero at large times. Apply the same argument to \(\theta H\). Cauchy–Schwarz in the reflected form now gives \(\mathbb E[H\,\tau_{je_t}H]\to0\). The first two projection arguments of §5.1 apply in every coordinate, giving both assertions without any assumption of exponential decay. The proof works for bounded continuous cylinders of several levels with a common translation step. It gives no lower bound on \(E\) at arbitrarily small nonzero momentum.



## 36. A sharp obstruction to a transfer-only shortcut

**PROVED (auxiliary counterexample, outside the gauge hypotheses).** The spatial half-shift product tests alone in (218) cannot in general be converted to TV using just positive time transfer, good trace bounds of surface order, an energy–momentum cone and even an energy gap. In fact one can have all the following on an unbounded sequence of periods.

* The time law has a strictly positive continuous kernel, with positive semidefinite transfer on a compact state space and with a unique leading eigenvector. All **nonconstant** states have physical energy at least a fixed positive constant. A commuting continuous action of spatial translations of period \(P\) has \(E\ge c|p|\) on this spectrum.
* At every fixed fraction of \(P\), the log of the ground-state-normalized trace is \(O(P)\).
* For the two full time intervals in the question, \(\alpha_S\le C e^{-cP}\) for **every** spatial translation \(S\), with all states in the intervals observable. This also holds on any finer time grid.
* For the half shift the full TV distance is at least \(1-C e^{-cP}\), even if one observes just the two center states.

The mechanism is the separation between smoothing against **each Fourier mode** and smoothing in total variation on a torus of growing dimension. This example also shows why the \(o(P)\) rather than merely \(O(P)\) logarithmic qualification in the sufficient condition following (2) can be important for a proof using time transfer. It lacks the local Wilson realization and spatial reflection hypotheses. It is no counterexample to the requested cube estimate.

### 36.1. The required tori

**PROVED.** Use unbounded primes \(q\) and \(P=4\lfloor q/4\rfloor\), \(r=P\). There are lattices \(\Lambda\subset\mathbb R^r\) of covolume one on which the shortest nonzero vectors of \(\Lambda\) and its dual \(\Lambda^*\) both have length at least \(a\sqrt r\) for some numerical \(a>0\). Moreover \(w=\sqrt q\,e_1\) belongs to \(\Lambda\) and is primitive. For a proof take a uniform random subspace \(C\) of dimension \(r/2\) of \(\mathbb F_q^r\), and set
\[
                  \Lambda=q^{-1/2}\{x\in\mathbb Z^r:x\bmod q\in C\}.
\]
The index in \(q^{-1/2}\mathbb Z^r\) is \(q^{r/2}\), giving the covolume. The dual is the same construction with \(C^\perp\), by testing the coordinate multiples of \(\sqrt q\) and then the lifts of the codewords. Both codes are uniform. A fixed nonzero residue belongs to either specified random code with probability \((q^{r/2}-1)/(q^r-1)\le q^{-r/2}\), by invertible linear symmetry and counting the nonzero vectors. No nonzero multiple of \(q\) in \(\mathbb Z^r\) has norm \(<a\sqrt{qr}\) for \(a<1\). The number of integer points in that ball is bounded by the volume with radius enlarged by \(\sqrt r/2\), using the unit cubes. The ball of radius \(b\sqrt r\) has volume at most \((\sqrt{2\pi e}\,b)^r\), by integrating \(e^{-\|x\|^2/(2b^2)}\). Thus the expected number of offending vectors for the two lattices is at most
\[
                        2[\sqrt{2\pi e}(a+1/(2\sqrt q))]^r ,
\]
less than one for sufficiently small fixed \(a\) and large \(q\). Choose a successful code. Since \(e_1\bmod q\notin C\) by the minimum length, the only multiples of \(e_1\) in \(\Lambda\) are the integral multiples of \(w\). In particular \(w/2\) has distance at least \(a\sqrt r/2\) from \(\Lambda\), by doubling the difference.

On \(X=\mathbb R^r/\Lambda\), translate by \(y w/P\) for a spatial displacement \(y\). Give the time transition over duration \(t\) the law of translation by a centered Gaussian of covariance \(\sigma^2(t/P) I_r\) reduced modulo \(\Lambda\), for sufficiently small fixed \(\sigma>0\). This gives a strictly positive continuous symmetric convolution semigroup, by summing the Gaussian density and adding independent increments. Haar is Lebesgue on a fundamental domain of volume one. The Fourier characters indexed by \(\xi\in\Lambda^*\) give the orthonormal eigenbasis, by a linear change of coordinates from the standard torus. Physical energies and spatial momenta are
\[
             E_\xi=2\pi^2\sigma^2\|\xi\|^2/P,\qquad
                         p_\xi=2\pi\langle \xi,w\rangle/P .
\]
The two spectral bounds follow immediately from \(\|\xi\|\ge a\sqrt r\) at \(\xi\ne0\) and \(\|w\|=\sqrt q\). The semigroup also has the time reflection positivity used in §2. For either lattice the number of points of norm \(<(j+1)a\sqrt r\) is at most \((2j+3)^r\), by packing disjoint balls of radius \(a\sqrt r/2\). Thus at a fixed fraction \(b>0\) of \(P\) the trace is bounded by
\[
                    1+\sum_{j\ge1}(2j+3)^r e^{-2\pi^2\sigma^2 b a^2 rj^2}
                         \ \le\ e^{C_b r}.
\]
For the last inequality bound the logarithm of the power base minus half the quadratic by its finite supremum and sum the remaining Gaussian tail.

### 36.2. The two intervals

**PROVED.** Use the cyclic time law of the semigroup, with the product of transition densities around the ring divided by its trace at \(P\). It is enough to work on arbitrary finite grids including the interval boundaries and centers, since other grids can be enlarged and then projected. An exact sampling rule is the following. Choose a uniform base point at the beginning of the first interval. Independently choose \(v\in\Lambda\) with weights proportional to \(\exp(-\|v\|^2/(2\sigma^2))\). Take independent Euclidean Gaussian increments of the indicated covariances conditioned on their sum being \(v\), and reduce the resulting path modulo \(\Lambda\). Indeed expansion of each periodized transition and integration over the intermediate fundamental domains gives the joint Euclidean increment densities with the last increment determined by the lattice sum. Integration for a fixed sum gives the Gaussian density at \(v\), proving the rule. The packing estimate above, now with exponent \(a^2/(2\sigma^2)\), gives \(\Pr(v\ne0)\le C e^{-cr}\) for small \(\sigma\).

Condition on \(v\) and all Euclidean increments **within** the two observed intervals. The two gaps have length \(3P/8\) each and now have fixed total displacement. The displacement in the first gap is a fixed vector plus a centered Gaussian of covariance \(3\sigma^2 I_r/16\), by completing the square for these two increments. The starting point of the first interval is still independent uniform. The two bounded tests of the intervals become functions of their respective starting points with the same bounds. Averaging the second function over the remaining displacement therefore uses a convolution on \(X\), followed by a fixed translation. Its \(L^2\) operator norm on the orthogonal complement of constants is at most \(\exp(-2\pi^2(3\sigma^2/16)a^2r)\) by the dual minimum. Taking the difference under any spatial translation kills the constant and costs at most a factor two. Cauchy–Schwarz and removal of the conditioning prove the stated product-test estimate.

In contrast, on \(v=0\) the center-to-center displacement is the reduction of a centered Gaussian \(G\) of covariance \(\sigma^2 I_r/4\). With probability at least \(1-C e^{-cr}\) it lies within \(a\sqrt r/8\) of zero. For instance apply Markov's inequality to \(e^{\|G\|^2/\sigma^2}\) whose expectation is \(2^{r/2}\), and take \(\sigma\) small enough. The corresponding ball and its translate by \(w/2\) are disjoint on \(X\). The event defined by this ball gives the claimed TV bound, including the exceptional windings. This proves all four assertions. No finite lattice search is needed.



## 37. Using only the spatial shift, at a cost in the change of the trace

**PROVED (positive transfer).** There is a way to combine the original scalar product tests with a weaker trace input than an absolute bound on the excited trace. Normalize by \(\lambda_0\) throughout, using \(K_j=(T/\lambda_0)^j\) as in §33.1, and write \(C_j,D_j\) for the even and odd parts **in this normalization**, \(W_j=\operatorname{Tr}K_j,\ W_j^-=\operatorname{Tr}D_j\). This does not change \(A_g\). For an even grid length \(2\le g\le n/2\) denote by \(\alpha(g)\) the supremum of the absolute expectation of
\((f(X_0)-f(SX_0))h(X_g)\)
over real tests bounded by one on the two single bare slices. Put \(d(x)=D_g(x,x)\). We have
\[
 \boxed{\qquad A_g^2\le C\,\alpha(g)\,
       \frac{\langle\sqrt d,K_{n-g}\sqrt d\rangle}{W_n}
          \le C\,\alpha(g)\,\frac{W_g^-}{W_n} .\qquad}             \tag{238}
\]
In particular, the trace **ratio** on the right need not be small. Also the first version weights the odd diagonal by a long positive power.

To prove this, the signed two-slice density against Haar product is
\[
           \frac{2}{W_n}(D_g C_{n-g}+ C_g D_{n-g})
\]
with entrywise products. Test against the inner products of the real Hilbert vectors \(D_{g/2}(x,\cdot)/\sqrt{d(x)}\), taken zero when the denominator vanishes. Their norms are at most one and their inner product is \(D_g(x,y)/\sqrt{d(x)d(y)}\) where defined. The sign construction in (129) bounds this test by \(C\alpha(g)\). Both integrated terms have nonnegative sign. For the second term, \(C_g D_{n-g}\) is the entrywise product of two positive semidefinite kernels and remains so after another entrywise product with the inner products just used. Indeed one can tensor their Gram vectors and integrate the squared norm of the mean vector. The even and odd powers admit these Gram vectors by halving the powers; all fixed-torus kernels are bounded. Consequently
\[
            \frac1{W_n}\int
            \frac{D_g(x,y)^2 C_{n-g}(x,y)}{\sqrt{d(x)d(y)}}\,dxdy
                       \le C\alpha(g).
\]
Here \(D_g(x,y)=0\) on the zero-denominator set by the same Gram formula. Cauchy–Schwarz gives the first inequality of (238) since \(\sqrt d\) is shift invariant. The second follows by operator contraction and \(\int d=W_g^-\).

**PROVED (SU(2), S).** Let \(m\) be a sufficiently late fixed test level as in (75), and use \(\alpha_S\) of §33.4. With \(g\) the gap for the **output** in §1, for any fixed \(0<\epsilon<1/8\) and all sufficiently large \(P\) one has
\[
   d_{\rm TV}(q,S_2q)
         \le C_m\big(\alpha_S+C_m e^{-c_m P}\big)^{\,g/(2s)}
                                  \sqrt{W_g^-/W_n},
              \qquad s=n/2-2\lfloor(1/16-\epsilon)n\rfloor .       \tag{239}
\]
Constants can depend on the width margin and the output level. Indeed \(g\) is even. Apply the separate reconstruction in (75) to the two facing bare slices at distance \(s\) in the narrower intervals. It gives \(\alpha(s)\le\alpha_S+C_m e^{-c_mP}\), since the two conditional means are separate bounded tests commuting with the shift. For any test \(f\), the reflected quadratic form at separation \(j\) on \(f-f\circ S\) is bounded by four at zero, and by \(2\alpha(s)\) at \(s\) by symmetry. Log-convexity and Cauchy–Schwarz give \(\alpha(g)\le C\alpha(s)^{g/s}\). At zero this interpolation can use just the positive-eigenvalue terms of the trace expansion, bounded by the full coincident expectation by Parseval. Now apply (1) and (238).

In particular, exponential smallness of \(\limsup_N\alpha_S\) suffices on any unbounded list on which
\[
                 \limsup_N\log(W_g/W_n)=o(P) .                     \tag{240}
\]
One can use \(W_g^-\) instead of \(W_g\) with a positive-part logarithm, or the numerator from the first version of (238). A useful sufficient hypothesis for (240) is that the mean physical excitation energy at some fixed fraction \(bP,\ 0<b<3/8\), tends to zero in the same order of limits. Indeed \(W_j\) is the sum of \(e^{-j E_i/d_N}\) with \(E_i=d_N\log(\lambda_0/\lambda_i)\), and the negative log derivative in physical time is the mean excitation energy, nonincreasing since its derivative is minus the variance. Integrate from \(g/d_N\) to \(P\). Such a mean bound charges no entropy of exactly degenerate ground states in a limit. Neither it nor (240) is proved here for Yang–Mills.



## 38. A stronger obstruction even with an exponentially pure full-period trace

**PROVED (auxiliary example only).** The previous obstruction can persist when \(W_n-1\) itself is exponentially small. This is about a single-period transfer argument. It does not have the Wilson pressure comparisons in different directions and volumes. In particular it is consistent with the bootstrap in §18 under a common coupling. The mechanism here is projection of many nearly uniform circle increments by a linear code. The two gaps of the observed slabs are **shorter** than the half period. A test of the displacement across one gap can distinguish shifts even when its every individual nonconstant Fourier coefficient is exponentially small and the antipodal states are exponentially close to independent.

Fix **any** \(0<\gamma<1/2\), in particular \(\gamma=3/8\). Use opposite intervals of equal length \((1/2-\gamma)P\). We construct continuous positive symmetric convolution transfer semigroups with the following properties as \(P\) grows along an unbounded sequence.
\[
 \begin{gathered}
        W(P)-1\le C e^{-cP},\qquad \log W(bP)\le C_b P
                                     \quad (b>0),\\
        \sup_{y}\alpha_{S_y}\le C e^{-cP},\qquad
        d_{\rm TV}(q_{\rm int},(S_{P/2})_2q_{\rm int})
                                          \ge 1-C e^{-cP}.        \tag{241}
 \end{gathered}
\]
Here \(W(t)\) is the trace normalized at the top eigenvalue, \(S_y\) is a continuous spatial circle action with \(S_P=1\), and \(q_{\rm int}\) is the joint observation of the two intervals. All finite time grids are allowed, including the two facing endpoints for the lower bound. Both the uniform positive energy gap and \(E\ge c|p|\) hold. In fact the **ordinary** bounded product covariance of the two intervals is exponentially small as well. In contrast, the TV from the product for just two center states tends to zero exponentially.


### 38.1. Random subgroups and estimates

**PROVED.** Use \(q,P,r\) as in §36.1, with \(q\) a large odd prime. On the circle of length \(2\pi\) let \(p_s\) denote the density relative to uniform probability of a normal of variance \(2\lambda s\) reduced to the circle. Thus
\[
              p_s(x)=\sum_{j\in\mathbb Z} e^{-\lambda s j^2}e^{ijx},
                      \qquad \vartheta(s)=p_s(0).
\]
Here \(s\) is a fraction of \(P\), and \(\lambda\) is a fixed large constant. The equality follows by Gaussian integration of each coefficient and absolute convergence. Put \(\rho=e^{-\lambda\gamma}\). Choose positive \(\eta\) and \(\lambda\) with
\[
        \max(\log\vartheta(1),\log\vartheta(4\gamma))<\eta<\rho^2/64 .
\]
Such a choice is possible since \(\log\vartheta(b)=O(e^{-\lambda b})\) for fixed \(b>0\) and \(\min(1,4\gamma)>2\gamma\). Put \(k=\lceil\eta r/\log q\rceil\), \(M=q^k\), and choose a uniform linear map \(L:\mathbb F_q^k\to\mathbb F_q^r\) (independent uniform entries). Form the compact torus \(X\) obtained by dividing the \(r\)-fold circle by the subgroup \(2\pi\operatorname{im}L/q\). Each quotient value is always understood modulo integer turns as well. Injectivity of \(L\) is unnecessary. Write \(V_u=2\pi Lu/q\). For each \(u\ne0\) this is uniform on the product of \(q\)-point grids, and for linearly independent \(u,v\) these grid vectors are independent by surjectivity of the two linear readings per row.

Use physical time transition \(sP\) given by convolution with the projection of the independent circle increments of density \(\prod_i p_s(y_i)\). Its density relative to Haar at a displacement represented by \(y\) is
\[
                 L_s(y)=M^{-1}\sum_{u\in\mathbb F_q^k}
                                       \prod_i p_s(y_i+V_{u,i}).
\]
All kernels are continuous strictly positive. The characters are indexed by \(j\in\mathbb Z^r\) with \(L^{\mathsf T}j=0\bmod q\). Indeed averaging on the subgroup is the orthogonal projection onto these characters. Eigenvalues are \(e^{-\lambda s\|j\|^2}\) and \(W(sP)=L_s(0)\). Each \(j\not\equiv0\bmod q\) survives with probability \(M^{-1}\). Thus
\[
   \mathbb E_L[W(P)-1]\le \vartheta(q^2)^r-1+
                                      M^{-1}\vartheta(1)^r\le C e^{-cr}. \tag{242}
\]
Always \(W(bP)\le\vartheta(b)^r\).

We record a lower estimate on \(L_s\) at displacements independent of the random map. For fixed \(s>1/2\), **uniformly in deterministic** \(y\),
\[
                          \mathbb E_L(1-L_s(y))_+\le C_s e^{-c_s r}.
                                                                    \tag{243}
\]
To see this retain just \(u\ne0\) in the defining average. A grid average of \(p_s\) at any offset differs from one by \(O_s(e^{-c_s' q^2})\), by keeping frequencies divisible by \(q\). The analogous average of \(p_s^2\) differs from \(\vartheta(2s)\) by \(O_s(e^{-c_s' q^2})\). Indeed the coefficient at \(m\) is a sum of terms \(e^{-\lambda s(j^2+(m-j)^2)}\), bounded by \(C_s e^{-\lambda s m^2/2}\) by completing the square. Thus the retained average has mean \(1-O(M^{-1})+O_s(r e^{-c_s' q^2})\), and its variance is bounded by
\[
          (q/M)\big(\vartheta(2s)+C_s e^{-c_s' q^2}\big)^r .
\]
Only pairs of dependent nonzero input vectors contribute, at most \(q M\) ordered pairs, and one may bound their covariance above by Cauchy–Schwarz on the products. Since \(\log\vartheta(2s)<\eta\), this proves (243).

If \(Y\) has independent circle increments for time fraction \(1-s\), independent of the map, then for each fixed map \(\mathbb E_Y L_s(Y)=W(P)\) by convolution. Hence (242)–(243) give
\[
               \mathbb E_{L,Y}|L_s(Y)-1|\le C_s e^{-c_s r},
                                  \qquad 1/2<s<1.                 \tag{244}
\]
This is the needed correction for conditioning on the cycle. Mere pointwise smallness of individual Fourier coefficients would not justify it.


### 38.2. A test at the facing endpoints

**PROVED.** Translate by \(S_y\) adding \(2\pi(y/P){\bf1}\), where \({\bf1}\) has all entries one. The following event of the displacement is well-defined on the quotient:
\[
                  B=\left\{x:\max_u r^{-1}\sum_i
                               \cos(x_i+V_{u,i})>\rho/2\right\}.
\]
First use the unconditioned displacement \(Y\) of fraction \(\gamma\). Its probability of \(B^c\) is exponentially small, since the \(u=0\) average has expectation \(\rho\). On translating by \(\pi{\bf1}\) that average has expectation \(-\rho\). For each \(u\ne0\), averaging also over \(L\), the translated summands are independent with mean zero by the uniform grid. For independent variables in \([-1,1]\) the probability that their average exceeds its mean by \(b>0\) is at most \(e^{-r b^2/2}\), likewise for the lower tail. Indeed the log moment generating function of each centered variable has second derivative equal to its tilted variance, bounded by one. Integrate twice and apply the exponential Markov bound. A union bound therefore gives
\[
     \mathbb E_L\Pr_Y\{Y+\pi{\bf1}\in B\}
                 \le (1+M)e^{-r\rho^2/8}\le C e^{-cr}.
\]
The actual displacement across the gap in the cyclic law is the projected \(Y\) with weight \(L_{1-\gamma}(Y)/W(P)\), by gluing the remaining interval. Equation (244) with \(s=1-\gamma\) bounds the expected TV cost of this change by \(Ce^{-cr}\).

More generally the collection of increments **inside both observed intervals** has its unconditioned product law reweighted by \(L_{2\gamma}\) of its sum divided by \(W(P)\). Even when \(2\gamma\le1/2\), the proof of (243)–(244) applies at \(s=2\gamma\) by the choice \(\log\vartheta(4\gamma)<\eta\). The variance calculation only needs \(s>0\) and \(\log\vartheta(2s)<\eta\). Thus in all cases the expected TV cost for these increments is exponentially small. In this application the unconditioned sum is the projection of independent circle increments for fraction \(1-2\gamma\); the argument also applies directly with any fixed finite subdivision inside the intervals. Only the sum enters the density, so the same numerical bound works for all subdivisions.

Choose a deterministic map at each period such that the sum of the nonnegative errors in (242), the shifted-event probability, and the two integrated errors in (244) just used is at most \(C e^{-cr}\). This follows from their expectation bound. We may include the indicator of \({\bf1}\in\operatorname{im}L\) among these errors since its expectation is at most \(M q^{-r}\). Thus \(P\) can be the least positive spatial period. The event \(B\) now proves the TV lower bound in (241). At the midpoint separation \(P/2\), by contrast, the density relative to the product of Haar is \(L_{1/2}^2/W(P)\) on displacements. Since \(\int(L_{1/2}-1)^2=W(P)-1\), the stated TV convergence there follows by Cauchy–Schwarz.


### 38.3. Why scalar tests do not see this effect

**PROVED.** Each surviving \(j\ne0\) has \(\lambda\|j\|^2\ge c r\) for large \(r\) by the deterministic bound from (242). Since \(E_j=\lambda\|j\|^2/P\) and \(p_j=2\pi\langle j,{\bf1}\rangle/P\), this gives both spectral bounds. Use the sampling rule of §36.2 on the covering Euclidean space, whose period lattice is now the full inverse image of the subgroup under reduction modulo \(2\pi\) in every coordinate. Its Gaussian increments have variance \(2\lambda\) per unit fractional time. For **every** total winding and conditional on the internal Euclidean increments of the intervals, the remaining uncertainty in the relative starting points is a translate of a Gaussian of covariance \(\lambda\gamma I_r\), reduced to \(X\). Its operator norm on nonconstants is at most \(e^{-cr}\) by the character bound. The product estimate for every translation follows as in §36.2, without requiring a rare-winding estimate in this construction.

For the ordinary product covariance, the same calculation replaces the conditional product expectation, to error \(Ce^{-cr}\), by the product of the two expectations with independent uniform starting points. Each of these is now a bounded function of its own internal **projected** increments. The ordinary covariance of these two functions is exponentially small by the joint increment comparison of §38.2, since before weighting the two sets are independent, and each true starting point is uniform even conditionally on the increments. This proves all claims in (241).

This also identifies a barrier to using (76) alone. On these examples the odd trace fraction at the original time is exponentially small. The one-gap quantity \(A_g\) for a gap of fraction \(\gamma\) is bounded below by a positive constant by the middle inequalities in (1), or just by the facing endpoint test and the upper bound \(2 A_g\). The proof of (1) uses only semigroup composition at the indicated times. Spatial translations here are internal translations of the compact state, with no construction of spatially local gauge fields.



## 39. Exponential spatial length suffices for the fixed shift

**PROVED (SU(2), S).** The volume needed in (177) can be reduced. Fix any sufficiently late mesh \(m\). Use the rectangle convention in §4, shift by one physical unit in \(x\), and take \(L_y,L_z\ge P,\ L_x\ge 8P\), \(M_0=\lfloor L_x/(8P)\rfloor\). There exist constants \(C,c>0\) depending on the fixed data and \(m\) with
\[
 \boxed{\quad
 d_{\rm TV}(q_{(L_x,L_y,L_z);P,N}, S_2 q_{(L_x,L_y,L_z);P,N})
       \ \ge\ 1-e^{C P}\big(M_0^{-c}+e^{-c\min(d_N^{3/2},P d_N)}\big)
       \quad}                                                      \tag{245}
\]
for all sufficiently large \(P,N\). In particular one may take \(L_x\ge e^{K P}\) for a sufficiently large constant \(K\), with the other spatial sides equal to \(P\), and remove the cutoff first. One can also take a joint limit with \(d_N\ge K P^{2/3}\). The error then goes to zero exponentially in \(P\).

There are two changes. Use observations at exactly opposite times and **move their two time arguments separately**. To make their spatial average approximately invariant under time translation it suffices to prove approximate measurability from the two sides of reflection planes **near the observations**. Hence the needed analytic motion can be on a much smaller physical scale. Finally only the **weight** in (181) needs time invariance throughout the propagation. The estimates on \(W_h\) separately at every intermediate \(h\) can be bypassed.

### 39.1. A bound for moving one argument on a small scale

**PROVED.** In this section put \(d=d_N\), write time displacements in physical units unless indicated, and use the averaging sites of §27.3, with the \(x\) direction chosen as coordinate 3 for §3's test. The observations \(F(t,w)\) denote the same bounded **bare** conditional means from §16.1 but translated on the bare time grid by physical length \(t\). Put \(s_0=8r\) as before in **level-\(m\) steps**, and set
\[
 \begin{split}
 V(u)&=\operatorname{av}_w F(u,w) F(u+s_0/d_m,w),\\
 W(u,v)&=\operatorname{av}_w F(u,w)F(P/2+v,w).
 \end{split}
\]
All individual tests, including the pair forming a summand of \(V\), have fixed physical support radius at most \(R_0\) about the indicated origin for a sufficiently large \(R_0\ge1\), independent of \(P,N\). The radius here includes the fixed offset of two physical units in \(F\).

Use an auxiliary physical side \(L\) with \(C_0 R_0\le L\le P/32\), a multiple of a fixed large integer to be specified by the finite list of projection requirements, including divisibility by eight. For either variable of \(W\), with the other held fixed, and for the one variable of \(V\), we have the following bound for any prescribed \(B>0\):
\[
 \big\|\Delta_h^k V(u)\big\|_2,\quad
 \big\|\Delta_{h,u}^k W(u,v)\big\|_2,\quad
 \big\|\Delta_{h,v}^k W(u,v)\big\|_2
         \ \le\ e^{C L^3-Bk}+2^k M_0^{-1/2},                     \tag{246}
\]
for \(1\le k\le a_1 Ld,\ k|h|\le a_2 L,\ |u|,|v|\le L\), with sufficiently small \(a_1,a_2>0\). Differences use the identity minus translation on the indicated argument. All placements and steps here are on the bare grid.

It suffices first to take an average over \(M_0\) positions along \(x\) spaced by \(P\); the full average is a convex combination of these. The diagonal terms in its squared norm cost at most \(2^{2k}/M_0\). For any two different positions, write the integrand of the cross term as \(H G\) with \(H\) the product of the two high differences at those positions and \(G\) the remaining two bounded factors, or \(G=1\) for \(V\). Reflect in time at the plane **\(L/16\) later than the initial center of the moving tests**, using \(\Theta\) for this reflection. Each \(H\) lies in the preceding half and the opposite factors are strictly in the following half. This holds for all the indicated arguments by \(L\le P/32\), the support bounds and small \(a_2\). Thus
\[
           |\mathbb E H G|^2
                      \le (\mathbb E H\,\Theta H)(\mathbb E G\,\Theta G)
                      \le \mathbb E H\,\Theta H .
\]
This is the step allowing a **small** comparison cube even though the original observations are half a period apart.

There are now two identical signed tile insertions, each a high difference and its mirror at center separation \(L/8\). All reads of each fit in one tile of side \(L/2\). Use (156) and then (155) along all four axes as in §25.5 with \(n'=Ld\) in place of \(n\). The two tiles have the same transverse and temporal placement. Their entire pattern fits in an \(x\) interval of length at most \(L_x/2\), since their centers differ by at most \(M_0P\). Consequently
\[
                  |\mathbb E H\,\Theta H|\le e^{C L^3}|J|^{1/8},
\]
where \(J\) is the signed expectation of the sixteen mirrored copies of a **single** tile on the \(L\)-cube. More explicitly use (156) first in \(x\) with the encompassing interval, and in the other three axes with tile width \(n'/2\). If the repetition counts are \(M_i\), the outer exponent after this is \(1/(16\prod M_i)\). The successive reductions (155) have \(4M_x,2M_y,2M_z,2M_t\) strips, giving exponent \(2/16\). As for (157), the coefficients of the four successive pressure differences after including all powers are at most \(2\cdot 2^3(n')^4/16\), using \(L_i/(M_i L)\le2\) for each remaining transverse period, with \(P\) as the time period. Apply (193) at \(L\) to the two end pressures to get the indicated cost.

For \(J\) use exactly the projection construction of (235). The role of the two initial centers there is now played by the initial moving test and its mirror, **both** carrying differences. The spatial-bit groups move along the same three positive diagonals. At the separated placements on the three intervals the initial moving test of the all-zero copy is isolated in **ordinary time** from every other test. We only need ordinary time transfer there. Expand all differences on the other thirty-one factors. The derivative integral in the time variable of the single remaining order-\(k\) difference gives the bound
\[
                         e^{C L^3} C^k(C k |h|/L)^k
\]
for the signed product on the grid intervals. This works for \(V\) as well, since the whole short pair is one bounded test translated together. The displacement on each of the three coherent disks has bound \(2^{32k} e^{C L^3}\) by expansion and (193) at \(L/2\) for (149). The fixed even divisors for these analytic estimates are available by the choice of the multiple for \(L\). The placement and projection margins are fixed after normalizing by \(L\), so \(C_0\) can be fixed large enough before choosing \(L\). Use the three grid interpolations of (235), choosing the orders and \(a_1,a_2\) for arbitrarily large final exponential smallness in \(k\), including the losses from the fixed roots above and in taking the norm. This proves (246). This argument uses no analytic extension of the conditional law of a distant layer given the other layer.

### 39.2. Near the two reflection planes

**PROVED.** Write \(V=V(0)\), \(W=W(0,0)\). For either of them, denoted by \(J_0\) here, one has
\[
 \begin{split}
 &\sup_{\Theta,\mathcal H}\operatorname{dist}(J_0,L^2(\mathcal H))
   +\sup_\Theta\|J_0-\Theta J_0\|_2+
                   \sup_{sd\in\mathbb Z}\|J_0-U_s J_0\|_2\\
 &\hspace{25mm}\le C P e^{C L^3}\big(M_0^{-c}+e^{-c Ld}\big).       \tag{247}
 \end{split}
\]
Here \(\Theta\) ranges over bare time reflections, \(\mathcal H\) over their open halves, and \(U_s\) now means simultaneous time translation by **physical** \(s\).

First use just the reflections through times \(\tau\) with \(|\tau|\le1\). Take a unit vector orthogonal to the half \((\tau,\tau+P/2)\) and take its inner products with \(W(u,v)\). These are zero on the grid rectangle
\[
                      L/8\le u\le L/4,\qquad -L/4\le v\le-L/8 ,
\]
since both observations lie strictly in that half. For the other half reverse the two signs. For \(V(u)\) we need just the first interval or its negative. By (246), the scalar grid extension of §27.2 gives a bound \(C e^{C L^3}(M_0^{-c}+e^{-cLd})\) at zero. To see uniformity, divide the arguments by \(L\). Apply the consecutive short extensions there first in one variable with the other on its zero interval, then in the second variable with the first at zero. The total number of extensions is bounded by a fixed constant. Choose decreasing orders as in §27.2 over **all** of them, starting from the final order \(\lfloor c'\min(Ld,\log M_0)\rfloor\) and working backwards by doubling. The absolute Newton factor and the choice \(B>4\log(2 C_0')+4\) with \(C_0'\) that Newton factor, then sufficiently small \(c'\), give the asserted bound exactly as in (179). All points used stay in \([-L,L]\) in physical units. The result is uniform over the testing unit vectors.

This proves the first assertion without \(P\) for those nearby halves. The odd-projection argument of (179) makes \(J_0\) approximately invariant under each of the corresponding reflections. Their products include **every** grid translation by at most one physical unit, using both site and between-site planes. Compose at most \(P+1\) such translations to get the last assertion in (247), by the triangle inequality and unitarity. Translating a nearby half to any required position gives the first assertion now for every half (use the same reflection parity). The odd-projection argument again gives the remaining bound. Only translations of the two original random variables are used in this step.

Choose \(L\) a multiple as above near
\[
                        \min(P/32,\epsilon\sqrt{d})
\]
rounded down, with \(\epsilon>0\) fixed sufficiently small. For large \(P,d\) it meets the lower size requirements and \(C L^3\le c Ld/2\). The first error \(e^{C L^3}M_0^{-c}\) in (247) also needs control. Use **instead** the multiple rounded down from
\[
              \min(P/32,\epsilon\sqrt{d},
                                      \epsilon(\log M_0)^{1/3}).
\]
When \(M_0\) is larger than a fixed constant this works for large \(P,d\), and \(C L^3\le(c/2)\log M_0\). If the third length is the minimum then \(d\ge(\log M_0)^{2/3}\), so \(Ld\ge c'\log M_0\) as well. In all cases the final upper bound in (247) can therefore be taken as
\[
               \eta_0=C P\big(M_0^{-c'}+
                                e^{-c'\min(d^{3/2},Pd)}\big).       \tag{248}
\]
For bounded \(M_0\) use the trivial estimate with a larger constant.



### 39.3. Completion of (245)

**PROVED.** Use the proof of (180) with \(V\) and \(\eta_0\), since (247) gives its time invariance to this accuracy. For clarity, the spatial tiles for that short-signal argument still have side \(P/2\), and (94) absorbs the loss of size \(e^{C P^3}\) per bad tile from the pressure comparison by (193). The estimates apply to any indicated subset of tiles in the consecutive string by (157).

Now keep §27.3's notation \(W_h\) for the common spatial average of products at \(0,h/d_m\) in physical units, but put \(h_*=Pd_m/2\), so \(W_{h_*}=W\). Use the weight \(g\) from that section, a function of this \(W\). The estimates of (181)–(182) hold with \(\eta_0\) in place of \(\eta\). Indeed the only change in the argument is to transfer a common time shift of any two test factors **to the weight**. For every \(h\),
\[
       |\mathbb E[g^2 U_s W_h]-\mathbb E[g^2 W_h]|
                    \le \|U_{-s}(g^2)-g^2\|_1\le 2\eta_0/\zeta
\]
by (247). Half-measurable approximation of \(g\) and reflection invariance to the required accuracy still hold by (247). The two-by-two matrices are allowed throughout \(4r<h<h_*\): near the lower endpoint the support margin is from §3.5, and at the upper endpoint the tests lie deep in the reflection halves since the reflection for that matrix is \(t\mapsto h-1-t\) in level-\(m\) units. Using the propagation proof of (182b) gives
\[
      \Pr(W\le e^{-K_0P})\le e^{C P}(\eta_0+e^{-cM_0})^{1/2}
\]
for sufficiently large fixed \(K_0\). The separating statistic in §27.4 now uses the two center slices with their fixed windows and needs no change of time origin. Its two error probabilities, (248), and absorption of the factor \(P\) into the exponential prove (245).

This result continues to use a spatial thermodynamic limit or very long spatial side. At a fixed observed period \(P\), (19) handles the remaining bounded cutoffs. In particular the convergence to one as \(L_x,L_y,L_z\to\infty\) is uniform over **all** \(N\ge m\) at that \(P\): first make the \(d_N\) error in (245) small for all large enough \(N\), then use (19) on the finitely many smaller cutoffs.



## 40. Fixed cutoffs by local inversion in a weaker norm

**PROVED (SU(2), S).** For each fixed \(N\ge m\) with \(m\) sufficiently late, one also has, for \(P\) large and \(L_x\ge8P,\ L_y,L_z\ge P\),
\[
   d_{\rm TV}(q_{(L_x,L_y,L_z);P,N},S_2q_{(L_x,L_y,L_z);P,N})
                        \ \ge\ 1-e^{C_{m,N}P}M_0^{-c_{m,N}} .       \tag{246a}
\]
Here the constants are independent of \(P,L_i\). In fact the result holds for **all sufficiently large \(P\) depending only on \(m\)** after allowing the constants to depend on \(N\). The argument gives an alternative to the infinite-volume continuation argument of §4. It uses no extension of a correlation from a finite time grid. It also shows why estimating an arbitrary bounded, possibly discontinuous, test by inversion in uniform norm can be avoided. We give the proof, including its fixed-cutoff costs.

### 40.1. One layer

**PROVED.** Work in the arc gauge of §4.2, with \(a,b,c\) the first three slices on the specified finite edge set \(I\). Allow a second gauge-invariant factor on a separate time arc. The two arcs may be put in temporal gauge separately, with no change in the description of the local Wilson weights. For the first test \(D\), take all first-slice reads in \(I\), with \(z\) denoting the other reads apart from \(a,b\). Assume \(|D|\le1\). We will produce a replacement \(D_2\) on the shortened arc such that, in this gauge, for \(0<\epsilon<1\),
\[
 \begin{split}
     \|D_2\|_\infty &\le C_I/\epsilon^2 ,\\
   |\mathbb E[D-D_2\mid\text{all variables except }a,b]|
                         &\le C_I\epsilon^{1/8}.                  \tag{247a}
 \end{split}
\]
The constants can also depend on the group, representation and the compact positive coupling band at the fixed cutoff. Only the incident plaquettes of \(a,b\) enter the estimates, so there is no period dependence.

Use \(K\) for the product of the \(|I|\) single-edge kernels of §4.2, now also the positive integral operator on \(L^2\) of the product Haar space. For fixed \(b,z\), set
\[
         f(a)=K(a,b)D(a,b,z),\qquad g=(K+\epsilon I_{\rm op})^{-1}f,
                                 \qquad R=f-Kg .
\]
Here \(I_{\rm op}\) is the identity operator. These are measurable families by bounded linear operations on the separable \(L^2\) space, with \(\|g\|_2\le\epsilon^{-1}\). By the spectral theorem,
\[
       \|R\|_2\le1,\qquad \langle R,K R\rangle\le\epsilon ,
\]
since \(R=\epsilon (K+\epsilon I_{\rm op})^{-1} f\) and \(\|f\|_2\le1\). All bounds can be used for each \(b,z\) where the sections are defined.

Let \(W_1(a)\) be the product of the other Wilson factors involving \(a\), with the remaining variables fixed. In this gauge it does not involve \(b\). We claim
\[
                         |\langle W_1,R\rangle|
                                            \le C_I\epsilon^{1/8}. \tag{248a}
\]
Indeed concatenate the real and imaginary representation entries of \(a\) into \(A\). Then \(K(a,b')=\exp(-\beta |I|)\exp(\omega A\cdot B')\) with \(\omega=\beta/D_{\rm rep}>0\). Its positive series gives
\[
          \left\|\int R(a) A^{\otimes l}\,da\right\|
              \le e^{\beta |I|/2}\sqrt{l!}\,\omega^{-l/2}\sqrt\epsilon .
\]
A second bound is \((1+\sup\|A\|)^l\) by \(\|R\|_2\le1\). On the other hand \(W_1=\exp Q(A)\) for a real polynomial of degree at most four with sum of absolute coefficients bounded uniformly by \(C_I\). This follows by multiplying the representation matrices and their adjoints on each incident plaquette, including the fixed exterior entries. For a monomial of \(Q^j\) use the first moment bound to power \(1/4\) and the second to power \(3/4\), with \(l\le4j\). After summing the absolute coefficients and the exponential series this costs at most
\[
                C_I\epsilon^{1/8}
                   \sum_{j\ge0} C_I^j ((4j)!)^{1/8}/j! .
\]
The ratio of successive terms tends to zero. This proves (248a) uniformly in the exterior. It is an integral bound against the actual conditional weights, and requires no regularity of \(D\).

Use (22) with \(D_1(b',b,z)=g(b')\) with the displayed \(b,z\) parameters. Equivalently take the \(L^2\) integral of these functions of \(b'\) in \(b\), with the weights of (22), then divide by its denominator. There is a bounded version since
\(g=\epsilon^{-1}(f-Kg)=\epsilon^{-1}R\) and also \(|Kg|\le\epsilon^{-1}\) everywhere. Use \(g=\epsilon^{-1}(f-Kg)\) itself for pointwise representatives. All factors of (22) and the inverse denominator have fixed finite bounds, giving the asserted \(C_I\epsilon^{-2}\) bound.


Condition on everything except \(a,b\) in this gauge. The conditional density is proportional to
\[
                  W_1(a) K(a,b) W_{\rm loc}(b,z)K(b,c)
\]
with any additional parameters of \(W_1\) suppressed. Inserting \(D_2\) instead of \(D\) amounts inside the integral to replacing \(f\) by \(Kg\), by (22) and Fubini. The only unnormalized error is therefore the integral of \(\langle W_1,R\rangle\) in \(b\) against the last two displayed factors. The normalizer is bounded below by a positive constant depending on \(|I|\) and the coupling. This proves (247a). The solution operator for \(g\) commutes with simultaneous site rotations by invariance of \(K\). Equivalently average the approximation over these rotations as in §4.2. Thus \(D_2\) is a gauge-invariant function of just the required shortened arc in original variables. It is localized on the same spatial edges and their incident plaquette neighborhoods, allowing the additional endpoint and gauge reads in undoing the temporal gauge. One can take an increase by at most two spatial mesh steps per elimination in the temporal gauge. This follows directly from (22); \(W_1\) is used only in the **error** and need not be read by the replacement.

### 40.2. A power estimate for spatial averages

**PROVED.** Use a consecutive string of \(M_0\) observations spaced by \(P\) in \(x\), with a common transverse position. Consider \(D-D_2\) averaged along the string, optionally multiplied at each position by a bounded-by-one factor on the other arc. Suppose the spatial supports including incident plaquettes for distinct positions are disjoint. Then the averaged residual has \(L^2\) norm at most
\[
                      C_I(\epsilon^{1/8}+
                                     \epsilon^{-2}M_0^{-1/2}).
\]
For two different positions condition on all variables except the two sets of \(a,b\) variables. The two sets are conditionally independent since no plaquette meets both. In the chosen temporal gauge all the other reads of either residual are fixed, as are the extra factors. Thus the conditional product has magnitude at most \(C_I^2\epsilon^{1/4}\) by (247a) at both positions. In the square use the supremum bound for the diagonal. This argument exploits two weak errors together, avoiding multiplication of a weak error by the large norm on the other side.

Consequently in the average one can eliminate any **fixed** finite number of successive slices, from either end in either arc, at \(L^2\) cost \(C M_0^{-\delta}\) for some \(\delta>0\). For precision the cost is the distance to a function of the retained arc variables. With no eliminations it is zero, bounded by \(C M_0^{-1/2}\). If a sequence after the first elimination has exponent \(0<\delta'\le1/2\), use the result there with the first replacement divided by its bound, and multiply the error back by \(C_I\epsilon^{-2}\). The total is bounded by \(C(\epsilon^{1/8}+\epsilon^{-2}M_0^{-\delta'})\), giving the assertion on taking \(\epsilon=M_0^{-\delta'/4}\) for \(M_0>1\). The constants depend on the fixed number of eliminations and support sizes. Each elimination can use a new temporal gauge of the shortened arc by its gauge invariance. The distance estimate passes to convex combinations of these strings by the triangle inequality.

Apply this to \(V,W\) of §39. For either time half with a reflecting plane within one physical unit of zero, keep a specified adjacent pair of slices strictly inside the half near that plane, and for \(W\) a second pair strictly inside it near the opposite plane. For each observation use a proper arc containing its reads and its designated pair, of length \(O_m(d_N)\) in steps, choosing the two arcs disjoint. Eliminate to these pairs. The initial physical spatial radius is bounded in terms of \(m\), and the total enlargement in physical units is \(O_m(1)\) by the bound per step. Thus supports and incident plaquettes at string positions are disjoint for \(P\) sufficiently large depending only on \(m\). The membership of the conditional test in the gauge-invariant class on each proper arc follows from §1 just as in §4.1. This proves the first, nearby-half estimate of §39.2 at cost \(C_{m,N} M_0^{-c_{m,N}}\). The dependence on \(N\) includes the number of elimination steps.

The proof of (247) by the odd projection and compositions therefore gives all its conclusions at cost \(C_{m,N} P M_0^{-c_{m,N}}\). Invoke §39.3. For the short-signal estimate in that step one may use (103) for the larger cutoffs and, if needed for a fixed smaller cutoff, use (82) or the following direct bound. Opening or regluing any spatial seam costs at most \(C b_N\) per incident plaquette in the logarithm, by the bounded Wilson cost. This latter bound alone would require \(P\) large in terms of \(N\); to keep the uniform lower threshold in terms of \(m\) take (82) for **all** cutoffs, as in §16.1, and (157) for arbitrary larger sides. This yields (246a). There is also an argument avoiding the volume comparison in §15 altogether for each fixed cutoff if the starting period may depend on \(N\): tile arbitrarily large multiples by \(P\)-cubes for a loss \(O(b_N(Pd_N)^3)\) per tile. For arbitrary larger sides, bound the pressure drop by the one to an even larger common multiple of \(P\) by monotonicity, and use (157). This is absorbed by (94) for \(P\) sufficiently large in terms of \(N,m\). In these fixed-cutoff arguments the high-difference and fractional trace estimates of §§25–26, 30, 35 are not needed; (155)–(157) themselves use only ordinary transfer.



**PROVED (one explicit simultaneous bound, without a lower cutoff restriction).** There are \(K_m,c_m>0\) such that for \(L_y,L_z\ge P\) and
\[
                     L_x\ge \exp\big(\exp(K_m P^{2/3})\big)
\]
the TV in (246a) is \(\ge1-e^{-c_m P}\) for all large \(P\) and **all** \(N\ge m\).

Here are the constant checks. Put \(d=d_N\). Throughout §40.1 one can use \(\log(1+C_I)\le C_m d^{C_m}\). In fact all supports have \(O_m(d^3)\) spatial links per slice. The number of touching plaquettes is \(O(|I|)\), the coupling is bounded above by \(C(1+\log d)\) and bounded away from zero, and the sum of coefficients of \(Q\) is at most \(C(1+\beta)|I|\) by fixed representation size. Also \(\sup\|A\|=O(\sqrt{|I|})\). In the series for (248a) this permits an outside factor \(\exp(C_m d^{C_m})\) and a base \(C_m d^{C_m}\) for the powers indexed by \(j\). Use \((4j)!\le 4^{4j}(j!)^4\) by the multinomial formula and \(\sum_{j\ge0} x^j/\sqrt{j!}\le\sqrt 2\,e^{x^2}\) by Cauchy–Schwarz with weights \(2^{-j}\). All other costs in (247a) have logarithm bounded by \(C(1+\beta)|I|+C\). The \(O_m(d)\) steps of §40.2 multiply the constants by at most \(\exp(C_m d^{C_m})\) in total and reduce the exponent to at worst \(e^{-C_m d}\) by the indicated choice of \(\epsilon\). Hence, before trivial truncation by one, the error in (246a) can be taken as
\[
           \exp\big(C_m P+C_m d^{C_m} - e^{-C_m d}\log M_0\big).
\]
For \(d\le K' P^{2/3}\) this suffices by making \(K_m\) large depending on \(K'\). For larger \(d\) apply (245), taking \(K'\) sufficiently large first. No claim is made that this sufficient spatial length is optimal.

