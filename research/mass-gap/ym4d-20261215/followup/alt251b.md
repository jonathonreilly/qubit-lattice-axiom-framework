# AT251b. Tetrahedral colors remove the coefficient cap at fixed rank

28 December 2026 UTC. Under [AT251](alt251.md)'s assumptions, **(3) holds for every fixed number of rows without any bound on the maximum column** beyond row orthonormality. All support and limit qualifications there remain in force. This covers arbitrary nonlinear processing of finitely many traceless orientation sums with arbitrarily severe cancellations after conversion to face coefficients. Take an orthonormal basis of the actual face row span first.

## 1. A regular zero for the three-color quadratic map

Use $M_A$ of AT251 §2. At each vertex $x$, every row satisfies
$$
                        \sum_{p\ni x} w_p=0 .                       \tag{1}
$$
Indeed multiply $\sum_A a_A=0$ by the four midpoint factors. In the term of orientation $A$ the factors along $A$ remain multiplying $w_A$. These average the four faces of this orientation incident at the vertex. The identity is local even for very long rows.

Use real vector potentials on oriented links, with sign reversal on reversal, and write $d$ for the linear lattice curl. Let $n_i$ for $i=0,1,2,3$ be $(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)$ in that order. At vertices with even coordinate sum choose finitely supported real numbers $h_x$. On all eight rays from each such vertex set
$$
        A_{x,x\pm e_i}=h_x R_x n_i,\qquad
        (R_x)_{cc}=\prod_{j=0}^3(n_j)_{c+1\bmod 3}^{x_j},
                 \quad c=0,1,2
$$
with $R_x$ diagonal. Every edge has exactly one even endpoint. At a face $p$ in directions $i,j$ the contributions from its two even vertices $x,y$ are, up to signs, $h_z R_z(n_i-n_j)$ for $z=x,y$. They are orthogonal. Indeed $R_xR_y$ has diagonal given by the coordinatewise product $n_i n_j$ cyclically shifted, since $y-x=\pm e_i\pm e_j$. This product before shifting is negative exactly in the two nonzero entries of $n_i-n_j$. After shifting it has one sign of each kind there. Hence
$$
          |(dA)_p|^2=8(h_x^2+h_y^2),\qquad
          \sum_p w_p |(dA)_p|^2=0                                  \tag{2}
$$
by (1).

Use the [CC249 §2](crit249.md) patch with all 96 positive links based on $\{0,1\}^3\times\{0,1,2\}$ and **all** 276 faces meeting these links. For the restricted family just constructed the matrix
$$
                B_{(e,c),p}=d_{pe}(dA)_p^c                           \tag{3}
$$
still has full column rank for some choice of $h$. An [exact witness](alt251b.py) uses the even corners of these faces in lexicographic order. Start $z=13$ and for each corner set $z\gets 48271z\bmod 2147483647$ and $h_x=z\bmod 1009$. In the CC249 link, color and face order, eliminating columns against the first available pivot row modulo 1009 gives 276 pivots with product 769. This witnesses a nonzero integer minor, using the pivot rows in pivot order. The smaller $2^4$ box gives rank 189 for 192 columns. Dropping a color fails by row count. A [second elimination](rank251.py) builds the columns directly from the two even stars up to a whole-column sign and pivots from the other end. It also finds rank 276 modulo 1009, 1013 and 1019. The first runner checks (2) at every patch face over the integers and catches omitting the cyclic shift.

Translate a patch by a vector with even coordinate sum. The same witness translates, up to a common orthogonal color change. Such patches cover all faces, since a desired base is either the origin or the first unit vector relative to a suitable patch. For any finite list of these patches choose one $h$ supported on the union of their even corners so every one of the patch matrices has full column rank. The product of the finitely many witness minors is a nonzero polynomial of those variables, including for overlapping patches. Use **all** links of the corresponding even stars for the potential, including those outside the patch. This preserves (2).

## 2. Positive density in every fixed-dimensional limit

Let $k$ be fixed, and consider any sequence of these orthonormal arrays. The comparison law in [CC248](crit248.md) is
$$
           W^0=w\big((|G_p|^2-3/2)/2\big)_p ,
$$
where $G$ has three independent colors of covariance the infinite orthogonal curl projection $P_c$. Along every subsequence one can pass further so the laws converge in total variation to a density **positive almost everywhere on all of** $\mathbb R^k$.

First they are precompact in variation. Second moments are bounded by [CC247 §2](critic247.md), and [CC249 (8)](crit249.md) gives uniformly arbitrarily small variation error on convolution with sufficiently narrow independent normals. Take a small fixed singular cutoff first and a much smaller smoothing width second. Along any weakly convergent subsequence the convolved densities converge pointwise and in integral norm by integrating the minimum with the limiting density. Removing the smoothing gives a Cauchy sequence in variation and an absolutely continuous limit. This reasoning applies also to the tilted laws in AT251 §3 as the cutoff diverges, using (2) there for the second moments. Work on sides sufficiently large along any diagonal witnessing a failure of the iterated limit, so the moment and local convergence errors there vanish.

