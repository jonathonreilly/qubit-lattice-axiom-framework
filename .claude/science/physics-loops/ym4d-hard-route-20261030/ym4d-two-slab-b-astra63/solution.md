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

**CITED (motivation only).** Positive transfer and purity doubling appear for example in the unrefereed [two-dimensional \(O(3)\) trace argument](https://github.com/openai/math/blob/main/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/build/sections/trace.tex#L110-L260), locally `dl/o3trace/trace.tex` lines 110–260. For higher-dimensional context see [Grover, section III](https://arxiv.org/abs/2611.07400) and the [total purity preprint, section 4](https://rstation.ai/problems/yang_mills/papers/4) (HTML text lines 166–175 for its recursion), treated as unrefereed. Below I give a self-contained argument using **unit increments** of the sides and the entropy at each increment. No outside estimate is used to certify any value for the Yang–Mills partition functions.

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

* The original unconditional marginal of each replica with the pins remains the ordinary forward experiment. Given the additional values, fix the corresponding non-tree logarithms (67) using the same reference in both copies. The remaining variables have the indicated densities with the fixed values inserted, up to constants depending on the conditioning. The principal chart ambiguity has probability zero by the positive continuous link densities given the pin likelihood, relative to Haar. Frozen site gauge variables require no change in any cost.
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

Let \(B\) be a spatial and temporal tile of physical side \(h_j\) and \(B^+\) its enlargement by \(h_j\) in maximum distance. Later \(h_j\) is a small fixed multiple of \(P\,2^{-(j-m)}\). Use \(X_B\) for the level-\(j\) coordinates assigned to \(B\). Let \(J\) denote any subset of the other level-\(j\) coordinates, representing previously retained tiles. Put \(Y=U_{j-1}\) if \(j>m\), omitting \(Y\) for \(j=m\). Let \(R\) comprise all the level-\(j\) coordinates, tags of that step (for \(j>m\)), and finer links and tags at positions **outside** \(B^+\), ignoring duplications. Then for \(j>m\)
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