After passing to a subsequence choose at most $k$ face columns having limits forming a basis of a subspace $U$ of dimension $r$, such that the maximum length of the projections of **all** columns onto $U^\perp$ tends to zero. Start with the zero space and if necessary pass to a subsequence selecting a column with residual bounded away from zero and then converging, adding its limit to the basis. Rotate the fixed output coordinates to split $U$ and $U^\perp$. The last $k-r$ coordinates converge along a further subsequence to a nonsingular centered normal if this dimension is positive. Indeed their covariances lie between $cI$ and $CI$ by CC247 §2. For each linear combination the centered quadratic form in independent normals has largest absolute eigenvalue tending to zero by compression with the covariance projection, since its diagonal weights before compression tend uniformly to zero. The sum of squared eigenvalues stays bounded. Expanding each independent centered square's log characteristic function to second order gives a remainder bounded at each fixed argument by a constant times the largest absolute eigenvalue times that sum. Take a converging covariance subsequence and use characteristic functions. This already proves positivity if $r=0$.

For $r>0$ cover the selected faces by $r$ patches as above. Pass further so their bounded relative offsets are constant and all other pair distances tend to infinity. Within each resulting finite cluster stabilize the incidence pattern of the patches and stars, using even translates. Let $S$ be the links of the even stars used in §1 on these patches. Its size is bounded solely in terms of $k$. Identify the labeled sets $S$ from term to term by the translations, and take convergent face coefficients on all faces incident to them. Write
$$
                   G=G'+d Z/4
$$
where $Z$ consists of independent standard normals in three colors on $S$, extended by zero, independent of $G'$. This splitting is possible since $d d^*\le16P_c$ as in CC249 §1. Conditional on $G'$ the output takes the form
$$
 W^0=Q_n(Z)+L_n Z+B_n,\qquad Q_n(z)=\frac1{32}\sum_p w_{\cdot p}|(dz)_p|^2 .
$$
Here $n$ indexes the sequence. The homogeneous coefficients converge, and the linear and constant coefficients are tight by bounded second moments of the output, bounded coefficients of $Q_n$, and independence and orthogonality of constant and linear terms in $Z$. Their last $k-r$ linear rows vanish in second norm, since only finitely many incident faces enter, the projected columns there vanish and $G'$ has bounded coordinate variances. The corresponding quadratic rows converge to zero too. Pass to a joint limit of the coefficients independent of $Z$. The last outputs in this limit are therefore determined by these coefficients and have the preceding normal law.

Let $Q$ be the limiting homogeneous map on the first $r$ rows. Choose the common potential $A$ from §1 in the stabilized patches. Equation (2) gives $Q(A)=0$ by taking limits of the finite identities. Moreover $DQ(A)$ is onto. If a combination of its rows vanishes, restriction to each patch's 96 links says the corresponding combination of the limiting face coefficients is killed by (3), with the harmless common factor $1/16$. Every incident face was included. Hence the combination vanishes on the selected basis columns, proving the assertion.

For **every** fixed pair of lower coefficients $L,B$ on the first $r$ rows, the image law of $Q(Z)+LZ+B$ assigns positive probability to every positive Lebesgue measure set. Indeed for each target $y$ solve
$$
            Q(a)+t^{-1}La+t^{-2}(B-y)=0
$$
near $A$ for large finite $t$ by the implicit function theorem on $r$ independent derivative columns. The map has full rank at the resulting preimage $ta$ of $y$. By local change of variables and strictly positive Gaussian density its image dominates a positive multiple of Lebesgue measure on a neighborhood of $y$. Use a countable subcover. Now condition on the limiting coefficients. For a joint target set of positive measure, its slices in the first $r$ coordinates have positive measure on a positive measure set of the remaining coordinates, hence with positive probability by the nonsingular normal law there. This proves the required positivity, including $r=k$ by omitting the slice step.

## 3. Return to rare readings

Replace the first-moment comparison in AT251 §3 by [CC249 (2)](crit249.md) with $W^0$ as reference. It gives $E|v|=o(1)$ by clipping at a fixed bound and sending that bound up last. It applies before the spatial limit with vanishing extra error on sufficiently large sides. Indeed the trace residual input passes by local moments at each fixed cutoff, and CC248 §3 and CC249 §§2–5 use only finite Gibbs boxes, face tails and that residual. The distant row remains exterior.

If (3) of AT251 fails, choose a witnessing sequence of centered real band units as there. Pass to a common subsequence along which the original $W$ law tends in variation to the strictly positive density of §2, and the two-ended tilted $W$ law tends in variation to some absolutely continuous law by the same compactness. The latter is absolutely continuous with respect to the former. For the varying events $\{|v|>1\}$ their original probabilities tend to zero, hence so do their tilted probabilities, by absolute continuity of the two **fixed limits** and variation convergence. Transfer to $\rho$ by AT251 §3. Its conditional Cauchy step now gives $E|v|^2=o(1)$, a contradiction.

The submersion is a property of the Gaussian comparison. The Wilson conclusion uses the actual pressure, tilt and conditional estimates in AT251. No rate uniform in growing rank follows from compactness. Retain the thin-slab restriction and all hidden-sign controls there. The next test is a quantitative lower on the reference law when several nearly dependent columns are present. No claim of independent verification, matched interacting fields, vacuum simplicity or a physical gap.
