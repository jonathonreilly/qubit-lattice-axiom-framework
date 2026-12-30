*Row 2760, gpt-6.3-astra max, final state after its fourth and last session, 30 December 2026, 02:33 UTC; NOT CHECKED by another model. Written by the author, no Lean run.*

# What a turn costs in the Wilson field

**Proposed expert prompt — Michael Aizenman** (my reconstruction). Start with an exact positive representation of the signal on the interacting measure. Find a local fluctuation that dissipates it even after conditioning on its surroundings, and count how often the signal must encounter that fluctuation. A bound on the full Hessian can lose to gauge modes, crossing counts alone leave diffusion intact, and a strong-coupling expansion can miss the target regime. Test the claimed loss against a free field and exhibit every surviving channel.

## Current summary

**ARGUED.** Keep the Jaffe–Witten goal. A signed partial sum needs no interpretation as a probability of individual paths. The useful question is which part of the full covariance can make very many changes of direction. No owner resources were needed.

**PROVED on paper, §§43–56.** On ordinary isotropic SU(2) Wilson tori, including \(\beta=1\), measure a part of the intervening velocity inside a return of two mixed Hessian crossings. At \(m\) different heights in direction 1 choose sections of \(K_j\) parallel links. Take the span of **all** adjoint transports through one link per section, with arbitrary exterior coefficients. Project in the energy of the inverse. Always add its complement back. Write
\[
          b=1+\beta,\qquad \Lambda=b^{-2}\sum_j K_j^{-1}.
\]
At \(\beta\ge1,\ \Lambda\ge C(1+\log b)\), for a split in which each group omits a direction, the measured return \(B_1\) satisfies
\[
        B_1\le (C/\Lambda^2)(1-R)+e^{-c\Lambda}I
\]
with \(R\) the full return. For \(l\) returns the signed coefficient at \(j\) measured visits costs at most \((C/\Lambda)^j\) if \(j/l\ge e^{-c'\Lambda}\). All positions are summed before absolute value. The marks are arbitrary centered unit readings on the starting group. Light and three free colors put the entire signal of §46 at \(j=l\), with a positive tail through order distance squared returns.

**Too few visits also cost.** For the same expansion cycle through \(\lceil C b^C e^{C\Lambda}\rceil\) disjoint placements of the spaced sections of §51. Equations (208), (219) charge the absolute grouped tail exponentially outside
\[
                  c b^{-C} e^{-C\Lambda}<j/l<e^{-c'\Lambda}.
\]
The box must fit the placements. Rates are independent of larger periods. Equation (224) shows that with enough placements, nearly all the required visits are in the part represented by a conditional mean. There is no assertion that the remaining signed sum is large.

**Physical time, even after arbitrary delay.** On the vacuum transfer at finite spatial volume, expand a normalized delayed pair by the same sections measured on the actual spatial slice. A contribution measured every two steps for \(l\) steps costs \(e^{-c\Lambda l}\), (231)–(232), for every earlier delay. The free signal retains a positive fraction even when the earlier and later delays both grow like the window size. Comparing the full block with the spatial exterior costs \(e^{C\beta n_0}\) in the lower estimate, (229)–(230). Within the measured part, visits whose conditional mean vanishes have a geometric price **with no frequency floor**, even after summing arbitrary ordinary intervals in susceptibility units, (233)–(236). That component is absent in the free control. Equation (238) also charges discrepancies of the full count from the sum of the squared conditional projections of 1, measured on the same field.

**Unrestricted tail on magnetic inputs.** For (194) with all internal components restored, the absolute tail from \(k\) returns is at most \(C[(C/\Lambda)^{2k}+b^2e^{-c\Lambda}]\) in equal-time units. The width dependence has a converse. On spaced sections the squared projection of a constant lies between \(e^{-C\Lambda}\) and \(e^{-c\Lambda}\), (196). At small \(\Lambda\) local scalar contractions can approximate exterior readings even on a single slice, (200). A visit need not transmit color between two endpoints.

**FAILED for the whole SU(2) return at unit coupling.** The channel represented by a conditional mean remains at the allowed frequencies. See §57 for the first missing estimate. No mass gap in physical units or slow Wilson example was established. Earlier §§12–14 give a full lattice estimate through \(\beta=N^2/16\) for SU(\(N\)), reaching \(1/4\) for SU(2). Sections 16–41 treat other signatures of long returns. These are author proofs without independent review. All Lean drafts are unrun. The next calculation and sources are at the end.

## Investigation

### 1. Question and choice of observable

**CITED.** Jaffe and Witten, §4, p. 6, require a nontrivial theory with axiomatic properties and a spectral gap for each compact simple group. The local November comparator description expressly leaves the gap open. I use neither a continuum construction nor any matching claim as an input.

**ARGUED.** The problem is well posed at the level needed here. A universal cost per crossing of a fixed split could demand control even on one-forms invisible to all scalar sources. I will first test *actual neutral correlations*, at arbitrary positive Wilson coupling. An especially useful control should itself have many turns. Switching from time versus space to a partition that alternates one spatial polarization in time makes this possible. This avoids declaring victory just because the control has a zero-step route.

**Target.** Resolve each complete return by the representation degree in the link being visited. Allow arbitrary dependence on the rest of the field, including on links visited previously. Seek a strict price even when the allowed degree is a large, arbitrary fixed integer. A linear equation in the gauge potential has no reason to pay this price. The possible source of a loss on the Wilson field is that the drift raises the degree on *four* links at once. It must be checked after the other three legs and all branches have been added. Triangular elimination on one square and local differentiation are the proposed tools. The issue at high coupling is to avoid exponential costs from comparison of densities.

**Scope of the record.** The nearest calculations I located are row 2756, §§2–3, 4.2, 8–10 and 13.84–90. These suggest looking at the actual inverse, comparing the free transverse square, and using local differential tests. The cutoff here concerns the active link's own variable in a return. In particular, a velocity of the form of a gradient of a linear quaternion coordinate is allowed at cutoff one. Simple projection onto link constants would miss this case. All mathematical inputs used from the record are derived below.

### 2. Exact geometry and field operators

Use a four-dimensional rectangular periodic lattice with all periods at least four. Put an independent unit quaternion coordinate on each positively oriented link before weighting. The probability is proportional to
\[
 e^{-S}\prod_i dX_i,\qquad S=-\beta\sum_p h_p,\qquad
 h_p=\operatorname{Re}\!\prod_{i\in\partial p}X_i^{\pm1},\qquad \beta>0 .
\]
Haar has mass one. The metric on each factor is the unit round metric. The product on a square is ordered around it. Let \(D_{ia}\) be the three unit frame derivatives \(X_i\mapsto\exp(ta)X_i\), \(a=\mathbf i,\mathbf j,\mathbf k\). A row means all three frame coefficients. Write \(d\) for exterior differentiation on the product, \(\delta\) for its weighted adjoint, \(L=\delta d\) on scalars and \(H=d\delta+\delta d\) on one-forms. Put
\[
 Q(u)=\|\delta u\|^2+\|du\|^2,\quad
 B=2+\beta+\beta^{-1}.
\]
All norms use the field law and sum over the indicated indices. Constants independent of the periods, field and coupling are denoted by \(C,c>0\), with subscripts for other dependencies. All claims labelled PROVED are written arguments by the author, without an independent review or Lean run.

**PROVED.** The off-row blocks \(K_{ij}\) of \(H\) are the mixed action Hessians, vanish for non-neighbours, and have row and column norm sums at most \(C\beta\). Also
\[
 Q(u)=\|\nabla u\|^2+\langle u,(2I+\nabla^2 S)u\rangle,\qquad
 \|D u\|^2\le C\big(Q(u)+(1+\beta)\|u\|^2\big).                 \tag{1}
\]
Here \(D\) differentiates coefficients in the frame, in all field variables. To see this, use the exterior derivative as the alternating covariant derivative and its Haar adjoint as negative covariant contraction. Expanding their anticommutator in a normal frame leaves the rough square and the commutator of covariant derivatives contracted on one index. This is the Ricci endomorphism, \(2I\) on the product of unit three-spheres. Adding contraction by \(\nabla S\) to the adjoint adds the drift \(\nabla_{\nabla S}\) and \(\nabla^2 S\), by the product rule. The drift combines with the rough square to give the weighted derivative energy. Frame connection coefficients are bounded constants acting only on the same link, by the bracket formula for the round invariant metric. Each link touches six squares, each with bounded derivatives of every fixed order. This proves (1), including the block assertions. In this frame \(H\) is componentwise \(L\) plus a bounded constant first order term on the row's own link and a local order-zero matrix of size \(O(1+\beta)\). Indeed the drift acting on the frame adds only a local multiplier.

At each fixed volume the scalar kernel consists of constants. A one-form in the kernel is closed, hence exact by path integration on the simply connected product, and its potential is constant by adjunction. The operators are elliptic with smooth coefficients on a compact manifold, so these kernel arguments on smooth eigenvectors apply and the positive spectra are separated from zero at that volume. Alternatively the scalar Haar harmonics give compactness of the first derivative ball by truncation at finite volume. Equivalence of the fixed-volume weighted and Haar norms and (1) give compactness for both forms. In the frame their equations have componentwise principal part the Haar Laplacian, with smooth lower terms. Inverting one plus that Laplacian gains two derivatives, so the eigenvector equations bootstrap to every derivative order and hence to smoothness. From \(Hd=dL\) and adjunction one gets
\[
             \langle dF,H^{-1}dG\rangle=\operatorname{Cov}(F,G) . \tag{2}
\]
We take the pairing conjugate linear in its first entry. First use smooth centered marks, then use the isometry in (2) to take limits. No volume-independent bottom of \(H\) is presumed.


### 3. Estimates for testing identities

**PROVED.** Here are the norm details used to keep both the lattice volume and the degree dependence under control. Use ordered arrays \(J_r h=(D_{b_1}\cdots D_{b_r}h)\), summing all frame indices and all original entries in square. Put \(J_0=I\). For a positive integer \(N\) set
\[
      Z=C_0 BN^2,\qquad |h|_r=\max_{0\le l\le r}Z^{-l}\|J_l h\|,
       \qquad M=(C BN)^{C N}.                                  \tag{3}
\]
In estimates involving \(M\), the absolute \(C\) may increase. We only need \(r\le c_0 N\) for a fixed finite absolute \(c_0\), and can choose \(C_0\) after \(c_0\). Extra labels, such as one index per square and local harmonic coordinates, are carried in the squared norm. The following estimates apply with different specified links and bounded local lists in every row.

* If a multiplier on a bounded set of links has derivative arrays through order \(l\) bounded pointwise by \(A(CN)^l\), multiplication costs \(C A\) in \(|\cdot|_r\). Indeed use the product rule and \((1+CN/Z)^r\) for \(r=O(N)\). Local polynomials of degree \(O(N)\) in a bounded number of unit quaternions, expressed using unitary representation matrices of those degrees, have such bounds with polynomial \(A\) for polynomial sums of bounded coefficients. This follows by differentiating tensor powers, with at most \(C N\) choices at each derivative. Single frame derivatives and their adjoints \(D_b^*=-D_b+D_b S\) cost \(C Z\) from order \(r+1\) to \(r\) for a prescribed index. For a full gradient use the array norm directly.
* For any vector of scalar coefficients \(v\), also with some rows zero, (1) gives \(\|\sum_b D_b^*v_b\|\le C(\|J_1v\|+\sqrt B\|v\|)\). For \(L_E=\sum_{b\in E}D_b^*D_b\) on any set of complete links this bounds \(\|L_E f\|\) by \(C(\|J_2 f\|+\sqrt B\|J_1 f\|)\). Moreover \(|L_E f|_r\le C Z^2 |f|_{r+2}\). To check the differentiated bound, a frame derivative commutes with the Haar Laplacian on \(E\), since it generates isometries. Differentiating the drift gives
\[
       [D_a,L_E]=\sum_{b\in E}(D_bD_a S)D_b.
\]
When \(a\) is in \(E\) the bracket on \(D_b\) changes the order of the two derivatives on \(S\) by skew symmetry of the frame structure constants. Otherwise the links commute. The displayed matrix and its order-\(l\) derivatives have row and column bounds \(B C^{l+1}\), with the differentiated indices summed, by bounded incidence. Thus the commutator contribution at order \(r\) is bounded by
\[
      CBr\sum_{l=0}^{r-1}\binom{r-1}{l}C^l\|J_{r-l} f\|.
\]
Indeed choose the commutator position, then the derivatives hitting its coefficients, and retain the replaced derivative among those on \(f\). This proves the assertion on division by \(Z^r\). These estimates hold for the adjoint too, since \(L_E\) is self-adjoint. Changing the drift on a bounded number of links by smooth local terms of size \(O(B)\) with the same derivative bounds costs at most \(C Z^2\) in either direction by the first bullet.
* On the scalar band \(L\le C_1 B\), \(|h|_r\le C\|h\|\), choosing \(C_0\) also according to the fixed \(C_1\). Indeed, let \(A_l\) be the supremum of \(\|J_l h\|\) on the unit ball of this band. Pair \(J_l h\) with \(L J_l h\). The preceding commutator gives
\[
 A_{l+1}^2\le A_l\left(C_1 B A_l+
        C B l\sum_{j=0}^{l-1}\binom{l-1}j C^j A_{l-j}\right).
\]
Induction gives \(A_l\le Z^l\). For any bounded fixed order this same proof gives \(A_l\le C_l B^{l/2}\).

In particular a differential error made from \(O(N)\) prescribed local derivatives of an \(L^2\) array, with local coefficients of the preceding type and total multiplication and summation cost at most \(M\), can be tested by moving the derivatives onto the test, at cost \(M\) times a norm (3) of order \(O(N)\). The array of errors must itself have bounded square sum. When a scalar \(\delta u\) occurs once per square, this last condition needs a separate argument. If there is at least one derivative on \(\delta u\) from a link of that square, move all but its innermost derivative to the tests. Collect the last adjoints as a **single divergence**, summing tests at the same frame index first. There are only boundedly many squares per index. Use the second bullet on this array, costing one more full derivative of the tests. This pays for \(\|\delta u\|\) just once. These arguments also apply to a divergence over exterior links of a square-indexed error vector. There one moves the divergence to the test as one full gradient before moving the local derivatives. No sum of the norms of one scalar over all sites is used.

### 4. A missing direction, including a local version

**PROVED.** Suppose two opposite links of a square have identically zero rows of \(u\). Let \(J\) collect any output links each having such a witness. Then for arbitrary smooth tests on those links,
\[
    |\langle u_J,h\rangle|
       \le C\beta^{-1}
            \sum_{l=0}^3 B^{(3-l)/2}\|J_l h\|\, Q(u)^{1/2}.       \tag{4}
\]
One face may be used a bounded number of times. In particular for a compression to links omitting one direction, at \(\beta\ge1\)
\[
                           H_{\rm comp}\ge c/\beta .              \tag{5}
\]
At \(0<\beta<1\) a lower bound \(c B^{-C}\) suffices here.

To prove (4) let \(X\) denote a frame field on a zero row. Its Lie derivative obeys \({\cal L}_X u=i_Xdu\), by expanding the alternating derivative. The Haar codifferential commutes with Lie derivatives of Killing fields by isometry invariance. The drift is contraction with \(\nabla S\), whose Lie derivative is \(\nabla XS\). Hence \(s=2,3\) nested commutators of these Lie derivatives with \(\delta\), with both zero links represented, give \(u(\nabla X_1\cdots X_s S)\). In the expanded commutator one term is \(X_1\cdots X_s\delta u\). Every other term is a scalar derivative word, then \(\delta\), then some Lie derivatives on \(i_Xdu\), with \(s-1\) derivatives apart from the divergence and contraction. A Lie derivative in the frame adds only a constant bracket on that link. Testing the first term uses the single divergence argument in §3. For the other terms move the divergence as a full gradient. Every prescribed adjoint derivative counts as one derivative or a factor \(C\sqrt B\) in the indicated sum. Indeed \(\|D_b^*f\|^2=\|D_b f\|^2+\langle f,(D_b^2 S)f\rangle\) by expansion, and commuting a free derivative past that adjoint adds a same-link bracket and a bounded-incidence multiplier of size \(CB\). The latter uses up two derivatives. Iterating through at most three gives exactly the powers in (4). The contractions of \(du\) have bounded squared multiplicity.

Only the common square remains on the other side. Orient its product \(A\,U\,C\,V\), with \(U,V\) the zero rows. At \(U\) take three first insertions and one twice repeated axis giving \(-U\), an orthonormal basis of quaternions. At \(V\) take three tangent insertions. After division by \(-\beta\) these tests read \(\operatorname{Re} A(x q+q y)C r\) on the two remaining velocities \(A x,y C\), for the four \(q\)'s and three \(r\)'s. Inversion and choice of left or right invariant fields only change orthonormal frames. With a full fourth \(r\), the squared sum is \(4(|x|^2+|y|^2)\) since \(\sum_q qy\bar q=0\) for imaginary \(y\), by checking the standard quaternion basis and using orthogonal invariance. The omitted squared sum is at most \((|x|+|y|)^2\) by the transpose norm of \(q\mapsto xq+qy\). Thus the remaining Gram matrix is at least \(2I\). Its inverse gives smooth local reconstruction coefficients with bounded derivatives through order three. Applying the tested commutators with these coefficients proves (4).

If all active links have witnesses, project their coefficients onto the scalar band \(L\le C_1 B\). For \(\|u\|=1,\ Q(u)\le1\), (1) gives squared mass at least \(1/2\) there for \(C_1\) large. Test by this projection in (4) using the last bullet of §3. This gives (5) and the asserted smaller-coupling version. Omitting one direction gives witnesses in the plane of the tested link and that direction.


**PROVED, removing the exterior error.** At \(\beta\ge1\), if the witnesses are available on \(J\) only, let \(J'\) consist of the links of \(J\) at graph distance greater than three from its complement. Adjacency means sharing a face. Then
\[
                       \|u_{J'}\|^2\le C\beta Q(u).               \tag{6}
\]
All rows beyond the witnesses can be arbitrarily large. This assertion uses zero rows on the input sides, as in (4).

Here are details of the local regularity step. Write \(G=I+L/B\) on scalar coefficients and use \([s]\) for the norm \(\|G^{s/2}h\|\), with negative orders by duality. For \(0\le s\le4\) integer the positive norm is comparable to \(\sum_{j=0}^s B^{-j/2}\|J_jh\|\). For the upper derivative estimates use
\(\|J_2 f\|^2\le\|L f\|^2+CB\|J_1 f\|^2\), by pairing \(Df\) with \(L Df\) and using the commutator in §3. Apply this to \(Df,D^2 f\) in turn, commuting \(L\) to the right by the same formula. The errors at order \(j\le2\) in \(LJ_j f\) are bounded by \(CB\sum_{k=1}^j\|J_k f\|\). Terms \(J_j Lf\) use the already proved order \(j\) bound and spectral calculus. For the reverse comparison, expand \(G\) through the required powers using the bounds for \(L_E\) in §3 at orders \(0,1,2\), with scale \(\sqrt B\) in place of \(Z\). Those bounds hold for these fixed orders by the very same divergence and commutator inequalities. For odd order use \(\|G^{1/2}f\|^2=\|f\|^2+B^{-1}\|Df\|^2\). This proves the norm comparisons. Consequently local smooth multipliers with bounded derivatives through four are bounded on these orders, also by duality. A prescribed \(D_b^*\) costs \(C\sqrt B\) from \([s+1]\) to \([s]\) for \(0\le s\le3\), by commuting the free derivatives and using the single adjoint identity from §4.

Equation (4) now gives \(\|u_J\|_{[-3]}\le C\sqrt B\sqrt{Q(u)}\). On any rows \(\|(Hu)_{\rm rows}\|_{[-1]}\le C\sqrt B\sqrt{Q(u)}\) by Cauchy–Schwarz in \(Q\) and (1) on tests supported there. In the row equation
\[
            G u=B^{-1} Hu + (I-B^{-1}V)u - B^{-1} A D u
\]
\(V\) is the order-zero matrix from §2, \(A\) the bounded first order frame coefficients. Suppose the \([-s]\) bound \(C\sqrt B\sqrt Q\) is known on a set, \(s=3,2,1\). Restrict the equation to rows whose neighbours are still in the set. The last two terms have \([-s-1]\) norm at most \(C\sqrt B\sqrt Q\) by the multiplier and adjoint bounds and bounded incidence. The first term does too. Applying \(G^{-1}\) gains two orders, hence gives the same bound at \([1-s]\). Three steps prove (6). This gains regularity from the equation on a bounded number of layers. No cutoff was placed on the size of the exterior field response.

### 5. Four simultaneous rises of degree

**PROVED, algebra.** Write \(\mathcal P_n\) for restrictions of degree at most \(n\) polynomials to a single unit quaternion. Let the exact degrees be its orthogonal increments under Haar, including zero. In representation language degree \(l\) is spin \(l/2\). A frame change between left and right can change a cutoff, so from now on the cutoff always applies in the frame in §2. On a face use the four separate degrees \(\mathbf d=(d_1,\ldots,d_4)\), and write \(m=\sum_i d_i\), \(\mathbf1=(1,1,1,1)\). Define
\[
       R_{\mathbf d} f=\operatorname{proj}_{\mathbf d+\mathbf1}(h_p f)
               \quad(f\text{ of degree }\mathbf d).
\]
For \(0\le d_i\le n\) this map is injective and has a left inverse of norm at most \(C(n+2)^C\) in Haar norms. Moreover
\[
 \operatorname{proj}_{\mathbf d+\mathbf1}
       \sum_{i\in p} D_i h_p\cdot D_i f=-m R_{\mathbf d} f.       \tag{7}
\]

To see the degree facts, identify a quaternion with
\(\left(\begin{smallmatrix}z&w\\-\bar w&\bar z\end{smallmatrix}\right)\), with determinant its squared norm. The four matrix entries become independent linear coordinates after complexification. The degree-\(l\) matrix coefficients of the symmetric tensor power on \(\operatorname{Sym}^l\mathbb C^2\) are harmonic homogeneous polynomials. Indeed their generating powers \((a^T X b)^l\) are harmonic, since the determinant differential operator, proportional to the Euclidean Laplacian, kills these powers by the rank-one coefficient matrix. They are independent by restricting to \(X=u v^T\), where they give all monomials of bidegree \((l,l)\) in \(u,v\). Their count \((l+1)^2\) is the harmonic dimension, by subtracting dimensions at \(l,l-2\). This subtraction follows by decomposing into harmonic terms times powers of the squared radius, successively cancelling Laplacians using \(\Delta(|x|^{2r}H_k)=4r(k+r+1)|x|^{2r-2}H_k\) for harmonic homogeneous \(H_k\) in four variables. Polar coordinates give the eigenvalue \(\lambda_l=l(l+2)\) for the negative sphere Laplacian, and distinct degrees are orthogonal. Polynomials are dense by separation of points. Multiplication by a linear coordinate moves degree by \(+1\) or \(-1\), by degree and orthogonality. This applies also to each occurrence in \(h_p\), since quaternion inversion on the unit sphere is linear conjugation. The product rule for the negative Laplacian gives (7) since \((3+\lambda_l-\lambda_{l+1})/2=-l\).

For the quantitative inverse give complex polynomials in the spinor coordinates the norm in which distinct monomials \(z^\alpha\) are orthogonal of squared norm \(\alpha!\). Restriction to \(u v^T\) sends a degree-\(l\) function to one whose squared norm is \((l!)^2(l+1)\) times its Haar squared norm. In fact a unit symmetric tensor has polynomial norm squared \(l!\), by the binomial expansion in the normalized monomial basis. Each matrix entry in orthonormal bases has Haar squared norm \(1/(l+1)\) with different entries orthogonal. For the latter identity average a matrix unit under conjugation, which gives its trace times \(I/(l+1)\) by irreducibility. Diagonal rotations separate the monomials and the two complex raising and lowering infinitesimal rotations connect successive monomials, proving irreducibility. Take products over the four edges. Restriction kills lower harmonic terms of the homogeneous product, since they contain a determinant. Hence \(R_{\mathbf d}\) becomes multiplication by the fixed nonzero polynomial \(P=h_p|_{X_i=u_i v_i^T}\) in these coordinates. Here the holomorphic extension is half the trace of the ordered product, with adjugates for reversed edges. Each adjugate maps rank-one matrices onto rank-one matrices. Values giving the same rank-one diagonal projector on each oriented edge show \(P\ne0\).

In the monomial norm multiplication \(M_P\) has adjoint \(\bar P(\partial)\), conjugating coefficients. The product rule gives
\[
        M_P^*M_P=\sum_{\alpha}\frac1{\alpha!}
                    M_{\partial^\alpha P} M_{\partial^\alpha P}^* .
\]
Indeed expand the derivatives falling on \(P\) and use the binomial coefficients on each monomial. A nonzero derivative of total order \(\deg P\) supplies a positive constant multiple of the identity. On converting the two norms back to Haar, the ratios of the four successive factorials and dimensions are polynomial in \(n+2\). This proves the inverse bound. In particular no lower bound on the sampled value of a plaquette is required.


### 6. A local estimate for a finite representation cutoff

**PROVED.** Let \(\mathcal F\) be any family of elementary squares. Let \(C_{\mathcal F}\) be the union of their links. Suppose each row \(u_i\) for \(i\in C_{\mathcal F}\) belongs to \(\mathcal P_n\) **in \(X_i\) only**, with arbitrary coefficients depending on all the other links. There is no restriction on other rows. For \(N=n+1\), \(n\ge1\), there is an absolute \(C\) such that
\[
 |\langle u_{C_{\mathcal F}},h\rangle|
       \le (C BN)^{C N} Q(u)^{1/2}|h|_{C' N}.                     \tag{8}
\]
Here and below the order in a test norm is rounded up, \(C'\) is an absolute constant, and \(C_0\) in (3) is taken sufficiently large. The proof keeps only derivatives at the actual configuration. A direct comparison of conditional densities on four links would have introduced an exponential in \(\beta\).

#### 6.1 Recovering a polynomial from derivatives at one point

Use a dummy variable \(Y_i\) on the same sphere. There is a linear operation \(E_i^n\) which uses frame derivatives through order \(6n\) at \(X_i\), has output in \(\mathcal P_n(Y_i)\), and returns \(f(Y_i)\) exactly on \(\mathcal P_n(X_i)\). Here is a construction with bounds. Write \(Y_i=\exp(t_1\mathbf i)\exp(t_2\mathbf j)\exp(t_3\mathbf i)X_i\). These products cover the sphere, since the two complex coordinates of the product before \(X_i\) have moduli \(|\cos t_2|,|\sin t_2|\) and phases \(t_1+t_3,t_1-t_3\). Fix a measurable angle choice for the product. A polynomial of degree \(\le n\) gives a trigonometric polynomial of frequencies \(-n,\ldots,n\) in each of the three parameters. In one parameter extract the coefficient of frequency \(l\) by applying
\[
             \prod_{j=-n,\ j\ne l}^n
                     \frac{(1/\mathrm i)\partial_t-j}{l-j}
\]
at zero. The derivatives at zero of the ordered flows are ordered frame derivatives. Do this in all three parameters and evaluate at the chosen angles. Finally Haar-project the resulting function of \(Y_i\) onto \(\mathcal P_n\). Only the kernel is integrated in this construction. Its coefficients depend on \(X_i\) by right translation, since the angle choice was on \(Y_i X_i^{-1}\) and the projection commutes with translation. They are polynomials of degree at most \(n\) in \(X_i\). The coefficient sums before projection cost \((CN)^{CN}\) by the product formula. Projection has norm one, the number of output coordinates is polynomial in \(N\), and normalized harmonic basis entries and their order-\(k\) derivatives are bounded by \(C N^C(CN)^k\) from §5. Thus coefficients and their derivatives through any fixed multiple of \(N\) cost at most \(M\). This construction also works at \(n+1\).

We need a version that accepts a scalar \(g\) for which only the derivatives are known. Put \(\Delta_i=-\sum_a D_{ia}^2\) and
\[
        P(z)=1-\prod_{l=1}^n (1-z/\lambda_l),\qquad
        \mathcal R_i g=g(X)+E_i^n(P(\Delta_i)g)(Y_i)
                         -E_i^n(P(\Delta_i)g)(X_i).              \tag{9}
\]
Use the current values of the untouched coordinates in this formula. The value at \(Y_i=X_i\) always agrees. If \(D_{ia}g=b_a+e_a\) with \(b_a\in\mathcal P_n(X_i)\), then **every prescribed jet** through order \(O(N)\) in \(Y_i\) at \(X_i\) agrees with that of \(g\), up to local differential operators of order \(O(N)\) on the \(e_a\), at cost \(M\). To check this statement, \(P(\Delta_i)g\) is a polynomial of degree at most \(n\) modulo derivatives of the errors, since \(P(0)=0\) and \(\Delta_i g=-\sum_a D_{ia}(b_a+e_a)\). Hence \(E_i^n\) recovers its jets modulo such errors. Also \(D_{ic}g\) is a linear combination of the first derivatives of \(b_a+e_a\) by \([D_{ia},D_{ib}]=-2D_{ic}\) for cyclic axes. The derivatives of the \(b_a\) have zero Haar mean and degree at most \(n\). Since \(P(\Delta_i)\) is identity on those degrees and commutes with the frame derivatives, \(D_{ic}(I-P(\Delta_i))g\) is made of derivatives of the errors. This proves the assertion, including the constant adjustment in (9). All error identities here are identities of differential operators on the errors, since the referenced polynomial parts are reproduced exactly.

#### 6.2 The equations on one dummy square

For each \(p\in\mathcal F\) apply the product of the four \(\mathcal R_i\) to **all** coefficient rows, writing the result \(v_j(X;Y)\). Use a new \(Y\) on just this square. Within a factor, use the frame of (9) on its dummy variable. Operations on distinct variables commute. For \(j\ne i\),
\[
              D_{ia}u_{jb}=D_{jb}u_{ia}+(du)_{ia,jb}.             \tag{10}
\]
For \(j=i\) the derivative of \(u_i\) is already polynomial in \(X_i\). Thus (9) gives matching of every required jet on the four variables, modulo derivatives of the array \((du)_{ia,jb}\) with \(i\in p\). More explicitly telescope the four jet reconstruction operators minus the identity, leaving the error of one variable and at most three reconstructions in other variables applied to that error. Derivatives on distinct variables commute. The sum of orders is \(O(N)\). In squared norm summed over \(p,i,j\) the original errors have bounded multiplicity because each \(i\) belongs to six squares. The value \(v_j(X;X_p)=u_j(X)\) is exact. An exterior derivative \(D_{jb}\), \(j\notin p\), commutes with this reconstruction.

For precision in the following calculation, write \(\simeq\) between coefficient arrays when their difference, tested and summed over all squares and indicated indices against \(h\), costs at most \(M\sqrt{Q(u)}|h|_{r}\) with \(r=O(N)\). These pairings use the actual law in \(X\) and the orthonormal Haar coefficient basis on the dummy square. Every use below before the descending induction involves only a fixed number of operations of order \(O(N)\). During the induction each step will instead cost a polynomial and **two** derivatives. Derivatives on the original errors in the preceding paragraph meet this convention by §3. Even if an index \(j\) is exterior and unrestricted, no multiplicity in \(j\) is introduced when testing (10), since it is part of the two-form array.

Let \(d_Y,\delta_Y^0\) be the ordinary Haar differential and codifferential on the four dummy links. Write \(S^\circ\) for the sum in \(S\) over plaquettes not touching any link of \(p\), and \(S^{\rm loc}=S-S^\circ\), replacing \(X_p\) by \(Y\) in this last function. Write \(\delta_{\rm out}^{\circ}=\sum_{j\notin p,a}(-D_{ja}+D_{ja}S^\circ)\) acting on the corresponding vector entries. It differs from weighted exterior divergence only on a bounded neighbourhood. Here "out" means links outside the four-link list. The reconstructed equations are
\[
 \begin{aligned}
    d_Y v_p &\simeq 0,\\
    d_Y v_{jb}-D_{jb}v_p &\simeq 0 &&(j\notin p),\\
 \operatorname{proj}_{\ne\mathbf0}\big[
       \delta_Y^0 v_p+\delta_{\rm out}^{\circ} v_{\rm out}
        +\sum_j D_j S^{\rm loc}\cdot v_j\big]&\simeq0 .             \tag{11}
 \end{aligned}
\]
In the drift on the square the derivatives are in \(Y\). In the first two lines \(v_p\) denotes the four rows, with the frame brackets retained in \(d_Y\).

Here is the justification that projecting these equations has no hidden large exterior term. The first two left sides are polynomials in each \(Y_i\) through degree \(n\), the last through \(n+1\). Apply the product of \(E_i^{n+1}\) at \(Y=X_p\) to reproduce them. Replace the jets there by the original jets from (9)–(10). This gives the same operations on \(du\) or \(\delta u\) and the following errors. In the local terms, all coefficients and derivatives are on a bounded list with the bounds of §3. In \(\delta_{\rm out}^{\circ}\) the reconstruction commutes with exterior derivatives and \(S^\circ\). The exterior divergence on the jet errors moves to the test as a full exterior gradient and a bounded-list drift difference, exactly the last estimate of §3. The first two lines use only entries of \(du\) touching the square. For \(\delta u\) the product of the four \(E_i^{n+1}\) followed by removal of the dummy constant has **no derivative-free term**, since it reproduces constants. Use the single divergence estimate of §3 on the remaining terms. Finally the coefficient and test costs are at most \(M\) in total. Indeed the interpolation formulas, the polynomial in \(\Delta_i\), and all product expansions use at most \(O(N)\) derivatives on bounded lists and at most \((C N)^{C N}\) summands of size at most \((C BN)^{C N}\) including the derivative costs in (3). This proves (11).

#### 6.3 Eliminate the highest degrees

Let \(f=f(X;Y)\) have zero dummy mean and be the scalar potential of the Haar gradient projection of \(v_p\), explicitly
\[
          f=(\delta_Y^0 d_Y)^{-1}\delta_Y^0 v_p .
\]
The inverse omits constants. This preserves the four separate degree bounds because frame derivatives commute with their Casimirs. Then
\[
 v_p\simeq d_Y f,\qquad
       \operatorname{proj}_{\ne\mathbf0}v_{jb}\simeq D_{jb} f
                                                   \quad(j\notin p).      \tag{12}
\]
For the first identity the complementary part is coclosed and has norm bounded by the norm of its curl divided by \(\sqrt2\) by (1) at zero drift. Thus it is a fixed linear map of the curl with this norm on its range, extended by zero on the orthogonal complement. For the second apply the potential map to the second line of (11), using commutation with the exterior derivative in \(X_j\). Its norm is at most \(1/\sqrt3\) by the scalar Haar eigenvalues. These are maps on the dummy variables only.

Project the last line of (11) onto \(\mathbf d+\mathbf1\), \(1\le m=\sum_i d_i\le4n,\ d_i\le n\). Insert (12). The undetermined constant of \(v_{\rm out}\) drops out. Indeed apart from the face \(p\), each term of \(S^{\rm loc}\) touches only one edge of \(p\), so the output from that constant has total degree at most one. The codifferential and exterior divergence preserve the degrees. Their action on the retained potential is a Haar eigenvalue or an exterior scalar Laplacian with the local drift adjustment from §3. Every other face can raise the total by at most one. The drift of \(p\) acts on the four inside rows only and raises the total by four only by increasing each degree by one. By (7), writing \(f_{\mathbf d}\) for the coefficient block, this gives the triangular system
\[
       \beta m R_{\mathbf d} f_{\mathbf d}
             +\sum_{|\mathbf e|>m} A_{\mathbf d\mathbf e} f_{\mathbf e}
                          \simeq 0 .                              \tag{13}
\]
In particular the top coefficient has a genuine nonzero factor even for a square whose sampled holonomy is the identity. We have separated the polynomial identities by local derivatives. No assertion has been made that the weight was constant when taking them.

To check all costs in the descent, each \(A\) or its adjoint on tests costs at most \((C BN)^C\) from order \(r+2\) to \(r\). The unbounded list in \(\delta_{\rm out}^{\circ}D_{\rm out}\) is handled by the second bullet of §3. All remaining terms involve bounded lists with polynomial coefficient norms, frame derivatives on the dummy space of norm at most \(C N\), and polynomially many degree indices. A divergence on the error of (12) costs one test gradient as in (11). The inverse of \(\beta m R_{\mathbf d}\) on its image, extended by the orthogonal projection, also costs at most \((C BN)^C\) by §5. Descend at most \(4n\) times, substituting only higher totals. After transposition this adds at most \(8n\) test derivatives and a factor at most \((C BN)^{C N}\), including all branches since the number of choices per level is polynomial. It follows that \(f\simeq0\) on all nonconstant indices. By (12) the inside rows vanish in the same tested sense. Evaluation at \(Y=X_p\) uses only polynomially many harmonic entries of the bounded derivative sizes of §6.1. Select one face for each covered link. Testing the evaluated inside rows yields (8), as asserted.

The derivation first applies to smooth forms. For a fixed volume the product Haar harmonic truncations converge in the first derivative norm, by the diagonal Haar Laplacian and equivalence of fixed-volume densities. They preserve every own-variable cutoff in the stated frame. Thus (8) passes to the form domain. No fixed-volume equivalence constant occurs in the estimate itself.


### 7. Charging the actual returns

Fix spatial coordinates \(1,2,3\) and time \(0\), of even period. Put in group \(Y\) **all** links of directions 1 and 2, and the links of direction 3 on odd time slices. Group \(X\) contains the other links, including time. These group names denote component sets only. Both groups miss a direction. Every \(Y\) link belongs to a square entirely in \(Y\), using a 12 or 13 plane. Let \(A,H_Y=D\) denote respectively the \(X,Y\) diagonal compressions of \(H\), so that \(A=H_X\), and let \(K=H_{YX}\). Define the closed subspace \(\mathcal Y_n\) in the form domain of \(D\) by the own-variable cutoff of §6 on the rows of \(Y\). It is closed since (5) controls the coefficient norm and finite-volume weighted norms are equivalent to Haar. Let
\[
 T=-D^{-1/2}K A^{-1/2},\qquad
 P_n=\operatorname{proj}_{D^{1/2}\mathcal Y_n},\qquad
 U_n=T^*P_nT,\quad V_n=T^*(I-P_n)T,\quad R=U_n+V_n=T^*T .
\]
Thus \(P_n\) is orthogonal in the **energy** of the intervening solve. In particular \(D^{-1/2}P_n D^{-1/2}\) solves the original variational equation on the constrained rows. The complementary inverse is positive. Both parts together are exactly the original \(D^{-1}\). The separation is intrinsic once the frame and spin cutoff are fixed. The cutoff in a \(U_n\) return permits unbounded representation degree on every variable other than the row's own link. There is no projection at all on \(X\) and no restriction on how many sites are used within an inverse.

**PROVED, uniform price.** For every \(\beta>0\) and \(n\ge1\), with an absolute \(C\) sufficiently large, set
\[
                 g_n=(C B(n+1))^{-C(n+1)} .
\]
Then
\[
             0\le U_n\le(1-g_n)I,\qquad
            U_n+V_n\le I .                                      \tag{14}
\]
For \(X\)-supported centered unit marks \(F,G\), put \(s_F=A^{-1/2}dF\), and similarly for \(G\). Write
\[
 b_{l,j}=[z^j]\langle s_F,(U_n+z V_n)^l s_G\rangle.
\]
This coefficient includes all orders of \(j\) complementary visits in \(l\) returns, i.e. \(2l\) crossings. Then
\[
 \begin{split}
 \operatorname{Cov}(F,G)&=\sum_{l\ge0}\sum_{j=0}^l b_{l,j},\\
 \sum_{l\ge k}\ \sum_{0\le j\le g_n l/4}|b_{l,j}|
             &\le C g_n^{-2}\exp(-g_n k/4).
 \end{split}                                                      \tag{15}
\]
In particular this charges arbitrarily long return sequences, including some visits to the full complement. The full law and every mixed matrix entry remain the Wilson ones.

**Proof.** First, for \(u=x+y\), \(y\in\mathcal Y_n\), one has
\[
                       Q(u)\ge g_n(\|x\|^2+\|y\|^2)               \tag{16}
\]
after adjusting the absolute constant. Normalize the norm on the right to one. Since both diagonal blocks are at least \(cB^{-C}I\) by (5), and the mixed term costs at most \(C B\|y\|\), either \(Q(u)\ge c' B^{-C}\) or \(\|y\|\ge c' B^{-C'}\). In the second case assume \(Q(u)\le1\). By (1), \(\|D_{\rm frame} y\|^2\le C B\). Hence a scalar band \(L\le C_2 B^{C_3}\) captures at least half the squared norm of \(y\), for absolute constants. Test (8) by that projection of \(y\). The band induction in §3 with \(C_1 B\) replaced by \(C_2 B^{C_3}\) bounds each test derivative of order \(r=O(n+1)\) by \((C B N)^{C(r+1)}\|y\|\), directly by induction with a sufficiently large polynomial majorant to the power \(r\). This gives (16).

The diagonal energy \(\langle x,A x\rangle+\langle y,D y\rangle\) is at most \(Q(u)+C B\|u\|^2\). Thus (16) gives the same lower bound relative to the diagonal energy, with a changed \(C\) in \(g_n\). Normalize each of the two diagonal energies to one and choose the relative phase to make the mixed term negative. This gives \(\|P_n T\|\le1-g_n\), which implies (14). Without any constraint the same argument with nonnegativity gives \(\|T\|\le1\). At fixed volume the inequality is strict by the positive bottom of \(H\) and the boundedness of \(K\).

Eliminating the \(Y\) equation in (2) gives the inverse of \(A-K^*D^{-1}K\) on \(X\). Hence the covariance is \(\langle s_F,(I-R)^{-1}s_G\rangle\) and \(\|s_F\|,\|s_G\|\le1\), by testing on the diagonal. This proves the series identity with summation by \(l\). For \(|z|=1/2\), Cauchy–Schwarz on the two stacked square roots of the positive summands gives
\[
 \|U_n+z V_n\|\le\|U_n+\tfrac12 V_n\|
        \le1-\tfrac12 g_n.
\]
Cauchy's formula bounds \(|b_{l,j}|\) by \(2^j e^{-g_n l/2}\), which is at most \(e^{-g_n l/4}\) in the indicated range. Sum first over at most \(l+1\) choices and then over lengths, using the sharper exponent \((1/2-(\log2)/4)g_n l\) to absorb the length factor. This proves (15), also for \(L^2\) marks by approximation on just their supporting links. A return counted in the first part uses the original two mixed Hessians and the constrained variational inverse. Individual paths inside this inverse have not been assigned probabilities.

**PROVED, a size-dependent version.** If \(B=O(\log k)\), one can take \(n=\lfloor c_1\log k/\log\log k\rfloor\) for a sufficiently small absolute \(c_1>0\) and all sufficiently large \(k\). Indeed \(g_n\ge k^{-1/4}\) then, by taking logarithms. Thus the part with \(l\ge k\) and \(j\le k^{-1/4}l/4\) has absolute grouped sum at most \(C\sqrt k\exp(-k^{3/4}/4)\). In particular a fixed finite on-link representation truncation at the visits does not model arbitrarily long transmission in this expansion.


#### 7.1 Exponential distance bound on the same part

**PROVED.** For supporting planes separated by time distance \(d\), \(\beta\ge1\), the second line of (15) admits the stronger bound
\[
           Cg_n^{-2}\exp[-c g_n(k+d/\beta^2)].                   \tag{17}
\]
There is no lower cutoff on the number of visits. In fact use a component weight \(W=e^{\theta\phi}\) where \(\phi\) is time distance from the source plane truncated at \(d\). It preserves \(\mathcal Y_n\) in both directions. Conjugation changes each of \(A,D,K,K^*\) by bounded entries of norm sum at most \(C\beta|\theta|\) for \(|\theta|\le1\), by §2, since the base times of neighbours differ by at most one. In the \(A,D\) form metrics, (5) makes this at most \(C\beta^2|\theta|\). This holds on restriction to \(\mathcal Y_n\) as well.

For detail, write \(J=D^{-1}\) and \(J_c=D^{-1/2}P_n D^{-1/2}\). For either choice, \(D^{1/2}W J_{(*)} W^{-1}D^{1/2}\) differs from \(I\) or \(P_n\), respectively, by at most \(C\beta^2|\theta|\). Indeed change variables by \(W\) on the solution and \(W^{-1}\) on the test of the variational equation. On the corresponding energy subspace one now inverts the identity plus a perturbation of that size, using the convergent geometric series. The same holds for \(A^{-1}\) with \(A\). The unweighted mixed blocks after normalization have norm at most one. In the product
\[
    A^{-1}\big[K^*((1-z)J_c+zJ)K A^{-1}\big]^l
\]
insert the weights between factors and use \(A^{1/2}\) on the two outside ends. The normalized single repeated factor differs from \(U_n+zV_n\) in norm by \(C\beta^2|\theta|\) on \(|z|=1/2\), by the preceding bounds and the product rule for differences. The outside inverse costs at most two. Choose \(\theta=c g_n/\beta^2\) with \(c\) small. Each repeated factor now costs at most \(1-7g_n/16\). Pairing costs \(\|s_F\|\|s_G\|e^{-\theta d}\), since \(W\) is constant on each mark. Coefficient extraction and summation as in (15) prove (17).

Even prescribing a sparse subsequence of returns works in (15). For any prescribed \(m\) positions among \(l\) use \(R\) at all other positions. The coefficient with \(j\le g_n m/4\) costs at most \(2^j e^{-g_n m/2}\), by the same norm product. This statement is for the indicated sum at fixed length and positions. It does not allow a union bound over all choices of positions.

#### 7.2 A free neutral signal with genuinely many paid-type visits

**PROVED.** Take a torus of side \(s\) divisible by eight. In the noncompact Maxwell law choose a normalized real spatial wave proportional to \(\cos(2\pi x_1/s)\) in polarization 3. Its coordinate at time \(t\) is \(Z_t\). It is gauge invariant by summing the direction-3 difference around the period. Use the centered unit mark
\[
        F_t=\big(Z_t^2/\mathbb E Z_t^2-1\big)/\sqrt2 .
\]
With three independent free colours use the sum of these marks divided by \(\sqrt3\), a colour singlet. Adding a divergence square to the curl square and a positive penalty on the harmonic constants gives an ordinary Gaussian on all links. The sum of the two squares has precision \(\beta\) times the componentwise lattice Laplacian, by expansion and commutation of differences. The chosen transverse, spatially nonconstant sector sees neither added term, also after separating odd and even times. Its time precision is
\[
           \beta(\Delta_t+\omega^2),\qquad
           \omega^2=4\sin^2(\pi/s).
\]
Here \(\Delta_t=2-\text{shift}-\text{inverse shift}\). Solving the homogeneous difference equation away from zero and normalizing the column at zero gives
\[
  \rho(r)=\frac{e^{-\alpha r}+e^{-\alpha(s-r)}}{1+e^{-\alpha s}},
    \qquad \cosh\alpha=1+\omega^2/2 .
\]
Thus \(\operatorname{Cov}(F_0,F_{s/4})=\rho(s/4)^2\) has positive limit since \(s\alpha\to2\pi\). The square identity follows by writing a correlated Gaussian as its linear regression plus independent noise. Cross-colour terms vanish.

For this free comparison use degree \(\le n\) polynomials of the row's own vector potential in the constant tangent frame. On coefficient functions linear in the \(Z\)'s, the scalar diffusion acts by their precision matrix. The one-form operator is that scalar diffusion plus the precision on rows, by differentiation of the Gaussian drift. The row wave and linear coefficient sector is reducing under both diagonal blocks and the mixed steps. In particular **every intervening \(Y\) solve is already admissible for \(n=1\)**. Hence every coefficient with \(j>0\) vanishes on these marks. On the coefficient Fourier frequency \(q\) the two diagonal blocks on the row wave are \(\beta(2+\omega^2+b_q)\) times the identity, \(b_q=\omega^2+4\sin^2(\pi q/s)\). The mixed steps are minus \(\beta\) times the two time shifts. The return \(R\) on even planes is therefore
\[
       \frac{2I+\text{shift by 2}+\text{shift by }-2}
                          {(2+\omega^2+b_q)^2}.
\]
The initial \(s_{F_t}\) has squared norm at most \(1/(\beta\mathbb E Z_t^2)\le C/s\), since differentiation gives squared norm \(2/\mathbb E Z_t^2\) and the constant time mode alone gives variance \(1/(\beta s\omega^2)\). For \(0\le l\le s^2\) every entry of the \(l\)-th power between even layers is bounded by \(C/\sqrt{l+1}\). Indeed the discrete Fourier bound is the average over \(s/2\) frequencies of \(|\cos(2\pi j/s)|^{2l}\), at most \(C(1/s+1/\sqrt{l+1})\) by the Gaussian bound in distance to \(\pi\mathbb Z\) and integral comparison. This gives
\[
       \sum_{l<\eta s^2}|b_{l,0}|\le C\sqrt\eta+C/s
                         \quad(0<\eta\le1).
\]
Consequently for a sufficiently small fixed \(\eta>0\) the signed sum with \(l\ge\eta s^2,\ j=0\) stays bounded below. This is precisely a part of the expansion charged exponentially by (15) on the Wilson law. It uses many genuine crossings in both models. For three colours the calculation is unchanged by orthogonality. This test compares the same rule on rows of the respective fields. It does not identify the gauge potential polynomial with a specified continuum Wilson composite.


### 8. Through the middle, with all exterior returns included

**PROVED.** The argument below has two applications. For the original space/time split of the question it removes the exterior count cutoff of row 2756 (287) after summing the exterior. For the split of §7 it counts just the complementary part of the intervening inverse in a middle region. In the second application one can keep arbitrarily many finite-degree returns as well.

Let the source and receiving marks use group \(X\) on two time planes, both intervening arcs of length at least \(d\). Let \(I\) be the union of the middle halves of the two arcs rounded to layers. Use either restriction below on group \(Y\), with **no** restrictions outside \(I\).

1. \(Y\) consists of time links, \(X\) of space links. Set the \(Y\) rows based in \(I\) to zero.
2. Use §7's partition. Require the \(Y\) rows based in \(I\) to satisfy the own-variable cutoff \(n\).

Let \(J_c\) be the intervening inverse with this restriction, \(J=D^{-1}\) the full one. Define \(a_l\) by
\[
  f(z)=\langle dF,[A-K^*(J_c+z(J-J_c))K]^{-1}dG\rangle
                    =\sum_{l\ge0}a_l z^l .                       \tag{18}
\]
In case 1 the time compression does not mix different base times, since any two time links of a common square have equal base time. Thus \(l\) counts exactly \(2l\) original middle crossings in pairs. In case 2 a complementary visit is the positive inverse difference for the stated local condition. It need not be a projection on position in the site basis, since \(D\) itself can move the row. In both cases (18) includes orders, signs and the whole sum over other visits.

For unit marks and \(\beta\ge1\), the series sums at one to the covariance. There are absolute constants such that
\[
 \begin{split}
 |a_l|&\le {C\over l+1}
             e^{-c\min(x,x^2/(l+1))},\\
 \sum_{l<L}|a_l|&\le C e^{-c\min(x,x^2/L)},\qquad L\ge1,\\
 x&=d/\beta\quad\text{in case 1},\\
 x&=d\,(C B(n+1))^{-C(n+1)}\quad\text{in case 2}.
 \end{split}                                                     \tag{19}
\]
There is no logarithmic factor in the switch scale. In case 1 this is an absolute bound **after** the entire sum over exterior counts for each interior count. It does not assert absolute summability in the two separate indices.

#### 8.1 Controlling the interior of a restricted form

Let \(\Omega\) be the middle quarters of the two arcs. For a form \(u\) obeying the corresponding restriction,
\[
                     Q(u)\ge\mu\|1_\Omega u\|^2,\qquad
  \mu=c/\beta\ \text{or}\ (C BN)^{-C N} .                        \tag{20}
\]
We can take \(d\) larger than a fixed constant in case 1 and larger than \(C N\) in case 2. In case 1 every spatial link sufficiently inside has a witness consisting of the two time sides, and the time rows there already vanish. Use (6), including the zero rows in the set on which the weak bound holds.

For case 2 apply (8) to spatial 12 and 13 squares fully contained in the constrained group on these layers. This controls all \(Y\) rows in \(I\) in the tested sense of (8). To obtain the \(X\) rows use the two opposite links in direction 1 on a witnessing face at least two layers inside. Here is the extension of (4) when the two rows are controlled weakly. Subtract their contributions from \(u(\nabla X_1\cdots X_s S)\), which are bounded local multipliers on those rows. In the expanded commutator, the innermost Lie derivative now has the additional term \(d(u(X_b))\). Remaining Lie derivatives commute with \(d\), so the additional terms have the form
\[
            D_{b_1}\cdots D_{b_i}\,L\,D_{b'_1}\cdots D_{b'_j}
                             u(X_b),\qquad i+j+1=s\le3 .
\]
The \(X_b\) are frame fields on the two known links, or their right-invariant versions with bounded local frame coefficients. Moving these operators to the tests costs at most a fixed polynomial in \(B N\) and four further derivatives by §3. The square reconstruction of §4 has bounded coefficients with derivatives through order \(O(N)\) costing at most \(M\). For the last fact use the Gram inverse formula and differentiate \(G^{-1}G=I\) recursively, giving bounds \(C^{r+1}r!\) from its uniform lower bound and the polynomial entries. All incidences are bounded. We now have
\[
            |\langle u_J,h\rangle|\le M\sqrt Q\, |h|_r
\]
on all rows \(J\) at least two layers inside \(I\), \(r\le C' N\).

Here is the gain of one order per layer for this larger \(r\), with no iteration of a factorial loss. Set \(W_0=(Z^2+L)^{-1}\) on scalar coefficients with \(Z=C_0 B N^2\) as in §3. For \(1\le s\le r\),
\[
                  |W_0 h|_{s+1}\le C Z^{-2}|h|_{s-1}.            \tag{21}
\]
In fact let \(w=W_0h\) and commute the equation with \(J_j\), \(j\le s-1\). The commutator after scaling by \(Z^{-j}\) costs at most \(CBj(1+C/Z)^j|w|_{s-1}\) by §3. Applying the norm bound \(Z^{-2}\) absorbs it for large \(C_0\), proving the estimate through \(s-1\). The commuted equation then bounds \(Z^{-j}\|L J_j w\|\) by \(C|h|_{s-1}\). Pair with \(J_j w\) to gain one derivative and use the second derivative inequality in §4 to gain two. This proves (21).

Test \((Z^2+L)u=Hu+(Z^2-V)u-A_{\rm frame} D_{\rm frame}u\) on rows one layer farther inside with \(W_0 h\), where \(V,A_{\rm frame}\) are as in §4. The \(Hu\) term costs \(\sqrt Q\) times the first derivative and \(\sqrt B\) times the norm of the test, by (1). The other terms move to tests of order \(s\) against the known rows and cost \(C Z^2 |W_0h|_{s+1}\) by §3. Thus a tested bound of order \(s\) becomes one of order \(s-1\), at a factor at most \(C\) after (21), enlarging the old bound to include \(\sqrt Q\). All known rows needed are at most one layer away. At most \(C'N\) steps reach order zero and prove (20).

#### 8.2 Summing before using a real weight

At fixed volume \(S_c=A-K^*J_c K\) is positive, and \(0\le K^*(J-J_c)K<S_c\) in relative norm. Indeed \(J_c\) is the variational inverse on a closed subspace, \(J-J_c\ge0\), and the full Schur complement dominates a fixed-volume positive multiple of \(A\) by the strict bound in §7. Thus the Taylor expansion in (18) converges at one. Each coefficient is a positive semidefinite kernel on marks by inserting powers of \(S_c^{-1/2}K^*(J-J_c)K S_c^{-1/2}\). Its diagonal sum is one on unit centered marks by (2), so \(\sum_l|a_l|\le1\). Equivalently, with spectral variable \(0\le\lambda<1\), \(f(1-t)\) is a pairing between vectors of norm at most one with multiplier
\[
                         {1-\lambda\over 1-\lambda+t\lambda}.
\]
Consequently it is analytic and bounded by \(1/\cos(\gamma/2)\) in \(|\arg t|\le\gamma<\pi\), away from \(t=0\). The formula also verifies the summation interpretation. Expanding first in total length at \(|z|<1\) converges uniformly there since
\(\|T^*(P+z(I-P))T\|\le\|T\|^2<1\) at fixed volume for the corresponding energy projection \(P\).

For real \(0<t<1\), realize \(f(1-t)\) by coupling the same \(x\) to two independent *rows of unknowns* \(y_c,y\) on the **same field**, with energy
\[
      E=t Q(x+y_c)+(1-t) Q(x+y).
\]
Use a restricted \(y_c\) and arbitrary \(y\). Eliminating the two unknowns gives exactly (18). With \(u_c=x+y_c\), \(u=x+y\), (20) controls \(t\mu\|1_\Omega u_c\|^2\) by \(E\). Also
\[
       t(1-t)Q(y-y_c)\le E
\]
by the squared-norm variance identity in \(Q\). Since \(D\ge c/\beta\) in both cases and \(\mu\le c/\beta\) after decreasing it, the triangle inequality gives
\[
 t\mu\left[t\|1_\Omega u_c\|^2+
             (1-t)\|1_\Omega u\|^2\right]\le C E .                \tag{22}
\]
There is no term depending on the size or energy of exterior coefficients beyond \(E\).

Use a real weight on rows equal to \(e^{\theta\phi}\), \(\phi=0\) at the source and \(\phi\ge c d\) at the receiver. Take equal-height ramps in the middle quarters, with increments at most one and all changed edges internal to \(\Omega\). Small lattice distances can be absorbed in \(C\). This weight preserves each constraint. In the conjugated form the real part changes only off the diagonal. Opposite ordered entries pair to give a factor \(\cosh(\theta(\phi_i-\phi_j))-1\) in the Hermitian part. By §2 the error costs at most \(C\beta\theta^2\) times the bracket in (22) for \(|\theta|\le1\). Choose \(\theta=c'\sqrt{t\mu/\beta}\). At least half of \(E\) persists. Both marks pair with \(x\) alone and their test functionals cost at most \(\sqrt E\) by adjunction on each summand. Test the weighted solution against itself, then at the receiver. It follows that
\[
                         |f(1-t)|\le C e^{-c x\sqrt t},\qquad 0<t<1, \tag{23}
\]
with \(x\) as in (19), reducing the scale there if necessary. This proof uses no contour estimates on nonlocal weighted square roots.

#### 8.3 Taking the coefficients

For clarity here is an analytic passage from the real bound. It gives (23) with \(\sqrt{|t|}\) for \(0<|t|\le5,\ |\arg t|\le3\pi/4\). Set \(t=r e^{w}\) with \(r=|t|\). Work in the fixed rectangle \(-6<\operatorname{Re}w<1,\ 0<\operatorname{Im}w<7\pi/8\). The log modulus after division by the sector bound is at most zero, and on the bottom interval \([-5,-4]\) it is at most \(C-c x\sqrt r\) by (23). The harmonic extension with data a nonnegative continuous tent supported in that interval, of height one, zero on all other edges, is strictly positive in the interior. For example it is given by the sine series of the tent in the horizontal coordinate multiplied mode by mode by \(\sinh(j\pi(7\pi/8-y)/7)/\sinh(j\pi(7\pi/8)/7)\). The coefficients are \(O(j^{-2})\), so the series extends continuously to the boundary, and the maximum principle gives positivity. It has a positive minimum along the vertical segment at horizontal zero from height \(1/10\) through \(3\pi/4\). Comparison of log moduli gives the desired estimate there, with trivial constants when \(x\sqrt r\) is bounded. For heights below \(1/10\), use both reflected rectangles and the circles of radius \(1/4\) about these points. A fixed positive fraction of each circle lies in the interior parts of the rectangles at heights in absolute value at least \(1/10\), with horizontal coordinate in \([-1/4,1/4]\). The same tent bound holds there by compactness. Apply the submean inequality to the log modulus, using the sector bound elsewhere. Reflection deals with negative angles.

With \(0<a\le1/4\) take the sides \(z=1-a+y\pm \mathrm i y,\ 0\le y\le2\), joined horizontally at heights \(\pm2\) to the vertical segment at \(-2\). This encloses zero within the analytic region. On the sides \(t=1-z\) has modulus at least \(c(a+y)\), the angle condition holds, and \(\log|z|\ge c y-Ca\). On the other edges \(|z|\ge2\), \(|1-z|\le5\), with angle and lower modulus uniformly good. Thus for \(q=l+1\), Cauchy's formula gives
\[
              |a_l|\le C q^{-1} e^{Cqa-c x\sqrt a}
                              +C 2^{-q}e^{-c x}.
\]
Take \(\sqrt a=\epsilon\min(1,x/q)\) for a sufficiently small fixed \(\epsilon\). This proves the first bound of (19). To sum it, the indices \(q\le x\) cost \(C(1+\log(2+x))e^{-cx}\). For \(x<q\le L\le x^2\) take dyadic intervals with upper ends \(2^{-j}L\). The sum is bounded by \(C\sum_{j\ge0}e^{-c2^j x^2/L}\). For \(L>x^2\), or for \(x<1\), use the diagonal-sum bound. If the arcs were too short for (20), \(x\) is bounded and the same coefficient contour with only the sector bound gives \(C/q\). This completes (19).

**Control.** In case 2 the free marks in §7.2 give \(a_0=\rho(s/4)^2\) since all intervening solves are admissible even at degree one. In case 1 they give this same \(a_0\) because the transverse sector has no time row. Thus the first conclusion is a test with many real crossings, the second a test with none. In (19) the first unpaid part in case 2 now consists of many complementary visits in the middle, even after the entire exterior and all permitted degree visits have been included.


### 9. Leaving infinitely many spins open

**PROVED, a second price theorem.** Fix \(\beta>0\) and just **one** coordinate direction \(a\). At each link in that direction remove only degrees \(1,2\) in the row's own variable. Allow the constant and **all** degrees \(3,4,\ldots\), and impose nothing at all on any other row. Degrees here and their projections \(P_i^r\) use single-link Haar, and act on frame coefficients, with the other variables fixed. For all sufficiently large shortest periods,
\[
 \boxed{\qquad
 \|u\|^2\le C_\beta\left(Q(u)+
         \sum_{i\parallel a}\big(\|P_i^1 u_i\|^2+\|P_i^2 u_i\|^2\big)\right).
 \qquad}                                                         \tag{24}
\]
In particular the constant is independent of the box size on cubes of **every** period at least four, by including finitely many small cubes using the positive bottom of \(H\). The proof gives no useful rate in \(\beta\). The argument differs from a high-frequency tail estimate. No large input spin threshold is used here.

Apply (24) with \(a=1\) to §7, or with \(a=0\) to the original split. In each case take \(\mathcal Y_*\) to be the kernel of just the indicated two-degree tests in \(Y\). The proof of (14)–(15) now gives those estimates with this restriction and some \(g_*(\beta)>0\). This follows since the two Haar projections are bounded at each fixed \(\beta\) by conditional density comparison on one link, so the constraint is closed, and (24) supplies (16). The proof of (17) also applies at fixed coupling with a positive distance rate depending on \(\beta\). Indeed component weights preserve the constraint. For this theorem an uncharged long signal would have to keep returning to the part of the energy inverse removed by suppressing just these two spins. Escaping to arbitrarily large representation degrees while avoiding those two does not help.

#### 9.1 Finite projected identities

Work by contradiction with unit forms in boxes whose shortest periods tend to infinity and with the right-hand expression in parentheses in (24) tending to zero. Negation of a uniform bound for sufficiently large shortest periods gives such a sequence. Smooth approximation is allowed by the first derivative norm equivalence and boundedness of the single-link projections at fixed coupling. Write \(w=du\). The full first derivative array of \(u\) is bounded by (1).

We will use bounded patches, with bounds allowed to depend on the patch and on \(\beta\), before choosing a large **fixed** patch. A local statement will be summed in square over a target link \(e\), for any deterministic pattern of the stated type near \(e\). The pattern can vary with \(e\). Each indicated local index occurs at most a fixed patch-dependent number of times. The phrase *weakly small* below means that pairing the resulting array against all tests of norm \(|h|_r\le1\) tends to zero for some fixed finite \(r\). We can take \(Z\) fixed for this paragraph, increasing constants as needed. Errors with one free global index are measured in the same summed norm over it too. Every bounded local combination or fixed number of local derivatives preserves weak smallness, increasing \(r\) as necessary. The divergence estimates in §3 apply. Haar harmonic projections on a fixed local list are also allowed on either side of the pairing. To check this, remove from \(S\) the faces meeting the list. The removed density and its inverse and their derivatives through any fixed order have bounded size on a bounded neighbourhood. Under the remaining measure the Haar projections are orthogonal and commute with frame derivatives, by invariance of degree spaces. Their true adjoints are obtained by multiplying by that density before projection and its reciprocal after, so the same test bounds follow. No tensor comparison over the whole lattice is made.

Let \(A_0\) be any subset of the direction-\(a\) links in a patch at the target. Put
\[
             P_{A_0}=\prod_{i\in A_0}P_i^0,\qquad v=P_{A_0}u .
\]
The conclusion we need is
\[
       \sum_e\|P_{A_0(e)}u_e\|^2\longrightarrow0
       \quad\text{if each }e\text{ lies in the square closure of }A_0(e).
                                                                    \tag{25}
\]
The closure adds both remaining sides whenever two different sides of a square are present. We require the witnessing steps to stay within the fixed patch. Though the full \(v\) varies with the target, we will only sum local entries of \(v\), or arrays whose square summability is proved explicitly.

First \(v_i\) is small in norm for \(i\in A_0\). In one link the frame formula for \(w_{ib,ic}\) is \(D_{ib}u_{ic}-D_{ic}u_{ib}+2u_{id}\) on cyclic axes. Its Haar mean gives twice the corresponding mean of \(u_i\). The comparison on the patch and bounded incidence give the assertion. Also \(dv=P_{A_0}w\) since frame brackets are constant and Haar degree projections commute with frame derivatives.

For every seed \(i\in A_0\), every \(r=1,2\), the whole array \((P_i^r u_j)_j\) is **weakly small** when summed over targets. For \(j=i\) this is the hypothesis. For \(j\ne i\), apply \(P_i^r\) to (10) and recover \(P_i^r u_{jb}\) by applying \(-\sum_c D_{ic}\) to the corresponding derivative entries and dividing by \(\lambda_r\). For the curl errors this uses only a prescribed derivative on an array with bounded squared multiplicity. The other term differentiates \(P_i^r u_i\) over **all** \(j\). On a test this is one divergence with norm bounded by §3. This proves the assertion even though no smallness of derivatives of the suppressed entries was assumed. These bounds remain valid with further projections on the fixed list. We also use this elementary rule. If \(v_k\) is weakly small on a local row, then \((D_{kb}v_j)_j\) is weakly small by (10) and the same divergence argument, including the local same-row term.

For a witnessing face \(p\), let \(E=p\cap A_0\), and project the scalar divergence equation with
\[
            P_E'=\prod_{i\in E}P_i^1\ \prod_{i\in A_0\setminus E}P_i^0 .
\]
Each face contains at most two seeds. We claim the following precise projected equations, with \(\simeq\) in this section denoting equality modulo weakly small arrays.
\[
 \begin{array}{ll}
 E\ne\varnothing:
       &\displaystyle \sum_{q:\,q\cap A_0=E} v(\nabla h_q)\simeq 0 ,
       \\[2mm]
 E=\varnothing:
       &\displaystyle \mathcal D\,\delta^{\circ} v\simeq 0 .
 \end{array}                                                       \tag{26}
\]
In the second line \(\delta^{\circ}\) omits action faces meeting \(A_0\). Here \(\mathcal D\) is any prescribed positive-length word of local scalar frame derivatives, used below on the two known sides of \(p\).

To prove (26), decompose \(\delta\) into \(\delta^{\circ}\) and the finitely many removed drifts. The first commutes with \(P_E'\). When \(E\ne\varnothing\), \(P_E'u\) is weakly small as a whole vector by the preceding paragraph, so its divergence is weakly small by moving it to the test. The change of weight contributes only local multipliers. A removed drift is linear in each of its touched seed variables. To reach degree zero there from a touched seed requires incoming degree one. To reach degree one from a touched seed requires incoming degree zero or two. At an untouched seed the degree is unchanged. Since degrees one and two in any seed of every row are weakly small, the only surviving drift comes from \(q\cap A_0=E\) applied to the all-zero projection \(v\). The resulting function already has the prescribed degrees. This also shows that no removed drift survives for empty \(E\). Finally, for \(E\ne\varnothing\) write \(P_i^1=\lambda_1^{-1}\Delta_i P_i^1\) at any one seed in \(E\). The projection of \(\delta u\) then costs \(\|\delta u\|\) just once by commuting a derivative to the inside of the projection and collecting its adjoints as a single divergence as in §3. For empty \(E\), the derivative in \(\mathcal D\) serves the same purpose. Without this derivative one could not sum copies of the scalar over all targets. Division by the fixed \(\beta>0\) gives (26).

**Propagating two known sides.** Suppose two rows of \(v\) on a square are weakly small. When there are two seeds on the face use them as the two known sides. With one seed include it and choose another known side. For nonempty \(E\), differentiate the first equation of (26) by a word on both known links, using at least one derivative on each. Terms hitting \(v\) are weakly small by the elementary rule above. Only the common face survives because two distinct links of a square have only that face in common. For empty \(E\) use the nested commutator of §4 with \(\delta^\circ\). The fully left term is weakly small by (26). The others are weakly small by the same expansion as in §8.1, using \(dv\) contracted at a local link, the already small known rows and the exterior-adjusted scalar Laplacian. The drift changes are on a fixed list, so §3 applies. In both cases we obtain \(v(\nabla D_1\cdots D_s h_p)\simeq0\) for the desired mixed words. One may choose either invariant frame on the inputs, by linear combination, since all resulting nonempty words on each link are allowed.

Opposite inputs recover the other rows by the Gram calculation of §4. For adjacent inputs orient the square \(A B C^{-1}D\), with the two known inputs \(A,B\). Insert \(A\exp(ta)\) and \(\exp(sb)B\) using the pairs \((\mathbf i,\mathbf i),(\mathbf j,\mathbf k),(\mathbf k,\mathbf i),(\mathbf i,\mathbf j)\). Their products give a quaternion basis. With velocities \(xC,yD\) the derivative of the remaining product is \(C^{-1}(y-x)D\). Orthogonality therefore recovers the differences \(v(R_b)\), \(R_b=D_{Cb}-D_{Db}\), in the outward frames. These are weakly small. Now
\[
 v([R_b,R_c])=R_b v(R_c)-R_c v(R_b)-dv(R_b,R_c),
 \qquad [R_b,R_c]=-2(D_{Cd}+D_{Dd})
\]
for cyclic axes. This recovers the sums too. All coefficient changes are smooth on the bounded patch. Thus both new rows are weakly small. The induction has fixed finite length for a fixed patch.

The target array \(P_{A_0(e)}u_e\) has bounded first derivative norm by commutation and bounded comparison. Its weak smallness implies norm smallness. Project it onto a scalar band \(L\le M_0\). That projection has bounded test norm at any fixed order by §3 for fixed \(M_0\). The remaining squared mass is at most \(C_{\rm patch,\beta}/M_0\) by the first derivative bound. Let \(M_0\) increase **after** taking the sequence limit. This proves (25).

#### 9.2 Erasures with a fixed number of exceptions

**PROVED.** For any \(\epsilon>0\) and fixed integer \(K_0\), one can choose a fixed hypercube patch near each target, so that with probability at least \(1-\epsilon\), even conditionally on the field, the following holds. A random subset of direction-\(a\) links in the patch is available, and **deleting any \(K_0\) of them** still leaves the target in the square closure. Conditional on the auxiliary face labels, the available links are independent Haar and independent of all remaining links.

The coupling is elementary. For every face use the sum \(e^{\beta h_p}=e^{-\beta}+(e^{\beta h_p}-e^{-\beta})\) of nonnegative terms, with a binary label for the summand. Given the field, take the constant summand with probability \(e^{-\beta(1+h_p)}\) independently by uniform random numbers. A link is available if all six incident labels are constant. Conditional on the labels its variable drops out of the density. Given the field, the available set contains the one obtained by imposing the smaller independent thresholds \(e^{-2\beta}\) on the face uniforms. In this latter process availability has probability \(p_0=e^{-12\beta}\) and is independent on links with disjoint face lists.

Here is a proof that these very sparse seeds suffice. In a cube of side \(r\) where all internal direction-\(a\) links are available, closure fills the cube, since parallel pairs give every other internal edge, including those on the two end planes. Given a filled rectangular box, grow by one plane in any signed direction. For growth along \(a\), one available direction-\(a\) connector across the new layer suffices. Use the old plane's edges with that connector on adjacent squares to make all connectors and the translated plane's edges, by connectedness. For growth transverse to \(a\), one available direction-\(a\) edge in the new plane and its old parallel mate first give a connector. Continue as before. The possible seeds for each extension of boxes of minimum side \(m\) include at least \(c m^3\) with disjoint face lists by bounded incidence. The probability that at most \(K_0\) of those are available in the smaller process is at most \(C_{\beta,K_0}e^{-c_\beta m^3}\), by the binomial sum.

Pack \(J\) disjoint candidate cubes of side \(r\) on a line, with at least three layers between them and the first near the target. For the smaller process each cube is fully seeded with probability at least \(e^{-C_\beta r^4}\), independently across cubes. Take \(J=\lceil e^{2 C_\beta r^4}\rceil\) increasing the constant first if necessary. The probability of fewer than \(K_0+1\) successes tends to zero as \(r\to\infty\), by the binomial sum or the variance bound. From each successful cube prescribe cyclic growth in both signs of each coordinate until the target lies inside. For any given cube the probability of full seeding **and** a failed extension with at most \(K_0\) available candidates is at most its full-seeding probability times
\[
               \delta_r=C_{\beta,K_0}\sum_{m\ge r}e^{-c_\beta m^3}.
\]
Indeed conditioning on full seeding only fixes some independent uniform thresholds to success. The bound on failures cannot increase. There are at most eight extensions per minimum side. To avoid multiplying \(\delta_r\) by the huge number of cubes, let \(b\) be the expected number of fully seeded cubes. Independence gives probability at most \(4/b\) that fewer than \(b/2\) are seeded. The expected number seeded but failing a prescribed extension is at most \(b\delta_r\), so the probability this number exceeds \(b/4\) is at most \(4\delta_r\). Choose \(r\) large enough that \(b/4>K_0\) and the two probabilities sum to less than \(\epsilon\). At most \(K_0\) of the disjoint starting cubes can be spoiled, and a good growth schedule survives all those deletions. Everything is contained in a finite patch, however large. The event is increasing in availability, proving the conditional assertion for the actual labels. This proof requires no percolation theorem and no independence under a velocity-biased field law.

#### 9.3 Use of the derivative budget

With the labels fixed, take the available direction-\(a\) links \(S_e\) of each target's patch. Expand \(u_e\) orthogonally in the commuting Haar projections \(P_i^0,I-P_i^0\), \(i\in S_e\). A term with active set \(J\) uses \(I-P_i^0\) on \(J\) and \(P_i^0\) on the rest. The squared norm in terms with more than \(K_0\) active links, summed over targets and averaged over the labels, is at most
\[
           \frac{1}{3(K_0+1)}\sum_{e,i}\|D_i u_e\|^2
                                \le C_\beta/(K_0+1).               \tag{27}
\]
Indeed each active coordinate has conditional Haar gap three, and the sum of its energies counts that term once. All omitted energies are nonnegative. Failure of the robust closure event costs at most \(\epsilon\) in total squared norm by its conditional probability given the field. This uses the full squared row before expansion on the failed labels.

On success and \(|J|\le K_0\), \(A_0=S_e\setminus J\) has closure containing \(e\). The conditional squared norm of the term is bounded by that of \(P_{A_0}u_e\), by contraction on the remaining available links. For each fixed possibility for \(A_0,J\), drop the indicator of the corresponding labels in this last **nonnegative integral**, then average over labels. This gives the original Wilson norm of \(P_{A_0}u_e\). There are finitely many possibilities per patch, independent of the sequence. Summing over targets costs \(o(1)\) by (25), also for partial lists of targets by using zero tests on the others. Hence
\[
                        1\le C_\beta/(K_0+1)+\epsilon+o(1).
\]
Choose \(K_0\) large, then \(\epsilon<1/4\), then the finite patch, and only then the large-volume sequence limit. This contradiction proves (24). The argument uses a different conditional probability space to estimate the active count, and the original one to apply the projected identities. They are linked by the exact nonnegative expansion of the Wilson density.

For the §7 split the free square of §7.2 has no direction-1 row at any intervening solve. It therefore passes the inverse restriction in (24) at every one of its many returns. The Wilson estimate charges those returns even when the other two directions in \(Y\) have **no spin cutoff anywhere**. The two degrees tested here do not themselves exhaust the Wilson response.


### 10. Any two consecutive degrees, even on just one direction

**PROVED, stronger theorem at fixed coupling.** The preceding argument with random available links led to a sharper deterministic result. Fix a positive integer \(M_0\), a direction \(a\) and a compact coupling interval \(0<b_-\le\beta\le b_+<\infty\). There is \(C=C(M_0,b_-,b_+)\), independent of **all** periods at least four, such that
\[
 \boxed{\quad
 \|u\|^2\le C\left[Q(u)+\sum_{i\parallel a}
        \min_{1\le r\le M_0}
        \left(\|P_i^r u_i\|^2+\|P_i^{r+1}u_i\|^2\right)\right].
 \quad}                                                           \tag{28}
\]
The minimum is outside the field integral on each link. No upper limit is placed on spins present in the field or the row. In particular (28) includes (24) and dispenses with the patch size. Its proof uses a different route. A missing pair of degrees first cuts off **the entire tail** of a nearly harmonic form at that link. To deal with the low part, two opposite links suffice. The remaining two variables of a square have to be treated by a differential equation, since they are now completely unrestricted.

#### 10.1 Near-harmonic sequences and the cut at a single link

Argue by contradiction with unit \(u\), the bracket in (28) tending to zero, and choose a minimizing \(r_i\) for every indicated link. Along the sequence replace \(u\) by \(z=1_{[0,1]}(H)u\). The norm difference tends to zero and the sum of the chosen projection costs still tends to zero. Indeed the omitted squared norm is at most \(Q(u)\) and the projections have uniformly bounded norms by comparison on one link. We have
\[
 \|z\|\to1,\qquad Q(z)\to0,\qquad
 \|d\delta z\|\to0,\qquad \|J_s z\|\le C_s\quad(s=0,1,\ldots).      \tag{29}
\]
For the third assertion \(d\delta z,\delta d z\) are orthogonal and \(\|Hz\|^2\le Q(z)\). For the last one, in the pairing of \(J_s z\) with \(L J_s z\) use the commutator of §3 and \(L z=H z-A_{\rm frame}D_{\rm frame}z-Vz\) of §2. Taking the supremum \(A_s\) of derivative norms on the unit band gives
\(A_{s+1}^2\le C_s A_s(A_{s+1}+\sum_{j\le s}A_j)\), by the bounded coefficients, bounded row and column incidences and \(Hz\) in the unit band. Absorb the term linear in \(A_{s+1}\) and induct. At each differentiation of a local coefficient a free index has only boundedly many choices per matrix entry. This proves the uniform assertion at every **fixed** order.

We use one interpolation fact repeatedly. For arrays of scalar coefficients small in norm with uniform bounds on all fixed derivative arrays, every fixed derivative array tends to zero. For one derivative, pair with \(L\) and use the second-derivative divergence estimate of §3. Iterate on the derived arrays. This also applies to local Haar projections of arrays with bounded multiplicities, since they commute with every frame derivative and have bounded norm.

Fix \(s_i=r_i\) or \(r_i+1\). Then
\[
                  \sum_{i\parallel a}\sum_j\|P_i^{s_i}z_j\|^2\to0.  \tag{30}
\]
In fact \(P_i^{s_i}z_i\) and its full first derivative array are small by interpolation. Use (10) and the Haar gap on the positive degree in \(i\), with fixed one-link comparison. The errors use at most the full squared curl. Now put
\[
                       B_i=\sum_{l\ge r_i+1}P_i^l,\qquad
                       v^i=B_i z .
\]
These projections are bounded uniformly and commute with \(d\) on the frame coefficients. We have
\[
 \sum_i\|v^i\|^2\le C\|J_1 z\|^2,\qquad
                         \sum_i\|\delta v^i\|^2\to0.              \tag{31}
\]
For the first inequality use the one-link Haar gap. For the second, \(B_i\delta z\) costs \(C\|d\delta z\|\) in the summed norm by the same argument. The Haar codifferential commutes with \(B_i\). In the drift commutator only the faces incident on \(i\) matter, and multiplication by a linear function of \(X_i\) connects only successive degrees. The cut is **between** the small degrees. Thus the boundary inputs are \(r_i,r_i+1\) and (30) pays for the commutator, since the local multiplier norms and the number of neighbouring rows are bounded.

For each \(i\), solve on that one link for the zero-mean potential
\[
        g_i=\Delta_i^{-1}\delta_i^0 v^i_i ,
\]
where \(\delta_i^0\) is Haar divergence. Its squared norms sum to a bounded number by (31). We have
\[
                        \sum_i\|v^i-dg_i\|^2\to0.                 \tag{32}
\]
On its own row use the coclosed estimate as in (12) with the one-link curl. On \(j\ne i\) apply \(\Delta_i^{-1}\delta_i^0\) to (10) with the high projection included. The omitted Haar constant is zero and the difference is bounded by the mixed curl entries. They sum with bounded multiplicity. This proves (32) without summing the **whole** of \(du\) once per link. Pairing with \(v^i\), summing and moving \(d\) to \(\delta\) gives \(\sum_i\|v^i\|^2\to0\) by (31). Together with (30),
\[
               \sum_{i\parallel a}\sum_j
                    \left\|\sum_{l\ge r_i}P_i^l z_j\right\|^2\to0. \tag{33}
\]
Thus in a nearly harmonic sequence, two missing adjacent degrees remove everything above them as well.


#### 10.2 The two unbounded sides of a square

**PROVED, local transport fact.** Let \(C,D\) vary over two unit three-spheres. Use complex coordinates \(z\) on the first and \(w\) on the second, meaning that their real and imaginary parts are orthonormal real linear coordinates. For \(m>0\) the only smooth complex solution of
\[
       w\,\nabla z\cdot\nabla_C f
         +z\,\nabla w\cdot\nabla_D f=mzw f                       \tag{34}
\]
is zero. Gradients in this formula are contracted bilinearly.

Write \(z=r e^{\mathrm i\theta}\), with the other two coordinates \(\sqrt{1-r^2}e^{\mathrm i\psi}\), and \(w=s e^{\mathrm i\phi}\) with the remaining angle \(\chi\). On the open polar patches,
\[
             z^{-1}\nabla z\cdot\nabla_C
                ={1-r^2\over r}\partial_r+
                          {\mathrm i\over r^2}\partial_\theta
\]
by the induced diagonal metric. Take a Fourier coefficient in \(\theta,\phi\) of orders \(k,l\in\mathbb Z\), leaving \(\psi,\chi\) fixed. In coordinates \(t=-\log(1-r^2)/2,\ u=-\log(1-s^2)/2\), that coefficient \(F\) satisfies
\[
 (\partial_t+\partial_u)F=
       \left(m+{k\over 1-e^{-2t}}+{l\over 1-e^{-2u}}\right) F .    \tag{35}
\]
Along a ray with \(u-t>0\), a nonzero solution behaves as a nonzero multiple of \(t^{k/2}\) at \(t=0\), since the remaining singularity after subtracting \(k/(2t)\) is integrable. If \(k<0\), boundedness forces it to vanish throughout \(u>t\). Similarly \(l<0\) forces vanishing on \(t>u\). For \(k,l\ge0\) every nonzero solution grows at infinity since \(m>0\).

For a negative index there is still the other wedge to check. Near \(r=s=1\) use the two small remaining planar vectors of lengths \(e^{-t},e^{-u}\), with \(\theta,\phi\) integrated out. The Fourier coefficient is smooth in these four real coordinates even at zero. If zero on either open wedge, all its Taylor coefficients there vanish, since any first nonzero homogeneous polynomial would vanish on an open cone. It therefore decays faster than \(e^{-A t}\) for every \(A>0\) along each ray of fixed \(u-t\) at infinity. But a nonzero solution of (35) there is a nonzero constant times \(e^{(m+k+l)t}(1+o(1))\), by integrability of the remaining exponent. This proves vanishing also on the other wedge and, by continuity, on the diagonal. Fourier completeness proves the assertion.

Now fix two opposite direction-\(a\) variables \(U,V\) on a face, and call the other two \(C,D\). Use oriented coordinates so that \(h=\tfrac12\operatorname{Tr}(U C V D)\). Inversion of a coordinate is an isometry and preserves scalar degrees. Consider a scalar polynomial \(f\) of separate exact degrees \(d_1,d_2\) in \(U,V\), with smooth coefficients in \(C,D\). Let \(m=d_1+d_2>0\). The operator
\[
 \mathcal B_{d_1,d_2} f=
    \operatorname{proj}_{d_1+1,d_2+1}
    \left[\nabla_C h\cdot\nabla_C f+\nabla_D h\cdot\nabla_D f
                                                        -m h f\right]     \tag{36}
\]
has trivial smooth kernel. Indeed restrict the homogeneous polynomial as in §5 to \(U=p q^T,\ V=b c^T\) with nonzero spinors. The top product becomes the ordinary product, and \(h\) becomes
\(\tfrac12(q^T C b)(c^T D p)\). Each nonzero factor is a complex multiple of a coordinate as in (34). This follows either by rotating the spinors to the first axis with left and right SU(2) actions, or because the complex linear coefficient has zero Euclidean square by the rank-one determinant identity, so its real and imaginary parts are orthogonal with equal lengths. Neither factor is the zero polynomial. Equation (36) at each such choice gives (34). Injectivity of restriction to the rank-one cone from §5 finishes the proof.

We need the following compactness consequence, since the number of other variables changes. Suppose a collection of coefficients on \(C,D\), allowed extra labels and further measure variables, has bounded summed squared Sobolev norms \(C_j\) in \(C,D\) at every fixed order. If its images under (36) tend to zero in summed squared norm, the coefficients tend to zero as well. Use Haar on \(C,D\) and any finite measure on the remaining parameters. Choose positive weights \(w_j\) with \(\sum w_j C_j<\infty\), for example \(2^{-j}/(1+C_j)\). For a single coefficient vector one has for each \(\epsilon>0\)
\[
 \|f\|_2^2\le\epsilon\sum_j w_j\|f\|_{H^j}^2+
                           C_\epsilon\|\mathcal B_{d_1,d_2} f\|_2^2.
\]
Otherwise a normalized contradicting sequence has all its Sobolev norms bounded, hence a subsequence converging smoothly to a unit kernel vector. One can see the compactness by truncating the two sphere harmonics and using the polynomial derivative bounds in §6.1 at each order, with arbitrarily many additional powers from the Sobolev norms. Integrate the inequality and then let \(\epsilon\) decrease. The finitely many \(d_1,d_2\) of interest can use the same constants. This argument requires only smooth injectivity, with no lower bound asserted on the unrestricted \(L^2\) spectrum of (36).

#### 10.3 Descent on opposite pairs

For each direction-\(a\) link take its positive translate by one fixed transverse unit vector as its mate. Use the intervening face. All multiplicities are bounded. Work in fixed frames of §2 before orienting the **scalar** equation. For a pair \(U,V\) write \(P_{\mathbf d}=P_U^{d_1}P_V^{d_2}\). If some \(d_i\ge r_i\) at that link, the projected whole vector is small, in squared sum over the pairs and rows, by (33). Indeed distinct Haar degrees are orthogonal after removing at most the two-link conditional weight, which costs a fixed constant. The same holds in every fixed derivative norm by interpolation. For this last step the derivative arrays of any projection with a positive index have bounded summed norms: use the single-link Haar gap on that index and one extra derivative of \(z\) from (29), commuting the projections before applying the gap.

For \(\mathbf d\ne(0,0)\) let \(f_{\mathbf d}\) be the two-link potential obtained by applying
\[
   (\lambda_{d_1}+\lambda_{d_2})^{-1}
                      (\delta_U^0,\delta_V^0)
\]
to the two rows of \(P_{\mathbf d} z\), with the row divergences added. Then \(P_{\mathbf d}z=d f_{\mathbf d}+o(1)\) in the squared-sum norm including **all** rows. Indeed use the two-link coclosed estimate and the mixed curl as in (32), now with a two-link potential. Summing curl entries involving at least one of the two links uses bounded incidence. The same approximation holds with any fixed number of derivatives by (29), the positive-index bound just proved and interpolation. In particular all the \(f_{\mathbf d}\) used below have uniformly bounded derivative arrays of every fixed order.

Descend over the positive totals \(m=d_1+d_2\) with \(d_i<r_i\), starting at most at \(2M_0-2\). On each step suppose all higher projected vectors are small in every fixed derivative norm. It is enough to consider the finitely many higher degrees coupled to the chosen output. Project \(\delta z\) onto \(\mathbf d+(1,1)\). The result is small in squared sum by the Haar gap in a positive index and \(\|d\delta z\|\to0\). Remove from the drift all faces touching the pair. The remaining divergence commutes with the projection, hence is small by the induction hypothesis and the divergence estimate in §3 with bounded local adjustment. Each removed face except the common one changes only one degree by one, so its input has total at least \(m+1\). At the common face the only contribution of total \(m\) is the drift on \(d f_{\mathbf d}\). The \(U,V\) terms give \(-m\) times the raised product by the two-factor version of (7), with \(C,D\) parameters there. The other two terms give the derivatives in (36). The common prefactor is \(-\beta\), bounded away from zero. We conclude
\[
                       \mathcal B_{d_1,d_2} f_{\mathbf d}=o(1)
\]
in the summed norm. To apply §10.2 remove the conditional weight on just these four variables, leaving the outside marginal as parameter measure. The two norms are comparable by a fixed constant since only finitely many bounded action terms are involved. The smooth compactness estimate gives \(f_{\mathbf d}=o(1)\), and interpolation gives smallness of its derivatives. This proves the induction step. It works on any subcollection of the pairs having the indicated degrees and cut positions, of which there are only boundedly many types.

All positive pair degrees of interest are now small, and the remaining tail is small by (33). The constant degree of the tested own row is small by the same-link curl identity in §9.1. Consequently \(\sum_{i\parallel a}\|z_i\|^2\to0\). Delete these rows, writing \(z=x+y\) with \(y\) the deleted portion. From (5) and its smaller-coupling version,
\[
         c_{b_-,b_+}\|x\|^2\le Q(x)\le Q(z)+C b_+\|x\|\|y\|\to0 .
\]
This contradicts (29), proving (28). There is no upper restriction on aspect ratios.


#### 10.4 The price for actual crossings, with different tests on different visits

**PROVED.** In either the original space/time split or §7's split, take \(a\) a whole direction within the intervening group \(Y\). At the \(i\)-th link in this direction prescribe an arbitrary \(r_i\in\{1,\ldots,M_0\}\). In the intervening solve require only
\[
                           P_i^{r_i}y_i=P_i^{r_i+1}y_i=0.
\]
All remaining degrees are admitted. By (28), the proof of (14) gives a uniform \(g>0\) on the stated coupling interval for this constraint. In particular at the conventional Wilson value **\(\beta=1\)** this costs a strict factor at every restricted visit, with both diagonal inverses and all signs of the competing branches included. The cost also holds for every other fixed positive coupling. The argument provides no coupling-uniform lower bound as \(\beta\to\infty\).

The entire assignment may be changed deterministically at **each successive visit**. For any such tests define \(U^{(h)},V^{(h)}\) by §7 from the \(h\)-th restricted inverse. Their sum at every step is the same true \(R\). At fixed \(l\) extract the number of complementary visits in the ordered product of \(U^{(h)}+z V^{(h)}\). The norm product on \(|z|=1/2\) is at most \(e^{-gl/2}\), giving (15) and (17) with the corresponding grouping and adjusted constants. This also holds if the excluded pair is chosen as a function of position and length before taking coefficients. It does not assert a bound for choices made after inspecting a random path. The operators being estimated do not carry a positive path measure.

### 11. How high the visited representations can go

**PROVED.** At fixed \(\beta\), the same cut argument gives an upper tail with a factorial, and allows a **single** missing degree at sufficiently large degree. The upper estimate is useful because it bounds a complementary contribution of the *unrestricted* signal. Write \(C_\beta\) for constants bounded on compact subintervals of \((0,\infty)\). For the §7 cutoff, with \(n\ge1\),
\[
 \boxed{\qquad
 V_n\ \le\ {C_\beta\over n^2}(I-R)
               + C_\beta\left({C_\beta^n\over n!}\right)^2 I .
 \qquad}                                                         \tag{37}
\]
All estimates here use the true variational inverse. Simply bounding a Haar tail in the unweighted coefficient norm would not prove (37).

#### 11.1 A descending estimate for the full vector

Write \(z=1_{[0,1]}(H)z\), \(q=Q(z)^{1/2}\). In this section \(B_i^r\) is the Haar projection to degrees \(\ge r\) in link \(i\), acting on the **entire** array, \(r\ge1\). Sum over all links, or over any fixed sublist. Set
\[
              a_r^2=\sum_i\|B_i^r z\|^2,\quad
              e_r^2=\sum_i Q(B_i^r z).
\]
The following estimates have constants independent of \(r\):
\[
 \begin{split}
  a_1&\le C_\beta\|z\|,\\
  e_r&\le C_\beta(q/r+a_{r-1}) \qquad (r\ge2),\\
  r a_r&\le C_\beta(e_r+a_r).
 \end{split}                                                      \tag{38}
\]
For the first use one-link comparison and (1). For the second \(d\) commutes with \(B_i^r\), and
\[
         \sum_i\big(\|B_i^r dz\|^2+\|B_i^r\delta z\|^2\big)
                       \le C_\beta q^2/r^2 .
\]
Indeed use \(\lambda_r\ge r^2\) and the full first derivative of \(dz,\delta z\). For \(d\delta z\) the bound follows from orthogonality as in (29). On \(w=dz\), \(dw=0,\ \|\delta w\|=\|\delta dz\|\le q\). The two-form version of (1) gives \(\|J_1w\|\le C_\beta q\). To detail the dimension dependence, expanding the alternating derivative and contraction leaves the rough square, a Ricci term on each of the two slots and a curvature contraction between them, plus the drift Hessian on each slot. The curvature contraction vanishes for different sphere factors and is a fixed matrix on each single factor, since the product has no mixed curvature. Acting on either slot the Hessian has the operator norm from §2. The frame conversion has bounded norm because it acts on the two slots only. These facts give the asserted estimate after integration. The remaining commutator of \(\delta\) and \(B_i^r\) uses only degrees \(r-1,r\) of the original vector and bounded local multipliers. One-link comparison bounds it in the summed norm by \(C_\beta a_{r-1}\). This proves the second line. For the third use \(r^2\) as the Haar derivative lower bound on each \(B_i^r z\), weighted comparison on that link, then (1).

Absorbing the last \(a_r\) term at large \(r\) gives
\[
       a_r\le {C_\beta\over r} a_{r-1}
                              +{C_\beta\over r^2}q .
\]
For sufficiently large fixed \(r_0(\beta)\), \(C_\beta r/(r-1)^2\le1/2\) for \(r>r_0\). Induction therefore gives
\[
 \begin{aligned}
 a_r&\le C_\beta\left({q\over r^2}
                       +{C_\beta^r\over r!}\|z\|\right),\\
 e_r&\le C_\beta\left({q\over r}
                       +{C_\beta^r\over r!}\|z\|\right),\qquad r\ge2 .
 \end{aligned}                                                     \tag{39}
\]
For the finite starting interval use (38), one-link comparison and \(a_r\le C_\beta a_1\), enlarging constants. The extra factor \(r\) from shifting a factorial is absorbed in an absolute exponential.

**Single-degree consequence.** In (28) one may instead test just a single degree \(r\) at every indicated link, for any fixed \(r\) sufficiently large in terms of the compact coupling interval. Indeed assume those costs tend to zero. The proof of (30) makes that entire degree small. For the cut \(B_i^{r+1}\) the commutator estimate for \(e_{r+1}\) is then \(o(1)+C_\beta a_{r+1}\), since its only remaining input is degree \(r+1\). The last line of (38) absorbs this for large \(r\). Equation (33) follows and the opposite-pair proof applies unchanged. One can also choose \(r_i\) separately within any fixed finite range above this threshold, by applying the argument on each sublist. Hence the power-law-in-volume obstruction to a fixed omission is absent even for one sufficiently high spin. This is again a loss on a specified part, with no estimate on the uniform size of the loss as \(r\) increases.

#### 11.2 Returning to the full variational inverse

For unit input \(h\) in the \(X\) block take \(x=A^{-1/2}h,\ y=-D^{-1}Kx,\ u=x+y\). Then
\[
 \|u\|\le C_\beta,\quad t^2:=Q(u)=\langle h,(I-R)h\rangle,\quad
 \langle h,V_n h\rangle=\inf_{y'\in\mathcal Y_n}\|D^{1/2}(y-y')\|^2 .
\]
This follows by completing the square and by the projection definition. Put \(z=1_{[0,1]}(H)u\) and \(w=u-z\). Then \(\|w\|\le t\), \(Q(z)^{1/2}\le t\), \(\|Hz\|\le t\). For the \(Y\)-part \(w_Y\) the row equation gives
\[
                         D w_Y=-K w_X-(Hz)_Y .
\]
The equation is valid against form tests, so \(w_Y\) is in the operator domain of \(D\). Its right side costs \(C_\beta t\). By (1) on the compressed form \(\|J_1 w_Y\|\le C_\beta t\), and the frame equation of §2 then gives \(\|L w_Y\|\le C_\beta t\) componentwise in summed norm. Applying the second derivative estimate of §4 gives \(\|J_2 w_Y\|\le C_\beta t\). These conclusions also follow by fixed-volume smooth approximation in the graph norm of the compressed operator, whose principal part is the componentwise scalar Laplacian.

For a \(Y\)-array \(v\) put \((E_n v)_i=B_i^{n+1} v_i\) on its own row. Approximate \(y\) by \(y-E_n y\). Since \(B_i^{n+1}\) commutes with each frame derivative, the one-link high-frequency estimate gives
\[
      \|E_n w_Y\|+\|J_1 E_n w_Y\|\le C_\beta t/n .
\]
For \(z\), retain the indicated rows only **after** estimating the first derivatives of all \(B_i^{n+1}z\) by (1), (39). The cost in these two norms is at most \(C_\beta(t/n+C_\beta^n/n!)\). The upper estimate for the compressed form in (1) now proves (37).

#### 11.3 A window for the maximum degree needed through \(k\) returns

Put \(c_l=\langle s_F,R^l s_G\rangle,\ c_l^{(n)}=\langle s_F,U_n^l s_G\rangle\) for unit centered group-\(X\) marks. Uniformly in the marks and all volumes,
\[
 \boxed{\quad
       \sum_{l=0}^{k}|c_l-c_l^{(n)}|
          \le C_\beta\left(\frac{\log(2+k)}{n^2}
                     + k\left({C_\beta^n\over n!}\right)^2\right).
 \quad}                                                          \tag{40}
\]
This includes the total effect of arbitrarily many complementary visits up to the given length, summing at each length before taking absolute values.

For \(W=R\) or \(U_n\), \(s=s_F\) or \(s_G\), one has \(\|(I-W)^{-1/2}s\|\le1\) by (2) and inverse order. The latter follows by taking suprema in the inverse variational formula. By scalar spectral summation,
\[
 \sum_{j\ge0}(j+1)\|(I-W)^{1/2}W^j s\|^2\le1,\qquad
 \sum_{j\ge0}\|W^j s\|^2\le1.
\]
The first uses \((1-\lambda)^2\sum(j+1)\lambda^{2j}=(1+\lambda)^{-2}\) and the second uses \((1-\lambda)\sum\lambda^{2j}=(1+\lambda)^{-1}\). Since \(I-R\le I-W\), (37) and Cauchy–Schwarz give
\[
  \sum_{j<k}\|V_n^{1/2}W^j s\|
      \le C_\beta\left({\sqrt{\log(2+k)}\over n}
                             +\sqrt k\,{C_\beta^n\over n!}\right).
\]
Telescope \(R^l-U_n^l=\sum_{a+b=l-1}R^a V_n U_n^b\) and use the product of the last two bounds. This proves (40).

At fixed coupling put \(L_k=\log k/\log\log k\) for large \(k\). For every \(\epsilon>0\), taking \(n=\lceil(1/2+\epsilon)L_k\rceil\) in (40) makes its right side tend to zero. This follows from \(\log(n!)\ge n\log n-n+1\) by integration. At the other end \(n_-=\lfloor c_1 L_k\rfloor\) with \(c_1\) small makes the absolute contribution of \(U_{n_-}^l\) at \(k/2\le l\le k\) tend to zero by (15). Consequently
\[
    \sum_{\lceil k/2\rceil\le l\le k}
       \left|c_l-\langle s_F,(U_n^l-U_{n_-}^l)s_G\rangle\right|
                                  \longrightarrow0                \tag{41}
\]
uniformly. The two restrictions are nested, so the difference is exactly the sum of histories using only the larger admissible inverse and at least once the positive difference of the two inverses. Thus a nonvanishing signal at these lengths needs an increasing degree of order \(\log k/\log\log k\), and the entire unrestricted signal there is captured to vanishing absolute error at that order. This is a statement about energy projections inside a signed sum. It assigns no probability distribution to a maximum along individual paths. In the neutral free example the lower cutoff alone already captures everything once it reaches one.


### 12. Full payment at an order-one Wilson coupling

**PROVED.** Change the group to **SU(4)**. Use the ordinary isotropic Wilson action with the fundamental trace,
\[
      S=-{\beta\over4}\sum_p\operatorname{Re}\operatorname{Tr}U_p ,
                       \qquad 0\le\beta\le1 .                    \tag{42}
\]
Thus \(\beta=1\) multiplies the trace divided by the dimension, just as in §2. This is a different law from SU(2). On every rectangular four-torus with periods at least four, use the bi-invariant Lie algebra metric \(\langle X,Y\rangle=\operatorname{Re}\operatorname{Tr}(X^*Y)\). Then, on **all** one-forms,
\[
                  H=d\delta+\delta d\ \ge\ {1\over16}I .          \tag{43}
\]
In particular for the original space/time split and centered unit readings using spatial links the full signed coefficients at \(2l\) crossings satisfy
\[
              \sum_{l\ge k}|c_l|\le (72/73)^{2k} .               \tag{44}
\]
Here \(c_l\) counts returns as in §11.3. No representation projections, missing directions, restrictions on revisits or conditional law replacements are needed in (43)–(44). The proof uses the two sides of a square **outside the differentiated entries**. They are still there after taking two derivatives of the Wilson action. Averaging a sequence of such sides pays for the negative part of the Hessian, including its diagonal blocks.

#### 12.1 Group constants and a single integration

For SU(\(N\)) in this metric an orthonormal basis \(T_a\) of anti-Hermitian traceless matrices satisfies
\[
 \sum_a T_a Z T_a=-\operatorname{Tr}(Z)I+Z/N,\qquad
        \sum_a T_a^2=-(N-1/N)I .
\]
Indeed the Hermitian matrices with diagonal units and off-diagonal real symmetric and imaginary antisymmetric pairs divided by \(\sqrt2\) give the full Hermitian basis. Sandwiching by it and summing gives \(\operatorname{Tr}(Z)I\) by the matrix units. Multiply by \(\mathrm i\) and subtract the scalar basis element. For a bi-invariant metric the connection on left-invariant fields is half the bracket, by the metric derivative formula. Inserting this connection in the curvature formula gives \(\operatorname{Ric}(X,X)=\frac14\sum_a\|[X,T_a]\|^2=\frac N2\|X\|^2\), by the two identities. The negative link Laplacian has eigenvalue \(\lambda=N-1/N\) on real and imaginary matrix entries, also on inverse entries. For \(N=4\) use
\[
            \operatorname{Ric}=2I,\quad \lambda=15/4,\quad
            \alpha=\beta/4\le1/4,\qquad b=\alpha/\lambda\le1/15.
\]
The calculation of (1) applies with this Ricci tensor. Write \(E=\|\nabla u\|^2,\ F=\|u\|^2\).

Use ordered entries \(i,j\) on a face \(p\), including \(i=j\). For the moment let the form be real. With the two tangent arguments held fixed in their invariant frames, the entry of \(\nabla^2 S\) evaluates on these arguments as \(\alpha\) times a signed real trace with two inserted Lie algebra matrices. For distinct links this follows by the two different link derivatives. For the diagonal use the second derivative along the link geodesic, inserting the square of the matrix. For subsequent differentiations on the diagonal one may use its symmetric bilinear polarization, the average of the two insertion orders. Reversed links insert a minus sign and change the side of insertion. The signs will not affect the bounds.

Choose a link \(k\) of \(p\) other than \(i,j\), called the integrating link. With fixed arguments \(v,w\) each of these traces has the form
\[
       h(v,w)=\operatorname{Re}\operatorname{Tr}(B(v,w)U_k^{\pm1}),
        \qquad \|B(v,w)\|_1\le\|v\|\|w\|,                        \tag{45}
\]
where \(\|\cdot\|_1\) is matrix trace norm. This is the product bound for two Frobenius norms, obtained by Cauchy–Schwarz after pairing with an arbitrary unitary, with all other factors unitary. In particular \(\|D_k h(v,w)\|\le\|v\|\|w\|\) in the Lie algebra metric. The derivative here and below freezes the arguments. All the other coefficients in (45) are independent of \(U_k\).

Integration by parts on that link gives the following bound for the absolute value of the integral of an entry with prefactor \(\alpha\). There is a derivative cost
\[
        b\sqrt\lambda\int\big(\|\nabla_k u_i\|\ |u_j|+
                              |u_i|\ \|\nabla_k u_j\|\big)\,d\mu  \tag{46}
\]
and six remaining integrals, one per face \(q\) at \(k\), with integrands
\[
      {\alpha^2\over\lambda}
           \langle D_k h(u_i,u_j),D_k\operatorname{Re}
                                      \operatorname{Tr}U_q\rangle .
\]
Indeed apply \(-\Delta_k\) to each scalar coefficient of the bilinear form \(h\), using its eigenvalue \(\lambda\), and move one derivative onto the arguments and density. The derivative of the log density gives the six terms. The derivative of the argument is the covariant derivative without a connection correction since \(k\ne i,j\).

**FAILED shortcut, and correction used in (46).** The fixed-argument gradient bound alone would miss a factor when summing the differentiated arguments. In fact one must bound \(\sum_a D_{ka}h(\nabla_{ka}v,w)\). The squared Hilbert–Schmidt norm of the matrix of this pairing is at most
\[
          \sum_c\|B(T_c,w)\|_F^2\le\lambda\|w\|^2 ,
\]
where here \(\|\cdot\|_F\) denotes matrix Frobenius norm. The first step is orthogonal projection on the real Lie algebra after a unitary multiplication or adjoint. For the second write the insertion product as unitaries separated by \(T_c,w\) and use \(\sum T_c^* T_c=\lambda I\), or the reversed order identity. Symmetric averaging on diagonal entries can only decrease the bound. Interchanging \(v,w\) gives the other term. Cauchy–Schwarz now proves (46) with \(\sqrt\lambda\).


#### 12.2 The six terms and their continuation

Let \(\Pi\) be real Frobenius projection onto traceless anti-Hermitian matrices. The \(k\)-gradient of (45), expressed as one Lie algebra matrix, is \(\Pi\) of the coefficient matrix times a unitary, allowing adjoints, signs and left or right unitary factors. This follows by taking its pairing with an arbitrary tangent generator. In the contraction with the \(q\) gradient, insert that matrix in the trace of \(q\) at \(k\). If \(q\ne p\), use as the next integrating link the **opposite** link of \(q\), parallel to \(k\). Provided it is new, the resulting trace has the form (45) in that link, with new coefficient obtained from the old by the indicated projection and unitary operations. Retain the prefactor \(\alpha^2/\lambda=\alpha b\) outside. The same rule applies at subsequent steps, with the current face in place of \(p\). At each step the coefficient is a real bilinear map of the two original arguments. The product has only one occurrence of the new integrating link. No conditional independence between the integrating links is being used.

Three bounds survive:
* Each operation is a Frobenius contraction, hence the two Hilbert–Schmidt bounds of (46) persist with **the same** \(\sqrt\lambda\) at every step.
* For the first gradient insertion, \(\|\Pi M\|_1\le(3/2)\|M\|_1\). Taking the skew part is a trace-norm contraction. On the imaginary eigenvalues of a skew matrix subtracting the mean has column sum \(2(1-1/4)=3/2\) in absolute value. This gives an absolute bound \(3|u_i||u_j|/2\) for a stopped first drift term before its scalar prefactor, even if the face repeats.
* After that first projection the Frobenius norm is at most \((\sqrt3/2)|u_i||u_j|\). Indeed \(\|\Pi M\|_F\le(\sqrt3/2)\|M\|_1\) by duality: any traceless skew matrix of unit Frobenius norm has operator norm at most \(\sqrt3/2\), since the other three eigenvalues sum to minus the selected one. Subsequent projections preserve this bound. Pairing with a unitary of Frobenius norm 2 thus bounds any later stopped trace by \(\sqrt3|u_i||u_j|\le(7/4)|u_i||u_j|\).

Stop a branch if it selects its current face again. Otherwise there are five choices of a new face. Stop also just before using an integrating link already present, and stop after at most **four integrations** on the branch, bounding all six resulting terms then. A repeated face in an earlier part of a branch could only matter if its parallel link has already been visited. Initially the face \(p\) has two parallel links \(k_{-1},k_0\), with \(k_0=k\). All later visited parallel links trace a nearest-neighbour walk in the three transverse coordinates with the immediate reverse excluded. The only links in the accumulated trace data parallel to \(k\) are among the vertices of this walk. Indeed each new square adds its old and opposite parallel link and two perpendicular links. This proves the freshness assertion, even for the full differentiated matrix and all arguments.

With uniform choices among the five non-reverse steps, \(k_1,k_2\) are always new, since no cycles of length less than four occur. At \(k_3\) the only possible collision is \(k_{-1}\). Among \(5^3\) continuations at most five do that. With the first displacement \(e\) fixed, a four-step cycle without immediate reverse is either \(e,f,-e,-f\) in signed transverse axes (\(4\) choices of \(f\) perpendicular to \(e\)), or four equal displacements on a period-four circle (at most one choice). These exhaust the possibilities by the coordinate sums modulo the periods. Thus at most \(1/25\) of these continuations must stop early.

For each initial \(p,i,j,k\) the stopped drift integrals therefore cost at most \(\alpha |u_i||u_j|\) integrated against the law times the following factor:
\[
 \frac{3/2}{15}
 +\frac{7}{4}\left(\frac{1/3}{15}+\frac{(1/3)^2}{15}
        +(1/3)^3\left[\frac1{25}+\frac{24}{25}\frac6{15}\right]\right).
                                                                    \tag{47}
\]
Here \(5b\le1/3\) counts the continuing choices and \(b\le1/15\) pays for each repeated current face. At the last decision the larger cost is a collision, so its upper fraction is valid. Since \(\sum_{p,i,j}|u_i||u_j|\le24\sum_i|u_i|^2\), by four sides per face and six faces per link, (47) costs at most \((269/250)F\) in total including \(\alpha\le1/4\).

#### 12.3 The derivative terms and their incidences

For each ordered \(p,i,j\) **average** the original valid integration identities over \(k_0\) uniform among the two sides different from \(i,j\), or the three different from \(i\) if \(i=j\). Bound continuing derivative terms at depth \(s=0,1,2,3\) by including all the ideal non-reversing walks of that length with mass \((5b)^s\). For a stopped walk the additional terms in this upper bound are simply nonnegative numbers, with no integration identity applied at a repeated link.

Define \(w_{ikj}\) by summing the probability of \(k_s=k\) over faces \(p\) with the given \(i,j\), using the foregoing choices. For fixed \(i\), \(\mu_{ik}=\sum_j w_{ikj}/24\) is a probability distribution. At depth zero it is uniform on the eighteen neighbours. Indeed for each \(k\ne i\) on one face the sum over \(j\) gives \(1/3+2/2=4/3\), and the common face is unique. At depth one
\[
    \mu_{ik}\le
    \begin{cases}2/90& k\parallel i,\\1/90& k\not\parallel i .\end{cases}       \tag{48}
\]
For the parallel case the initial \(k_0\) is one of six neighbouring parallel links, with \(k_{-1}=i\). An allowed two-step endpoint has at most two such predecessors, including the antipode on a period-four circle. For the other case, fix the orientation of \(k\). The four initial links in this orientation have two possible heights along it. At each height there are two possible starts, separated by one step parallel to \(i\). Adjacent starts have no common one-step neighbour because periods are at least four. Motion is transverse to \(k\), so its height does not change. This proves (48). Each additional step increases these upper bounds by at most \(6/5\), by summing over six possible predecessors with conditional step probability at most \(1/5\).

To retain the improved perpendicular count, apply Cauchy–Schwarz with row totals first. Pointwise, for \(a_{ik}\ge0,\ b_j\ge0\),
\[
 \begin{split}
  \left(\sum_{ikj}w_{ikj}a_{ik} b_j\right)^2
   &\le \sum_{ik}a_{ik}^2
           \sum_{ik}24\mu_{ik}\sum_j w_{ikj} b_j^2\\
   &\le24^2 p_s\sum_{ik}a_{ik}^2\sum_j b_j^2,\\
  p_0&=1/18,\qquad p_s=\frac{2}{135}(6/5)^{s-1}\quad(1\le s\le3).
 \end{split}                                                       \tag{49}
\]
Indeed at fixed \(j\), \(\sum_{ik}w_{ikj}=24\) and exactly one third of that sum has \(k\parallel i\). On each incident face, \(i=j\) contributes \(1/3\) to the parallel count, \(i\) opposite \(j\) contributes zero and the other two choices contribute \(1/2\) each. Later steps do not change the orientation. Thus the weighted bound on \(\mu\) from (48) starts at \((2/3+2/3)/90=2/135\). The weights are symmetric in \(i,j\), so the second term of (46) has the same estimate.

Use \(a_{ik}=\|\nabla_k u_i\|,\ b_j=|u_j|\) and integrate. The total derivative cost is bounded by
\[
    48 b\sqrt\lambda \sum_{s=0}^3 (5b)^s\sqrt{p_s}\,\sqrt{EF}
                                     \ \le\ {37\over20}\sqrt{EF}.   \tag{50}
\]
For the rational comparison use \(48b\sqrt\lambda\le31/5\), and upper bounds \(236,122,134,147\) divided by \(1000\) for the four square roots, verified by squaring. In particular the Hilbert–Schmidt factor in (46) is included.

Combining the costs gives
\[
 Q(u)\ge E+(2-269/250)F-(37/20)\sqrt{EF}
       \ge\left(2-269/250-\frac{37^2}{4\cdot20^2}\right)F
       \ge F/16.                                                  \tag{51}
\]
This proves (43). The proof applies to smooth real forms, extends by closure, and applies to complex forms by summing real and imaginary parts. It also works with any individual plaquette signs \(\pm1\) in the exponent, since signs were discarded only in upper bounds on Hessian costs. The transfer application below uses the ordinary positive coupling.


#### 12.4 From the full estimate to turns, time and size

**PROVED.** For (42) the off-diagonal block between neighbouring links has norm at most \(1/4\) by (45). Thus the entire mixed matrix has norm at most \(18/4\) by row and column sums, for **any** deterministic partition. Write \(H_{\rm diag}\) for the two diagonal compressions. We have
\[
            H_{\rm diag}\le H+(18/4)I\le73H.
\]
Testing on two separately normalized rows of blocks with relative phase chosen for a negative cross term gives \(\|T\|\le72/73\). The covariance identity (2) holds here too. One can use the positive bound (43) directly, with \(Hd=dL\) and the centered scalar inverse. For fixed finite volume the smooth scalar operator has discrete spectrum by compact ellipticity and only constants at zero by the derivative energy. These facts also follow in local coordinate charts by compactness of the ordinary first Sobolev ball on bounded cubes (truncate Fourier series after a smooth cutoff), and local elliptic regularity. Only the fixed-volume existence of this inverse is needed.

By the positive diagonal series of §7, \(\|(I-R)^{-1/2}s_F\|=\|F\|\) for a centered mark. Thus Cauchy–Schwarz over \(l\ge k\) bounds the sum of absolute coefficients by the geometric mean of the two diagonal tails, each at most \(\|R\|^k\) for unit marks. This proves (44). In particular the price applies to the **complete** return, including any field dependence acquired between visits. With either choice of supporting group the same argument works. For general marks of both groups the full normalized off-diagonal operator is the self-adjoint matrix with off-diagonal blocks \(T,T^*\), of norm at most \(72/73\).

There is a direct time bound with no derivatives of the marks on the right. For arbitrary marks on separated planes at time distance \(d\),
\[
       |\operatorname{Cov}(F,G)|\le
          2 e^{-d/10}\operatorname{sd}(F)\operatorname{sd}(G).    \tag{52}
\]
Indeed use §8.2's real weight with \(\theta=1/10\), changing by at most that log increment per layer from the source to the target. The real form error is at most \((18/4)(\cosh(1/10)-1)\|v\|^2\le(18/4)\|v\|^2/199\), by \((2j)!\ge2^j\). This is less than \(Q(v)/2\). Test the conjugated solution \(v=W H^{-1}dG\) against itself. The real lower bound \(Q(v)/2\) and \(|\langle dG,v\rangle|\le\operatorname{sd}(G)\sqrt{Q(v)}\) give the result by testing at the receiving end. Use density of smooth marks for the extension. In particular this is uniform in the number of links on each plane, and applies to gauge-invariant plaquettes, Wilson loops and all square-integrable spatial readings.

**PROVED, physical lattice transfer.** Take any fixed spatial three-torus with periods at least four, and \(0<\beta\le1\). For the one-time-step Wilson transfer \(\mathcal T\), on gauge-invariant spatial states,
\[
                       \lambda_1/\lambda_0\le e^{-1/10}.          \tag{53}
\]
The same inequality holds on every larger spatial torus without changing the coupling or the number of layers per step. To check the interpretation, let \(W,V\) denote the spatial links on two slices and put \(a(W)=\exp[(\beta/8)\sum_{p\ {\rm spatial}}\operatorname{ReTr}W_p]\). With \(g\) a list of site gauge transformations, define the symmetric kernel
\[
  \mathcal T(W,V)=a(W)a(V)\int
         \prod_e \exp\!\left[(\beta/4)
                   \operatorname{ReTr}(W_e (gV)_e^{-1})\right]\,dg .
\]
Here \(e\) ranges over the spatial links, \((gV)_{xy}=g_x V_{xy} g_y^{-1}\), and all reference measures are normalized Haar. Multiplying these kernels cyclically and integrating gives exactly the periodic Wilson integral: the \(g\)'s are the time links, and the two half spatial weights join. Equivalently the integral projects by the spatial gauge group. The unprojected middle kernel commutes with that projection by invariance under simultaneous transformations of \(W,V\).

The unprojected middle kernel is positive semidefinite. Each \(\operatorname{ReTr}(W_e V_e^{-1})\) is a real Euclidean dot product of matrix coordinates, and expanding the exponential gives positive coefficients of tensor powers. The product and commuting projection preserve positivity, as does the congruence by \(a\). For positive coupling the unprojected kernel has strictly positive quadratic form on nonzero functions: a zero would annihilate every polynomial in the real coordinates by the same expansion, and these separate points and contain constants. Thus \(\mathcal T\) has nonzero nonleading eigenvalues on the invariant subspace, which includes nonconstant plaquette readings. Its kernel is continuous and strictly positive on the compact space, so the compact self-adjoint operator has a simple top eigenvalue with continuous strictly positive normalized eigenfunction \(\psi_0\). Indeed replacing a real maximizer by its absolute value strictly improves the pairing if it changes sign on sets of positive measure, and applying the kernel to a nonnegative maximizer gives strict positivity everywhere. Orthogonality then precludes a second top eigenvector. All nonzero eigenfunctions are continuous, and \(\mathcal T\) is Hilbert–Schmidt.

For any normalized real nonleading eigenfunction \(\psi_j\) of positive eigenvalue take the bounded invariant mark \(F=\psi_j/\psi_0\). With fixed distance \(d\), let the time period \(m\to\infty\) in (52). The periodic two-point function is
\(\operatorname{Tr}(F\mathcal T^d F\mathcal T^{m-d})/\operatorname{Tr}(\mathcal T^m)\), with \(F\) acting by multiplication. This follows by the kernel product. Dividing by the appropriate powers of \(\lambda_0\), the long power converges in trace norm to the ground projection since \(\sum_i\lambda_i^2<\infty\) and the top is simple. The mean tends to zero, variance to one and covariance to \((\lambda_j/\lambda_0)^d\). Hence this power is at most \(2 e^{-d/10}\) at every \(d\). Take \(d\)-th roots and let \(d\) grow to prove (53).

**Limit of the result.** This is a gap in lattice time units at a specified bare-coupling interval. The normalization in (42) is explicit. There is no assertion that \(\beta=1\) corresponds to a matched physical scale in the continuum construction, or that one can hold it there under refinement. The proof does not transport the estimate through a change of lattice spacing. The SU(2) results above do not inherit (43).


### 13. A common interval for every SU(N)

**PROVED.** For the action \(-(\beta/N)\sum_p\operatorname{ReTr}U_p\), keep the metric of §12, all periods at least four, and \(N\ge2\). Then
\[
   \boxed{\qquad
       0\le\beta\le N^2/16\quad\Longrightarrow\quad
       H\ge N/100,\qquad \|T\|\le225/227 .
   \qquad}                                                        \tag{54}
\]
The sharper SU(4) constants of §12 still hold. With units as in §12.4 the transfer ratio at positive coupling is at most \(e^{-1/12}\), independently of the spatial periods and \(N\). For SU(2) this full estimate reaches only \(\beta=1/4\), whereas §§7–11 give partial prices for arbitrary positive coupling. The Frobenius metric on SU(2) is twice the round metric of §2, a common rescaling that cancels in the normalized crossing matrix. There is no claim here of improving the record's SU(2) scalar strong-coupling endpoint.

We give the two extra estimates in detail. Let
\[
  \alpha=\beta/N,\quad \lambda=N-1/N,\quad \rho=N^2/(N^2-1),
               \quad b=\alpha/\lambda\le\rho/16,\quad t=5b .
\]
After \(j\) drift insertions a stopped trace, divided by \(|u_i||u_l|\) for the two original arguments, has upper bound \(m_j\) where
\[
                m_1=2(1-1/N),\qquad
         m_j=\min(\sqrt{N-1},1+\sqrt j)\quad(j=2,3,4).             \tag{55}
\]
The first bound and the \(\sqrt{N-1}\) option follow as in §12.2. For the new option move all coefficient operations back onto the terminal unitary matrix by real Frobenius duality. Left and right unitary multiplications, signs and adjoints preserve both the Frobenius and operator norm. The adjoint of the orthogonal projection is the same projection. At projection \(k\), taking the skew part is a contraction in both norms. Subtracting its scalar matrix \(\mathrm i c_k I\) costs at most \(|c_k|\) in operator norm and **saves** \(N c_k^2\) in squared Frobenius norm. The starting squared norm was \(N\), so \(\sum_{k=1}^j c_k^2\le1\). The final operator norm is at most \(1+\sqrt j\). Pair with the original trace-norm bound of (45). This proves (55) including at a repetition, since this is pointwise duality on the matrices with all unitary factors fixed.

The second gain is in the derivative estimate. For fixed original \(i\), the integrating link sets at depths zero and one are disjoint. For the parallel direction the first step after \(k_0\) is a non-reversing second step from \(i\), so it cannot be a first neighbour in the transverse lattice. For a perpendicular direction the two possible depth-zero positions at fixed height along the integrating direction are neighbours. The move between them would repeat the initial face and is excluded. Other heights are inaccessible. Thus in (49) the test entries indexed by \((i,k)\) for the first two depths can be combined by Cauchy–Schwarz on disjoint sets, for each of the two derivative placements. The resulting coefficient in (50) is bounded by
\[
        48b\sqrt\lambda
           \left(\sqrt{1/18+(2/135)t^2}
                        +(134/1000)t^2+(147/1000)t^3\right).
                                                                    \tag{56}
\]
At depths two and three the estimates in (49) are unchanged.

For reproducibility the exact inequalities used after square completion are given here. In a range of ranks with smallest member \(a\), put \(R_0=a^2/(a^2-1)\), \(h=R_0/16,\ v=5h\). Bound \(m_1\) by the indicated \(m\). Bound \(m_j\) for \(j=2,3,4\) respectively by \(M_j=\min(L,2415),\min(L,2733),\min(L,3000)\) divided by 1000. These follow from (55) by squaring. In the last two rows one uses only \(1+\sqrt j\). The third column is a numerator \(y\) for the square root in (56).
 
| Rank | \(m\) | \(y\) | \(L\) |
|---|---:|---:|---:|
| 2 | \(1\) | 242 | 1000 |
| 3–4 | \(3/2\) | 240 | 1733 |
| 5–6 | \(5/3\) | 240 | 2237 |
| 7–9 | \(16/9\) | 239 | 2829 |
| 10–15 | \(28/15\) | 239 | 3000 |
| \(\ge16\) | \(2\) | 239 | 3000 |

For each of the six rows, direct rational substitution gives
\[
 \begin{split}
 (y/1000)^2&\ge 1/18+(2/135)v^2,\\
 A&=\tfrac32\left[h(m+v M_2+v^2 M_3)
                   +v^3(M_3/25+(24/25)6h M_4)\right],\\
 G&=\tfrac94 R_0\left[(y+134v^2+147v^3)/1000\right]^2,\qquad
                         A+G\le49/100 .
 \end{split}                                                       \tag{57}
\]
Here \(A\) bounds the cost of the stopped traces divided by \(N F\), using \(24\alpha/N\le3/2\). The factor in \(G\) follows from \(48^2 b^2\lambda/(4N)\le(9/4)\rho\). Thus \(G\) bounds the derivative cost after completing the square, in the same units. Subtract from the Ricci contribution \(1/2\) to prove the first inequality of (54). The off-diagonal sum is at most \(18N/16=9N/8\). Consequently \(H_{\rm diag}\le(227/2)H\), yielding the second inequality. In the weighted proof of (52) use \(\theta=1/12\) and \(\cosh\theta-1\le1/287\), since \(9/(8\cdot287)<1/200\). The kernel argument of §12.4 with \(4\) replaced by \(N\) proves the transfer assertion. At \(\beta=0\) the transfer has rank one.

**What this does for the prescribed aim.** This gives full payment with every crossing at an order-one coupling in a fixed group, and a common estimate for the rescaled coupling \(\beta/N^2\) over all ranks. The variation of \(N\) does not take any single group to its continuum limit. In particular choosing \(N\) larger when \(\beta\) increases would change the target theory.


### 14. Infinite spatial volume with an excitation that survives

**PROVED, fixed lattice spacing.** For each \(N\ge2,\ 0<\beta\le N^2/16\), there is an infinite-lattice Wilson Gibbs state obtained by first taking infinite time and then a spatial subsequence. On the Hilbert space from reflection in a time slice the unit time translation \(\mathcal U\) satisfies
\[
   \mathcal U\Omega=\Omega,\qquad
   0\le\mathcal U|_{\Omega^\perp}\le e^{-\gamma}I,\qquad
   \|\mathcal U|_{\Omega^\perp}\|\ge c_{N,\beta}>0,              \tag{58}
\]
where \(\gamma=1/12\), or \(1/10\) for \(N=4,\ 0<\beta\le1\). In particular the nonzero transfer spectrum off the vacuum gives a finite positive lower edge in lattice energy \(-\log\lambda\). We do not infer injectivity of the entire infinite-volume transfer. The last inequality uses a fixed spatial plaquette, without an area-dependent normalization.

#### 14.1 Uniform survival at one step

Use a finite spatial torus and infinite time as in §12.4. Put \(b=a\psi_0\) for its positive invariant ground-state function with the spatial half-weight included. Write
\[
   K(W,V)=\prod_e e^{(\beta/N)\operatorname{ReTr}(W_e V_e^{-1})}.
\]
The projection in the transfer may be dropped on invariant inputs. Thus \(b=\lambda_0^{-1}a^2 K b\). Fix a single spatial square, write \(X\) for its four links and \(Y\) for the rest, and let \(h(X)=\operatorname{ReTr}U_p/N\). Use \(f=h-m\) with \(m\) the mean under \(\psi_0^2\). On a change of \(X\) at fixed \(Y\), the ratio of values of \(b\) is at most \(e^{40\beta}\). Indeed each of the four links meets four spatial faces, so the log of \(a^2\) changes by at most \(32\beta\), and the kernel by at most \(8\beta\) in log. The integral against the positive \(b\) preserves that ratio. With \(v_N=\operatorname{Var}_{\rm Haar^4}h>0\), continuity, nonconstancy and full support give
\[
      g(Y)=\int b(X,Y) f(X)^2\,dX
                \ \ge\ e^{-40\beta}v_N\int b(X,Y)\,dX .
\]
This holds for any centering constant.

Factor \(K=K_p K_o\) in the two lists of variables. As an operator on the four-link probability space \(K_p\ge c\, f\otimes f\) for \(c=c(N,\beta)>0\) independent of the box. In fact if \(\xi_i\) is the vector of real and imaginary entries on each link, \(h=\langle B,\bigotimes_{i=1}^4\xi_i\rangle\) for a fixed real coefficient tensor \(B\), since inversion is adjunction. Retain the constant and the term of degree one on each link in the positive tensor expansion of \(K_p\). Cauchy–Schwarz gives the claim with \(c=(1+(N/\beta)^4\|B\|^2)^{-1}\), since \(|m|\le1\). Tensoring the operator inequality with the positive \(K_o\) is valid by the positive kernel expansions. Therefore, writing \(\bar b(Y)=\int b(X,Y)dX\),
\[
 \frac{\langle b f,K b f\rangle}{\langle b,K b\rangle}
 \ \ge\ c\,\frac{\langle g,K_o g\rangle}{e^{4\beta}
                     \langle\bar b,K_o\bar b\rangle}
 \ \ge\ c e^{-84\beta}v_N^2 .                                   \tag{59}
\]
In the denominator use \(K_p\le e^{4\beta}\) **pointwise** and \(b>0\), and in the last step use pointwise positivity of \(K_o\). The left side is exactly the one-step connected plaquette correlation by the ground-state representation. The two uses of positivity in this argument are different. The bound is independent of the number of exterior links.

#### 14.2 The limiting state and its transfer

For a finite spatial period the positive transfer gives the infinite-time spatial-link process with invariant probability \(\psi_0^2\) and transition density \(\mathcal T(W,V)\psi_0(V)/(\lambda_0\psi_0(W))\). It is reversible, and its one-step operator is positive semidefinite by conjugation. It is the limit of periodic cylinder expectations by the trace argument of §12.4, with a fixed finite product of insertions in place of the two marks. Conditional on the spatial sequence, the time links of each unit interval have the independent-between-intervals laws given by the normalized gauge integral in that kernel. The same formula follows at finite time by disintegration, hence gives the full field limit for continuous local functions. Continuous functions of finitely many slices are uniformly approximated by finite sums of products of continuous single-slice functions.

Take spatial cubes tending to infinity and extract a weak subsequence on the countable link product, extending configurations periodically in space before taking the limit. Compactness follows from compactness of each factor and a diagonal subsequence on a countable dense list of continuous cylinder functions. The limit is translation invariant and has the Wilson local conditional laws. Indeed for any finite link set, the conditional integral of a continuous cylinder function against the Wilson weight of the touching faces is continuous in the finite exterior list, with positive denominator. Its identity against any exterior cylinder test holds in all sufficiently large periodic boxes on these lists, so passes to both limits. These tests determine the conditional laws.

For reflection \(\vartheta\) in time zero, with reversed time links inverted, take continuous cylinder functions \(F\) of the nonnegative half, including the spatial links at zero. The form \((F,G)=\mathbb E[\overline{\vartheta F}\,G]\) is nonnegative: at finite spatial volume the reflected past and future are conditionally independent given the spatial slice at zero and have identical conditional laws after reflection. This follows from reversibility and the symmetry of the time-link densities under interchange and inversion. Thus the form is the pairing of the two conditional means. Similarly \((F,\tau G)\), with \(\tau\) shifting one step into the future, inserts the positive one-step Markov operator between these means. All these identities pass as inequalities to the spatial subsequence. In particular \(0\le(F,\tau F)\le(F,F)\); symmetry follows from reflection and translation. Equivalently the shift descends to a contraction by \((\tau F,\tau F)=(F,\tau^2 F)\le(F,F)\), which follows from the same two-step Markov formula. After quotient and completion this gives a positive self-adjoint \(\mathcal U\), with \(\Omega\) the constant unit vector.

In each finite spatial volume the Markov operator contracts centered means by \(e^{-\gamma}\) by §12.4 and §13. Therefore
\[
        (F,\tau F)-|\mathbb E F|^2
             \le e^{-\gamma}\big((F,F)-|\mathbb E F|^2\big)
\]
passes to every cylinder function in the limit and hence to the Hilbert space. For the centered plaquette at time zero the squared reflection norm is its variance, at most one. Its one-step pairing is at least the rightmost side of (59), since the means and the two fixed local readings converge. This proves (58) and rules out collapse to a vacuum-only transfer. It asserts neither uniqueness among all Gibbs states nor a continuum mass.


### 15. Boundary of the calculation and next decision

**FAILED at SU(2), \(\beta=1\), for the unrestricted proof.** In the normalization of §13 one would have \(\alpha=1/2,\ \lambda=3/2,\ b=1/3\). The first stopped term of (47) with \(m_1=1\) alone would cost \(24\alpha b=4\) against Ricci \(1\). Even eliminating all later terms for free would not fix that estimate. This calculation diagnoses the absolute-value bound, without showing that the true first return is costly or cheap. In §§7–11 the complementary returns at the natural increasing degrees in (41) are still uncontrolled. The difference between that upper and lower degree scale matters, and a factorial tail by itself does not sum the unrestricted inverse.

**ARGUED.** At any fixed rank the interval in (54) stops at a finite bare coupling. Neither (53) nor (58) supplies a comparison between the lattice unit and a fixed physical length under weak-coupling refinement. The Clay problem also asks for all compact simple groups and the required continuum fields. There is no implication from changing the rank along with the cutoff.

**GUESS for the next attack.** Keep the first repeated face as an operator on the remaining three links instead of paying \(m_1\). In the real quaternion normalization on SU(2), for a frozen insertion \(a\) and the same-face height \(h\), integration on the remaining sphere uses
\(\nabla(a\cdot X)\cdot\nabla h=a\cdot b-(a\cdot X)h\) with \(h=b\cdot X\). The identity is just orthogonal tangent projection. The two terms are correlated, and diagonal and mixed entries share \(b\). Sum them as a quadratic form before choosing the next integrating link. The concrete target is a joint estimate for that term and (46) at \(\beta=1\) leaving a positive part of the Ricci budget after completing the square. The path calculation above shows exactly which separate absolute-value payment is already too expensive. Another live direction is to control the effective interactions when the proof is applied at a larger physical lattice spacing. No such bound has been proved here.

### 16. Resumed investigation

**ARGUED.** The incoming version of this file has SHA-256 digest `c5d7c5ae0477fdb4041d9550d2bd2ec83d350919a7d663a9c380293f450591e8`. The first target on resumption is the SU(2) loss at unit coupling. In comparing attempts I will distinguish the entire one-form norm, the sector actually reached by gauge-invariant readings, and the physical transfer. The calculation in §15 only prices a particular absolute sum. I keep the Clay objective. A charge on all microscopic turns at all bare couplings is a stronger intermediate demand than a gap on the physical sector.

#### 16.1 Cut at one conditional degree

**PROVED.** On the original SU(2) field a single test controls the whole tail above it. The test is in the **conditional Wilson inner product**. The estimate below holds for all forms at once, with no spectral projection. It is local in the list of tested links. Its constants are independent of the tested degrees.

Use §2's round metric. Write \(E_i\) for conditional expectation integrating just link \(i\). Its density is proportional to \(e^{t h}\) for a height \(h\) on the unit sphere, \(0\le t\le6\beta\). Write \(P_i^{\le n,\mu}\) for the orthogonal projection in this conditional law onto polynomials of degree at most \(n\) in \(X_i\). Use frame coefficients for a row. Define
\[
 \begin{split}
 f_i&=(\delta_i d_i)^{-1}\delta_i u_i,\qquad E_i f_i=0,\\
 g_i&=(I-P_i^{\le r_i-1,\mu})f_i,\qquad
 m_i=(P_i^{\le r_i,\mu}-P_i^{\le r_i-1,\mu})f_i .
 \end{split}                                                      \tag{60}
\]
Here the inverse omits constants and \(\delta_i\) is the conditional adjoint. Thus for \(u=dF\), \(f_i=F-E_i F\). For general \(u\) the test \(m_i\) still acts on **just the row \(u_i\)**. Its conditional rank is \((r_i+1)^2\), by §5 and surjectivity on gradients of those polynomials. At \(r_i=1\) the equation \(m_i=0\) means exactly
\[
                        E_i[(X_i-E_iX_i) f_i]=0 .
\]
These are four scalar moments. No requirement is made on the rest of the conditional distribution.

On an arbitrary set \(J\) of links choose arbitrary integers \(r_i\ge1\). Define
\[
 A^2=\sum_{i\in J}\|d g_i\|^2,\quad M^2=\sum_{i\in J}\|m_i\|^2,\quad q=\sqrt{Q(u)}.
\]
The derivative in \(A\) is on **all** links. Then
\[
 \boxed{\quad A^2\le C(1+\beta)q A
        + C\beta M(\|u_{\mathcal N(J)}\|+ A) .\quad}               \tag{61}
\]
Here \(\mathcal N(J)\) adds links sharing a face with a member of \(J\). In particular when the single degree is absent on the specified list, there exist \(p_i\in\mathcal P_{r_i-1}(X_i)\) with arbitrary exterior coefficients such that
\[
    \sum_{i\in J}\|u_i-d_i p_i\|^2
                  \le C(1+\beta)^2 Q(u).                          \tag{62}
\]
The conclusion applies to different degrees on different links. It also applies inside a strip with no bound on the size of the response outside it.

**The tilted link.** With \(a=e^{th/2}\alpha\), omitting a common normalization, the conditional one-form energy equals
\[
 \int\big[|\nabla a|^2+(2+t^2|dh|^2/4-th/2)|a|^2\big]\,dX
   =\int\big[|\nabla a-(t/6)\,dh\otimes a|^2+
                       (2+2t^2|dh|^2/9)|a|^2\big]\,dX .            \tag{63}
\]
Indeed expand (1) on this factor, using \(\nabla^2 h=-hI\) and \(\operatorname{div}\nabla h=-3h\). The cross term on the right integrates to \(-th/2\) times the squared length. This gives gap at least 2 on one-forms and, by differentiation of scalar eigenfunctions, on centered scalars. In particular \(\|f_i\|\le\|u_i\|/\sqrt2\). For the projection error \(c_i=u_i-d_i f_i\), we have \(\delta_i c_i=0\) and
\[
                2\|c_i\|^2\le\|(du)_{ii}\|^2 .
\]
Use smooth forms first. At fixed volume the conditional equations are smooth in exterior parameters. For instance add the mean projection to the conditional scalar operator to invert it on the whole space. In each fixed Sobolev order it has bounded inverse gaining two derivatives by compact ellipticity, and smooth dependence follows by the inverse identity and a local Neumann series. The polynomial projections are finite Gram solves with smooth positive definite matrices.

**The error on exterior rows.** Set \(v^i=u-dg_i\), and let \(w^i=P_i^{\le r_i-1,\mu}v^i\) on every row. We claim
\[
                   \sum_{i\in J}\|v^i-w^i\|^2
                              \le C(1+\beta)^2 q^2.              \tag{64}
\]
On the own row use \(p_i=f_i-g_i\) and \(v^i_i=c_i+d_i p_i\). Frame derivatives preserve polynomials of the indicated degree. On \(j\ne i\), for a frame derivative \(D_j\) in one axis put \(b=u_j-D_j f_i\) using that axis component. Then \(v^i_j=b+D_j p_i\). It suffices to control \(b-E_i b\), since \(D_j p_i\) is still a polynomial. For the same axis let \(w_{ij}=d_i u_j-D_j u_i\), part of the curl. We have \(d_i b=w_{ij}+D_j c_i\). Differentiating \(\delta_i c_i=0\) gives
\[
               \delta_i D_j c_i=-\langle d_i D_j S,c_i\rangle .
\]
Thus pairing \(d_i b\) with itself, moving the \(i\)-derivative in the last term, and applying (63) gives
\[
 \|d_i b\|\le\|w_{ij}\|+
          C\beta\,1_{\{i,j\ \mathrm{share\ a\ face}\}}\|c_i\| .
\]
This is a global norm estimate, with the conditional mean subtracted before pairing. The squared sum uses the curl once up to multiplicity and at most 18 neighbours per link. This proves (64). In particular differentiating a conditional mean did not cost a sum over all exterior links.

**One copy of the scalar error.** The bound
\[
                        \Big\|\sum_{i\in J}g_i\Big\|\le C A        \tag{65}
\]
is important. Each \(g_i\) has conditional mean zero at \(i\). For \(i,j\) with no common square, the conditional laws at the two links factor given the rest. Consequently \(E_i,E_j\) commute and
\[
 \langle g_i,g_j\rangle
       =\langle (I-E_j)g_i,(I-E_i)g_j\rangle .
\]
The absolute sum over these pairs is at most \(\sum_{i,j}\|(I-E_j)g_i\|^2\le A^2/2\) by (63). The diagonal and neighbouring pairs cost at most \(19\sum_i\|g_i\|^2\le19 A^2/2\). This proves (65).

**The single surviving degree.** Expand
\[
 A^2=\operatorname{Re}\left[
       \left\langle\sum_i g_i,\delta u\right\rangle
       -\sum_i\langle dg_i,v^i-w^i\rangle
       -\sum_i\langle g_i,\delta w^i\rangle\right].
\]
The first two terms cost at most \(C(1+\beta)q A\) by (64)–(65). In the last term the Haar divergence of \(w^i\) and the drifts of faces disjoint from \(i\) are polynomials of degree at most \(r_i-1\) in \(X_i\). They vanish in the pairing. Each remaining drift has degree at most \(r_i\), since \(D_j h_p\) is linear in \(X_i\) also for \(j=i\). Hence **the pairing is unchanged on replacing \(g_i\) by \(m_i\)**. These drifts have size \(C\beta\) on a list of bounded incidence. The sum of the squared local norms of \(w^i\) on these lists is bounded by \(C(\|u_{\mathcal N(J)}\|^2+A^2)\) by contraction. This gives (61) and then (62) by the own-row formula. The cancellation is exact even for a highly tilted link.

For form-domain inputs use smooth approximation. At fixed volume and degrees the potentials and projections are continuous in the needed first derivative norms. More explicitly the own derivative of \(f_i\) is bounded by the input, and the estimate on \(b-E_i b\) bounds the centered exterior derivatives. Their conditional means follow from differentiating \(E_i f_i=0\), giving \(E_i D_j f_i=E_i[f_i D_j S]\). Differentiating the finite Gram solves then gives continuity with constants allowed to depend on that volume and the degrees. The estimates themselves have no such dependence.

As a check on the mechanism, for a gradient one can start directly from \(g_i=F-P_i^{\le r_i-1,\mu}F\). The error (64) vanishes identically. In \(\langle g_i,L P_i^{\le r_i-1,\mu}F\rangle\) only the same single conditional degree survives, while \(\langle \sum_i g_i,L F\rangle\) is controlled by (65). This calculation avoids all one-form projection errors.

#### 16.2 Consequences for one direction and for a single scalar test

**PROVED.** In (28) one may replace the pair of Haar costs by the **one** squared norm \(\|m_i\|^2\) of (60), for any choices \(1\le r_i\le M_0\). Indeed if the new right side tends to zero on unit vectors, (61) gives \(A\to0\), so \(u_i=d_i p_i+o(1)\) in summed norm. Here \(\deg p_i<r_i\). One-link comparison at bounded coupling shows that both Haar degrees \(r_i,r_i+1\) are small. Apply (28). This works with only one direction constrained. The proof at this point is qualitative for general choices of bounded degrees.

In fact **one scalar per exterior configuration** suffices. Fix any unit real Haar harmonic \(b_i\) of exact degree \(r_i\), independently on each listed link. The new test is
\[
               T_i u_i=\int b_i(X_i)\,m_i(X_i)\,dX_i              \tag{66}
\]
with Haar integration, after the conditional solves (60). This is bounded as a map to the exterior marginal at fixed \(\beta\), uniformly in the degree by one-link comparison. It has rank one for each exterior configuration. Indeed, applied to the gradient of \(b_i\), it returns one since subtracted lower polynomials pair to zero.

Here are details of the gauge argument, including what happens to non-invariant intermediate rows. Let \(\mathcal G\) be full vertex gauge averaging by isometric pullback on forms. Then
\[
                    \|(I-\mathcal G)u\|^2\le16\,Q(u).              \tag{67}
\]
The compact gauge action commutes with \(H\). On a finite-dimensional eigenspace having nontrivial action, some circle of unit-axis rotations at a vertex acts nontrivially since these circles generate the group. Choose a complex weight vector \(v\) in the eigenspace for a nonzero integer frequency. Such a vector exists by diagonalizing the skew generator of the period-\(2\pi\) unitary action. Its field generator \(Z\) has length \(\sqrt8\), moving exactly the eight incident links at unit speed. Thus
\[
 \|v\|^2\le |\langle v,\mathcal L_Zv\rangle|
   \le\sqrt8\|v\|(\|\delta v\|+\|dv\|)\le4\|v\|\sqrt{Q(v)}
\]
by \(\mathcal L_Z=d i_Z+i_Zd\), using the contraction norm on exterior forms. Sum the eigenvalue bound on the non-invariant subspace. This argument has no dependence on the count of vertices or the coupling.

For an invariant form \(v\), the scalar \(m_i\) is invariant under joint transformations of the link and exterior. Both conditional projections and the potential solve commute with these transformations by uniqueness. Its degree-\(r_i\) Haar component, viewed as a vector depending on the exterior, therefore has second moment matrix proportional to the identity. The two endpoint actions are independent left and right translations, the exterior marginal is invariant, and the exact scalar degree is irreducible for this product. In §5's matrix basis an operator commuting with the left rotations is scalar on the first index in each block of the second index, by irreducibility there, and commuting with the right rotations makes the remaining matrix scalar as well. Since \(m_i\) is conditionally perpendicular to lower polynomials, its actual squared norm is bounded by that of its top Haar part in the actual law, by least squares. One-link comparison now gives
\[
             \|m_i(v)\|^2\le e^{12\beta}(r_i+1)^2\|T_i v_i\|^2 .   \tag{68}
\]
If the (66) costs and \(Q(u)\) tend to zero, (67) and boundedness of the tests give vanishing (66) costs on \(v=\mathcal G u\). Apply (68) and the preceding result on \(v\), and use (67) once more. This proves (28) with just (66). In particular the intervening solve with these scalar equations need not itself preserve the gauge action.

Consequently §10.4 applies verbatim in both splits with the constraint \(T_i y_i=0\) on just one direction. The restricted inverse admits all but one conditional scalar component per tested link. The choices of degree, harmonic and linkwise assignment can change at every visit, within the fixed bound on degrees. The free singlet in §7.2 has zero row in direction 1 and so passes every such homogeneous test there. It still uses order \(s^2\) returns. We have charged this part at \(\beta=1\) and at every other fixed positive coupling while allowing all high degrees. We have not bounded the sum with an unrestricted number of the removed components.

### 17. The leading constant in the degree window

**PROVED.** For the partition of §7 the factor \(g_n\) in (14)–(15) can be taken to be
\[
 \boxed{\quad g_n=\exp[-C(\beta+n+1)](1+(n+1)/\beta)^{-2(n+1)}
               \quad(\beta\ge1,\ n\ge1).\quad}                   \tag{69}
\]
For fixed \(0<\beta<1\) replace the exponential by \(\exp[-C_\beta(n+1)]\). This holds both for the original degree cutoff and for the larger admissible space in which **only** \(m_i=0\) is imposed on the covered links of \(Y\), with arbitrary \(1\le r_i\le n+1\). Here use (60), with all its \((r_i+1)^2\) scalar coefficients. The scalar refinement (66) above is qualitative. The exponent in (69) will put the two ends of (41) at the same leading constant. The improvement needs both a different norm on the spinors and a count of the derivatives per **total degree gained**.

#### 17.1 A norm in which the four rises cost a constant

Orient each chosen square by taking inverses as needed in its four scalar quaternion coordinates. Restrict its homogeneous harmonics as in §5 to \(X_l=p_l q_l^t\), \(1\le l\le4\). In each of the eight two-component spinors give the first variable weight 1 and the second weight \(1/4\). Give a monomial the product weight with multiplicity. On coefficient vectors use the Euclidean norm after multiplying each entry by its weight. Distinct monomials are orthogonal. On degrees through \(n+3\) per link this norm and its dual differ from the corresponding Haar norms by factors at most \(\exp(C(n+1))\) in either direction. In fact on one link the normalized symmetric-power entries restrict to the ordinary monomials times \(\binom l a^{1/2}\binom l b^{1/2}\), with \(a,b\) the two second-coordinate exponents. Their Haar squared norm is \(1/(l+1)\). We will pay conversion at the ends only.

Multiplication by \(h_p\) followed by four rises is multiplication in these coordinates by
\[
                P=\tfrac12\prod_{j=1}^4(q_j^t p_{j+1}),
                          \quad p_5=p_1 .
\]
The leading monomial with only first coordinates shifts the entire array isometrically with factor \(1/2\). The sum of the operator norms of all the other monomial shifts is at most \(((1+1/16)^4-1)/2\). Consequently \(R_{\mathbf d}\) of §5 has a left inverse of norm at most 3, independently of the degrees, since \((2-(17/16)^4)/2>1/3\). Take the inverse on its image after orthogonal projection in this norm.

Both components of multiplication by a matrix entry on a link, raising and lowering, have bounded norms. Raising is a monomial shift. Lowering is the **Haar** adjoint of raising by the conjugated entry, which is another signed entry in these coordinates. The Haar squared norm of the monomial of bidegree \((l,l)\) with second exponents \(a,b\) is
\[
                    [(l+1)\tbinom l a\tbinom l b]^{-1}.
\]
The ratio after a raising shift to the old squared norm is at most one by the binomial formula. Thus the coefficient of the reverse shift has magnitude at most one before reweighting, and each weight ratio for this single step is bounded by 16. Frame derivatives on scalar degree \(l\) have norm at most \(C(l+1)\) in our norm. They are infinitesimal left or right actions on one spinor, replacing one variable at a time by a linear combination with bounded coefficients. Each monomial has a bounded number of destinations and predecessors with bounded weight ratios. This also proves the assertion after orientation reversal. When dealing with one-form entries keep the original frames throughout. Inversion changes the scalar differential from one invariant side to the other with a sign. These estimates handle the coefficients of \(D_j h_q\) as well, since they are still linear in each touched variable.

#### 17.2 Projecting the entire vector before descending

Use \(N=n+1\), \(Z=C_0\sqrt{N(N+\beta)}\), and \(D_*=1+N/\beta\) for \(\beta\ge1\). All constants below are absolute for this range. Use the fixed positive coupling version for \(\beta<1\) by increasing constants depending on \(\beta\). Use the squares of directions 12 and 13 lying entirely in \(Y\), as in §7, sufficient to cover \(Y\). For each square \(p\) work in the probability \(\mu_p^\circ\) with all faces meeting its four links removed. This gives Haar on the square and an exterior probability. It and \(\mu\) have density ratios at most \(e^{C\beta}\) in both directions. The cost of this comparison will also be paid only at the ends.

Let \(u\) satisfy either restriction in (69), and \(q=\sqrt{Q(u)}\). If a Haar degree on the square exceeds \(n\), the projection of \(u\), **including all exterior rows**, costs at most \(e^{C(1+\beta)}q\) in the summed norm over squares, rows and such orthogonal degrees in \(\mu_p^\circ\). For the conditional test, (62) and (64) give this directly. In fact \(u=dg_i+w^i+(v^i-w^i)\), with \(w^i\) low in \(i\) and the other two arrays small in the summed norm by (61), (64). Each link occurs on a bounded number of chosen squares. For the original cutoff, the projection above \(n\) of \(u_i\) vanishes, and \(D_i\) of the same projection on every other row equals the projection of the corresponding mixed curl by (10). Use the Haar gap in \(i\), then bounded incidence and the density comparison. Taking the union over the four possible bad coordinates costs only a constant. In particular the original cutoff need not imply the conditional equations exactly.

For each separate degree tuple \(\mathbf d\ne0\) take the scalar square potential \(f_{\mathbf d}\) of the inside rows of the projected vector, by Haar divergence and division by \(\sum_j\lambda_{d_j}\) as in §10.3. With the original frame convention,
\[
                 P_{\mathbf d} u=d f_{\mathbf d}+e_{\mathbf d},
       \qquad \sum_{p,\mathbf d\ne0}\|e_{\mathbf d}\|_{\mu_p^\circ}^2
                                     \le e^{C(1+\beta)} q^2 .      \tag{70}
\]
Here \(P_{\mathbf d}\) is the simultaneous Haar projection on the four links. For the inside rows the orthogonal remainder is coclosed on the Haar square, so (1) there bounds it by the inside curl. For an exterior row apply the same potential operator to the mixed curl on the four inside indices and that row. Its norm is at most \(1/\sqrt3\) on positive tuples and it commutes with that exterior derivative. Orthogonality on the four links and bounded incidences of each curl entry prove the sum. Also the constant tuple on the inside rows is small by integrating the within-link bracket identity of §9.1. In particular \(f_{\mathbf d}\) for any tuple having a degree above \(n\) has the same small bound by the preceding paragraph and the norm of the potential map.

Use exterior derivative arrays and the test norm \(\max_{j\le s}Z^{-j}\|J_j^{\rm out}h\|\) for \(s\le 10N+20\), squared summation inside each norm over the squares and coefficient labels. Coefficient vectors are tested in the dual of §17.1's norm with the ordinary coefficient pairing. The exterior scalar operator \(L^\circ_{\rm out}\) costs at most \(C Z^2\) from test order \(s+2\) to \(s\), also on the adjoint side. Indeed the argument of §3 uses the order-zero divergence bound and the scaled commutator bound \(C(1+\beta)s(1+C/Z)^s\), now at most \(C Z^2\) since \(s=O(N)\), \(Z\gtrsim N\) and \(Z^2\gtrsim (1+\beta)N\). The divergence bound uses (1) with the removed faces absent, which can only decrease the absolute row-sum estimate. A prescribed exterior derivative or its adjoint costs \(CZ\) from \(s+1\) to \(s\). For the adjoint use the squared single-derivative identity in §4 at order zero and commute the \(j\) free derivatives through. Each bracket with a frame derivative costs one derivative with bounded same-link choices. Commuting through the drift multiplier costs at most \(C(1+\beta)j(1+C/Z)^j/Z\) in the scaled norm by the product rule with at least one derivative on that multiplier. Both costs are \(O(Z)\). Multiplication by a bounded local matrix entry of a face costs \(C\) by the same product rule. These bounds are uniform in the test order in the indicated range. Taking \(C_0\) sufficiently large also gives \(\|J_s z\|\le Z^s\|z\|\) on the full one-form band \(H\le1\), for \(s\le10N+20\). To check it use (29)'s induction before replacing the coefficients by fixed-order constants. The commutator and differentiated zero-order terms cost \(C(1+\beta)(s+1)(1+C/Z)^s Z^s\) assuming the bounds through \(s\). The constant frame term costs \(C A_{s+1}\), where \(A_j\) is the unit-band supremum. Thus
\[
 A_{s+1}^2\le Z^s\big[(1+C(1+\beta)(s+1)(1+C/Z)^s)Z^s+C A_{s+1}\big].
\]
This closes the induction by increasing \(C_0\). The estimates apply componentwise in the weighted coefficient arrays without any conversion to Haar in intermediate steps.

#### 17.3 Tracking the total degree

Test the equation for \(\delta u\) at output degree \(\mathbf d+\mathbf1\) for \(1\le m=|\mathbf d|\le4n,\ d_j\le n\). Substitute (70). All constant-tuple exterior terms disappear, since other faces touch at most one square link and \(h_p\) has no derivative on exterior links. The equation is
\[
           \beta m R_{\mathbf d} f_{\mathbf d}
            + \sum_{\mathbf e} A_{\mathbf d\mathbf e} f_{\mathbf e}
                         = b_{\mathbf d}.                         \tag{71}
\]
The first term is (7). The right side contains the projected scalar error and the divergence terms on \(e\). Its tested bound at order 1 is \(e^{C(N+\beta)}q\). For the latter terms move exterior divergence onto the test as a full gradient and put the local drift back as a bounded multiplier. Inside derivatives cost \(CN\). For the scalar error \(\delta u\), choose one positive output link, and write the projection using \(\Delta_i/\lambda_{d_i+1}\) on that degree. Move one derivative onto the Haar polynomial test. After conversion to \(\mu\), collect the **remaining** derivatives on \(\delta u\) against a single array indexed by their link and axis, and take its weighted divergence. Each link is chosen by at most six squares. The test after conversion has first derivative norm bounded by \(e^{C(N+\beta)}\) times its order-1 test norm, by the finite-degree bound, the local density ratio and its first derivative, and Cauchy–Schwarz over the polynomially many labels. The divergence estimate of §3 proves the assertion with just one copy of \(\|\delta u\|\).

Here are all the other inputs in (71), with their costs **after** left inversion of the leading term. In the table \(\ell=|\mathbf e|-m\), and a cost with \(j\) derivatives maps tests of order \(s+j\) to order \(s\).
 
| Term | \(\ell\) | Cost | \(j\) |
|---|---:|---:|---:|
| Other choices of signs of the four degree changes at \(p\) | \(2,4,6,8\) | \(CN/m\) | 0 |
| A different touching face | \(3,5\) | \(CZ/m\) | 1 |
| Haar square Laplacian and \(L^\circ_{\rm out}\) | \(4\) | \(CZ^2/(\beta m)\) | 2 |

For the first line the four derivative terms act by one frame derivative and a bounded polynomial multiplier, with the indicated signs of the shifts. The coefficient before division is at most \(C\beta N\) by §17.1. For the second line one degree changes by one. An exterior derivative on the potential costs \(CZ\), and an inside one costs \(CN\). For the last line the tuple is unchanged at the output and \(\sum\lambda_{e_j}\le CN^2\). The exterior estimate is §17.2. Each tuple has boundedly many neighbours in these operations in either direction. Inverses for distinct tuples are block diagonal in our norm. This verifies all costs also for the transposed operations on the summed test arrays.

Descend by substitution until every term is an error or has some input degree above \(n\). Equivalently start at the desired low total and follow increasing totals on the test side. At most \(4n+1\) steps occur and the total order consumed is at most \(8N+2\). For each path the factors \(CN/m\) cost at most \(e^{CN}\) together, since the positive \(m\)'s strictly increase and \((CN)^a/a!\le e^{CN}\). The additional factors in line two cost at most \((C\sqrt{1+\beta/N})^{4N}\le e^{C(N+\beta)}\). In line three the additional factor is \(C D_*\). There can be at most \(N\) such steps since each increases the total by four and each nonterminal total is at most \(4n\). There are at most \(C^{4N+1}\) choices of term types and shifts. Terminal degrees are at most \(n+2\) on each link and are paid in the norm of §17.1 using (70) and the high-tuple bound, at cost \(e^{C(N+\beta)}q\). Thus the tested bound for the collection of potentials at order \(8N+4\) is
\[
                    e^{C(N+\beta)}D_*^N q .                       \tag{72}
\]
This is where the factor \(N\) in the exponent of \(D_*\) comes from. A cost of two exterior derivatives at every increment by one would not give it.

**Back to the real field.** For \(\|u\|=1\) put \(z=1_{[0,1]}(H)u\). Then \(\|u-z\|\le q\). We claim
\[
                    |\langle u_Y,z_Y\rangle_\mu|
                          \le e^{C(N+\beta)}D_*^N q.              \tag{73}
\]
Choose a single covering square for each \(Y\) row, with multiplicity at most four per square. The constant and high tuple terms and (70)'s error use the direct norm bounds. For the low tuples use (72) on the inside derivatives of the potential, moving these derivatives to the coefficient maps at cost \(CN\). To see the test norm, multiply \(z\) by the density ratio \(d\mu/d\mu_p^\circ\), then Haar-project on the inside variables. The density ratio has derivative arrays of order \(s\le10N+20\) bounded pointwise by \(e^{C(\beta+N)} Z^s\). Indeed expand the exponential of the sum of the bounded list of face terms. An order-\(a\) power after extracting \(\beta^a\) has derivative arrays bounded by \(C^a(Ca)^s\) for \(a\ge1\), using the product rule on \(a\) factors. Use \(a^s\le s! e^a\) in the series and \(C^s s!\le e^{CN} Z^s\). Normalization costs at most \(e^{C\beta}\). The product rule with the band estimate in §17.2 costs at most a further \(2^s\). The varying square measures are compared to \(\mu\) once, before summing on the designated rows of \(z\), and converting the final Haar tests to the dual coefficient norm costs at most \(e^{CN}\). This proves (73). All comparisons involving exponentially many powers of the tilt have thus been avoided in the descent.

Finally \(Q(x),Q(y)\ge c\beta^{-1}\|x\|^2,c\beta^{-1}\|y\|^2\), respectively, for the two parts of \(u=x+y\) by (5). Unless \(q^2\ge c/(2\beta)\), the mixed term bound forces \(\|y\|\ge c'/\beta^2\). Use \(\|y\|^2\le|\langle u_Y,z_Y\rangle|+q\) in (73). This gives \(Q(u)\ge e^{-C(N+\beta)}D_*^{-2N}\). By \(H_{\rm diag}\le H+C\beta I\) the relative estimate costs just another polynomial, absorbed by changing \(C\). The two-block proof of (14) gives (69). At fixed \(\beta<1\) use (5)'s fixed-coupling version and enlarge the constant as stated. For form-domain inputs (70)–(71) hold distributionally by first-derivative approximation. Their bounds use only \(q\), (61)–(64) and the actual tail condition on the input. Equivalently pass the identities degree by degree first, then apply the bounds. No approximation preserving a field-dependent projection is needed.

In particular for the original cutoff the proven cost at fixed \(\beta\) is at least \(\exp[-2n\log n-O_\beta(n)]\) per return in (14). This is a lower bound on the deficit. The calculation supplies no matching upper bound on the deficit without evidence of an actual slow mode.

### 18. The upper bound with growing coupling

**PROVED.** Write \(b=1+\beta\), independent of the \(b\) used in §12. For \(\beta\ge1\), all \(n\ge C_0 b\), and the original cutoff inverse of §7,
\[
 \boxed{\quad V_n\le {C b\over n^2}(I-R)
                  + e^{C b}\left({C b\over n}\right)^{2n} I .\quad} \tag{74}
\]
All constants are independent of periods, \(n,\beta\). This avoids a coupling-dependent constant raised to the \(n\)-th power in (37) other than the displayed \(b^n\). The first term also has no exponential dependence on \(\beta\). In this section the cutoff concerns the row's own **Haar degree**, with arbitrary exterior dependence.

#### 18.1 Entire low band

Let \(\mu_i^\circ\) omit all six faces through \(i\), and put \(S_i=S-S_i^\circ\) for the removed action. As in §11 write \(B_i^r\) for the whole-vector Haar projection onto degrees at least \(r\) there. The projection commutes with the one-form operator \(H_i^\circ\) of the removed law. Indeed link \(i\) is then free Haar, the frame derivatives and brackets preserve its degrees and all other coefficients are independent of it. We prove
\[
 \left[\sum_i\left(\|B_i^r z\|_\mu^2+\|J_1 B_i^r z\|_\mu^2\right)\right]^{1/2}
     \le e^{C b}\,{(C b)^r\over r!}\,\|z\|_\mu ,
                   \qquad z=1_{[0,b]}(H)z,\quad r\ge1 .            \tag{75}
\]

Work first with \(\mu_i^\circ\) on the left. For \(r\ge1\) let \(A_r\) be the supremum over the unit ball in that band of the square-sum norm of the arrays
\((r B_i^r z,J_1 B_i^r z)_i\) under the respective removed laws. It is at most \(e^{C b}\) for \(r\le C_1 b\) with any fixed \(C_1\). In fact Haar projection of positive degrees there costs one derivative in \(i\), and commutes with every frame derivative. Convert to \(\mu\) after this derivative, and sum using \(\|J_1 z\|\le C\sqrt b\) and \(\|J_2 z\|\le C b\). These follow from (1), the frame equation for \(Lz\) in §2 with \(\|Hz\|\le b\), and the second derivative estimate of §4.

For \(r>C_1 b\) sufficiently large the removed form on \(v=B_i^r z\) is at least \(c(\|J_1v\|^2+r^2\|v\|^2)\) in that law. This follows from (1), absorbing the bounded frame connection and \(Cb\|v\|^2\) in the Haar derivative lower bound \(r^2\|v\|^2\). The difference \(P_i=H-H_i^\circ\) has only first and zero order terms of size \(Cb\), involving the bounded list of touching faces. The first order acts on all rows but differentiates only that list. Every coefficient has degree at most one in link \(i\), including the connection multiplier of the drift. Consequently
\[
           H_i^\circ B_i^r z=B_i^r H z-B_i^r P_i B_i^{r-1}z .
\]
Pair with \(B_i^r z\) and sum over \(i\) in the removed norms. The two right-hand arrays before pairing cost at most \(b A_r/r\) and \(C b A_{r-1}\), respectively, because \(H z\) is in the same band and \(B_i^r\) is orthogonal in the removed law. The pairing vectors cost at most \(A_r/r\). Taking suprema gives
\[
             c A_r^2\le (A_r/r)(b A_r/r+C b A_{r-1}).
\]
Absorb the first term and iterate \(A_r\le(Cb/r) A_{r-1}\). The starting interval costs at most \(e^{Cb}\) after increasing \(C\) in \((Cb)^r/r!\), since \(r!\le r^r\). One final conversion back to the weighted norm proves (75). In particular there is no additive error proportional to \(Q(z)^{1/2}\) in this band estimate.

#### 18.2 Approximation at energies above the band

Let \(h\) be a unit input to the return, and define \(x,y,u,t\) as in §11.2. Here \(\|u\|\le C\sqrt b\) by (5) and the two diagonal energy bounds. Put \(z=1_{[0,b]}(H)u\) and \(w=u-z\). Then
\[
 \|w\|\le t/\sqrt b,\qquad \|J_1 w_Y\|\le Ct,\qquad
                         \|J_2 w_Y\|\le C\sqrt b\,t.               \tag{76}
\]
Indeed \(Q(w)\le t^2\) and (1) give the first derivative bound, and
\(D w_Y=-K w_X-(Hz)_Y\) costs at most \(C\sqrt b\,t\). Use (1)'s frame equation on the compressed block and the scalar second derivative inequality as in §11.2. There is no second derivative claim here for \(w_X\).

We construct an approximant to \(v=w_Y\) in \(\mathcal Y_n\) with error at most \(C\sqrt b\,t/n\) in \(D\) energy norm. Sharp unweighted projection followed by density comparison would be too costly. In row \(i\) conjugate by \(a_i=e^{-S_i/2}\), using the measure \(d\nu_i=a_i^{-2}d\mu\) on the conjugated side. It is a constant times \(\mu_i^\circ\), so Haar projections are orthogonal. Denote by \(P\) the Haar multiplier that is 1 through \(\lfloor n/4\rfloor\), 0 from \(\lfloor n/2\rfloor\) up, and affine between them. This definition is used separately at the respective \(i\). First approximate by \(a_i^{-1}P(a_i v_i)\).

For any array \(f\) on rows \(i\), also with extra derivative labels,
\[
 \sum_i\|D_i(a_i f_i)\|_{\nu_i}^2
               \le C\big(\|J_1 f\|_\mu^2+b\|f\|_\mu^2\big).        \tag{77}
\]
Indeed \(D_i S_i=D_i S\). Integrate the divergence in link \(i\) of \(|f_i|^2 e^{-S}\nabla_i S\) against Haar. The scalar trace Hessian costs \(C b\), and the cross term is absorbed by half the integral of \(|D_i S|^2 |f_i|^2\) and twice the derivative square. This proves (77). It requires the derivative in the conjugated link only.

By (77) and the Haar derivative gap above \(n/4\), the errors \(a_i^{-1}(I-P)(a_i v_i)\) cost \(Ct/n\) in summed norm. Substituting \(J_1 v\) in place of \(v\) costs \(C\sqrt b\,t/n\). On differentiating the first error, the only further terms are conjugated commutators of \(P\) with the multipliers \(D_j S_i/2\), since frame derivatives commute with \(P\). Their norm before conjugation in \(\nu_i\) is at most \(Cb/n\), and they take inputs only above degree \(n/4-2\). Indeed multiplication moves the degree by one, the adjacent multiplier weights differ by \(C/n\), and the two shifts separately have norm bounded by the multiplier sup norm by orthogonality of distinct input and distinct output degrees. Only boundedly many \(j\) occur per \(i\). Thus their summed cost is at most \(C b t/n^2\) by (77), absorbed in \(C\sqrt b\,t/n\).

Finally replace \(a_i^{-1}=e^{S_i/2}\) by its Taylor polynomial through \(\lfloor n/2\rfloor\) in \(S_i/2\). This makes the approximant degree at most \(n\). The relative error multiplier \(1-a_i\,\mathrm{Taylor}_{\lfloor n/2\rfloor}(S_i/2)\) and its first derivative array are at most \(e^{-n}\) for \(n\ge C_0 b\) with \(C_0\) sufficiently large. Indeed \(|S_i/2|\le3\beta\), its derivative array is \(O(b)\), and the exponential tail from order \(k\) is bounded by \(e^{3\beta}(3\beta)^k/k!\), using order \(k-1\) for the derivative. Use \(k!\ge(k/e)^k\) and enlarge \(C_0\). The untruncated approximant already has norm at most \(Ct/\sqrt b\) and derivative norm \(Ct\) by (76) and the error bounds just proved. Thus Taylor replacement preserves the bounds. By (1) the \(D\) energy norm of the final error is at most \(C\sqrt b\,t/n\).

For \(z_Y\) simply truncate the own rows at \(n\) after applying (75) with \(r=n+1\), and use (1). The error in energy norm is at most \(e^{C b}(Cb/n)^n\). Both approximants can be added. The best-approximation identity of §11.2 and \(t^2=\langle h,(I-R)h\rangle\) prove (74).

#### 18.3 A length interval without the logarithm

**PROVED.** Let \(0\le U\le R<I\) be the cutoff and true returns. Suppose \(V=R-U\le a(I-R)+d I\). The normalized marks \(s_F,s_G\) satisfy §11.3's source condition for \(W=U,R\). Then
\[
 \sum_{\lceil k/2\rceil\le l\le k}
       |\langle s_F,(R^l-U^l)s_G\rangle|\le C(a+kd) ,
                                      \qquad k\ge 2 .              \tag{78}
\]
The estimate is absolute in the lengths and uses no commutation of the two returns.

Here are details. Write \(X_j=V^{1/2}W^j s\) with either choice of \(W,s\). On any interval \(J\subset[0,k]\) of integers and for arbitrary complex coefficients of modulus at most one,
\[
 \Big\|\sum_{j\in J}\epsilon_j X_j\Big\|\le C(\sqrt a+\sqrt{kd}).
\]
Indeed factor \(s=(I-W)^{1/2}h,\ \|h\|\le1\) and bound the scalar multiplier of the sum by \(\min(k+1,(1-\lambda)^{-1})\). Use \(V\le a(I-W)+dI\). Also for \(k/8\le j\le k\),
\[
 \|X_j\|\le C(\sqrt a+\sqrt{kd})/k,\qquad
 \|X_{j+1}-X_j\|\le C(\sqrt a+\sqrt{kd})/k^2 .
\]
Use the same estimate with multipliers \(\lambda^j\) and \((1-\lambda)\lambda^j\), maximizing \((1-\lambda)^c\lambda^j\le C_c(j+1)^{-c}\).

Telescope as in (40). For a fixed \(l\), split \(i+j=l-1\) into \(i\ge j\) and \(j>i\). For \(k\ge8\) the larger index is at least \(k/8\). In the sum of the pairings of \(X_i\) for \(R,s_F\) and \(X_j\) for \(U,s_G\), take partial sums on the short side and differences on the long side. The endpoint product and at most \(k\) difference products cost at most \(C(a+kd)/k\). The other half has the same bound. Sum over \(l\). For \(2\le k<8\) use the first estimate on the finitely many individual factors. This gives (78).

#### 18.4 Where a surviving signal would have to go

Write \(L_k=\log k\) **in this subsection**, and define \(s=s(k,\beta)>0\) by
\[
                      2s\log(1+s/\beta)=L_k .                   \tag{79}
\]
The left side is continuous and strictly increasing from zero to infinity. If \(1\le\beta=o(L_k)\), then \(s/\beta\to\infty\), \(s=o(L_k)\), and \(s\to\infty\). For fixed \(0<\beta<1\) these conclusions hold as well.

**PROVED.** For such couplings there exists an absolute \(A_0\) (allowed to depend on a fixed \(\beta<1\)) such that with
\[
 n_-=\left\lfloor s-{A_0s\over\log(1+s/\beta)}\right\rfloor,\qquad
 n_+=\left\lceil s+{A_0s\over\log(1+s/\beta)}\right\rceil ,
\]
one has, uniformly in the box and centered unit marks of §7,
\[
 \begin{split}
 \sum_{l\ge\lceil k/2\rceil}|\langle s_F,U_{n_-}^l s_G\rangle|
        &\longrightarrow 0,\\
 \sum_{\lceil k/2\rceil\le l\le k}
       |c_l-\langle s_F,U_{n_+}^l s_G\rangle|&\longrightarrow 0 . \tag{80}
 \end{split}
\]
Indeed the derivative of the left side of (79) in \(s\) is \(2\log(1+s/\beta)+2s/(s+\beta)\). Throughout this window it is asymptotic to \(2\log(1+s/\beta)\). The extra one in \(N=n+1\) in (69) costs \(o(s)\) in the exponent. Thus \(k g_{n_-}\ge e^{c s}\) for sufficiently large \(A_0\), by (69). Summing the geometric series costs at most \(g_{n_-}^{-1}\exp(-k g_{n_-}/2)\), which tends to zero since \(\log k=O(s\log(1+s))\) for this range. The same argument applies to the single-degree restriction of (69), or its ordered variants with changes on each visit and the stated sparse exceptions in (15).

On the other side use (74) and (78). The \(a\) term is at most \(C b/n_+^2\); the \(kd\) term has logarithm at most
\[
        \log k-2n_+\log(1+n_+/\beta)+O(n_++\beta).
\]
For large \(A_0\) this is at most \(-c s\). At fixed \(\beta<1\) use (37) and the factorial inequality instead. This proves (80).

In particular the signed signal in this length interval equals the difference of the two restricted signals to vanishing absolute error as in (41). At fixed coupling the center is
\[
 s={\log k\over2\big(\log\log k-\log\log\log k+O_\beta(1)\big)} .
\]
This follows by inserting \(s\sim\log k/(2\log\log k)\) into the logarithm in (79), the first equivalence following by monotonicity and substitution of fixed multiples. Thus **both leading constants in (41) are \(1/2\)** and the relative width here is \(O_\beta(1/\log\log k)\). This is the scale of the degree, twice the spin. In the free example the whole surviving component already lies below the lower bound. Statements (80) concern the original, nested energy solves, and the difference between them includes arbitrarily many visits within the window. No lower bound on the actual Wilson covariance is being inferred.

An unconditional rate for the upper truncation remains at larger \(\beta\). If \(1\le\beta\le A_1\log k\), then \(n=\lceil C_{A_1}\log k\rceil\) makes the right side of (78) with (74) tend to zero. Increase \(C_{A_1}\) until \(n\ge C_0 b\) and \(k e^{C b}(Cb/n)^{2n}\le k^{-1}\), possible by taking logarithms. For general bounded ratios \(\beta/\log k\) the matching lower leading constant in (80) has not been proved.

### 19. Lower bound when the coupling itself is of order \(\log k\)

**PROVED.** The additional loss \(e^{C\beta}\) in (69) can be avoided when \(N=n+1\le 1+\beta,\ \beta\ge1\). In this range, on §7's partition, take
\[
 \boxed{\qquad g_n=\exp\{-C N[1+\log(1+\beta/N)]\} .\qquad}       \tag{81}
\]
This holds for the full polynomial cutoff and for **either** (60) or the single scalar (66) set to zero on every link of \(Y\), with \(1\le r_i\le N\). Constants in (81) can differ between these statements. The argument uses a local fit of the entire vector at its sampled value and polynomial continuation of **identities**, with no continuation of the unknown solution.

#### 19.1 Local fit on a sphere

Put \(\eta=N/(10(N+\beta))\), and write \(D_\eta=(C/\eta)^{CN}\) for a factor whose absolute constants may increase. This absorbs any fixed power of \(N+\beta\), since \(N+\beta=N/(10\eta)\). It may be paid a fixed number of times, not once per degree. Use a smooth radial density \(\rho_Z(Y)\) in a ball of radius \(\eta\) on the unit three-sphere. Take a fixed smooth cutoff of the squared distance divided by \(\eta^2\), equal to one on the half-radius ball, supported inside the unit scaled ball, and normalize its Haar integral. The density is symmetric in its arguments, is at least \(c\eta^{-3}\) on the half ball, and its derivatives of orders \(j\le2\) cost \(C\eta^{-3-j}\) there and on its support as upper bounds. These follow from the polar volume and smoothness of squared distance in a fixed coordinate ball.

For any polynomial of degree at most \(N+2\),
\[
      \|p\|_\infty\le D_\eta\|p\|_{L^2(\rho_Z dY)} .               \tag{82}
\]
For a proof let \(d=N+2\) and restrict to the great circles starting at \(Z\). In the direction \(\omega\) the restriction is a trigonometric polynomial of degree at most \(d\). Multiply by \(e^{\mathrm i d t}\) to get a polynomial in \(e^{\mathrm i t}\) of degree at most \(2d\). In \([\eta/4,\eta/2]\) take \(2d+1\) evenly spaced disjoint subintervals of length \(c\eta/d\), with gaps at least that length, and choose a point of no more than mean square in each. The Lagrange denominator at point number \(j\), starting from 0, is bounded below by \((c'\eta/d)^{2d} j!(2d-j)!\), by the chord lower bound. Each numerator is at most \(2^{2d}\). Summing with \(\sum_j 1/(j!(2d-j)!)=2^{2d}/(2d)!\) and using \((2d)!\ge (2d/e)^{2d}\) bounds the full-circle supremum by \((C/\eta)^{C d}\) times the normalized interval root mean square. Integrate in \(\omega\), using the polar weight \(\sin^2 t\) and the lower density on the interval. This gives the global Haar \(L^2\) estimate. To pass to the supremum, use the reproducing kernel diagonal, constant by translation and equal to the dimension \(\sum_{l\le d}(l+1)^2\) by integration. This proves (82). It tensorizes on four variables by successive application or the tensor Gram matrix.

In particular for each polynomial coefficient functional of Haar norm one, there is a polynomial \(\chi_Z\) representing it against \(\rho_Z dY\), with its global norm and first two derivative suprema at most \(D_\eta\). Indeed (82) bounds the dual norm, finite-dimensional Riesz representation gives the local bound, and (82) again and §5's matrix basis give the global derivative bounds. The coefficients depend smoothly on \(Z\) by the invertible Gram formula. On a square use product densities and these tensor representatives. There are only polynomially many coefficients, so a whole vector of them obeys the same estimates after increasing the absolute constant.

We also need (82) with the **true one-link conditional norm** on the right. Take \(Z\) maximizing its log density. That density is at least \(e^{-6\beta\eta}\) on the \(\eta\) ball, since its maximum is at least one and its log gradient is bounded by \(6\beta\). Compare with \(\rho_Z\le C\eta^{-3}\) and absorb the cost in \(D_\eta\). This avoids paying \(e^{C\beta}\) on an arbitrary degree-\(N\) polynomial.

#### 19.2 Approximating all rows at once

Assume \(\|u\|=1,\ q=\sqrt{Q(u)}\le1\). In all three cases we obtain
\[
 M\le D_\eta q,\qquad
 \sum_{i\in Y}\|u-w^i\|^2\le D_\eta q                             \tag{83}
\]
where \(w^i\) is the polynomial vector of (64), of degree at most \(n\) at \(i\). The **second** estimate is on squared norms. For (60) the first estimate is immediate. For (66) use (67), and note that the test's operator norm is at most \(D_\eta\) by the conditional version of (82) on \(m_i\), followed by (63). In (68) one can replace \(e^{12\beta}\) by a polynomial in \(N\), since the true norm of the top Haar polynomial is at most its supremum, hence at most \(r_i+1\) times its Haar norm by the reproducing kernel. This proves the first estimate by gauge averaging. For the original cutoff take \(r_i=N\). The within-link curl of \(u_i\) is itself a polynomial of degree at most \(n\) in the original frame. Its Haar norm is bounded by \(D_\eta\) times its conditional norm. Project \(u_i\) onto Haar gradients as in (12) on one link. The coclosed residual has Haar norm at most the curl norm divided by \(\sqrt 2\), and its coefficients are polynomials of degree at most \(n\). Returning to the actual norm costs just the polynomial sup bound on those residuals. Thus \(u_i\) is within \(D_\eta\|(du)_{ii}\|\) of a polynomial gradient whose potential has degree at most \(n\). Its conditional test (60) vanishes, and that test has norm at most \(1/\sqrt2\) by (63). This proves the first estimate also in this case. Apply (61) and \(2xy\le x^2+y^2\) with absorption to give \(A^2\le D_\eta q\). Now use (64).

For each square \(p\) from §17 write \(O\) for the exterior configuration and introduce a copy \(Z\) of its four link variables. Use the probability
\[
                d\widehat\mu_p=d\mu(Z,O)\,\rho_Z(Y)\,dY            \tag{84}
\]
where \(Y\) in (84) denotes the four local coordinates and \(\rho\) the product density. Evaluate the original vector at \((Y,O)\). For each fixed \(Z,O\) project this vector orthogonally under \(\rho_Z\) onto separate degrees \(\le n\) in all four variables, obtaining a polynomial vector \(v\). The four separate projections commute and their product error squared is bounded by the sum of the four individual error squares by orthogonal decomposition. Use \(w^i(Y,O)\) as a candidate in each separate projection. On the support of (84),
\[
   |S(Y,O)-S(Z,O)|\le C\beta\eta\le C N .
\]
By symmetry \(\int \rho_Z(Y)dZ=1\). Change back to \(\mu(Y,O)\) and use bounded incidence in (83). Thus
\[
               \sum_p\|u(Y,O)-v(Z,O;Y)\|_{\widehat\mu_p}^2
                                  \le D_\eta q .                  \tag{85}
\]
The estimate includes every exterior row. We do not sum all of \(u\) once per square.

#### 19.3 Continuing the equations

In equations with \(v\) apply derivatives in \((Y,O)\), holding \(Z\) fixed, and use \(\delta\) with the true action \(S(Y,O)\). Write \(d_{\rm sq}\) for the four inside differentials. In the tested sense of §17.2, now on \((Z,O)\) with measure \(\mu(Z,O)\) and **only exterior** derivatives in the test norm, we have
\[
 \begin{array}{rl}
  (dv)_{\rm sq,sq},\ (dv)_{\rm sq,out} &= O_{\rm test}(D_\eta\sqrt q),\\
  \operatorname{proj}_{\ne0}\delta v &= O_{\rm test}(D_\eta\sqrt q).
 \end{array}                                                      \tag{86}
\]
The left sides mean full Haar polynomial coefficients in \(Y\), with the constant tuple discarded in the scalar equation. Test order 1 suffices. Here is the verification of the distributional estimates, in particular the multiplicity in the second line.

Each displayed polynomial has degree at most \(n+1\) per coordinate. Extract its coefficients by the representatives of §19.1, never by comparing the unknown vector over the entire group. In the curl equation write \(v=u+(v-u)\). For the true curl use the norm of the test representatives, (84)'s marginal comparison and bounded multiplicity of entries having an inside index. For the error move the first derivative onto the density and the test. A derivative on \(Y\) costs the bounds on \(\chi,\rho\) and one on \(O\) uses the test derivative. When an exterior row derivative is summed, use the divergence estimate of §3 for the measure with \(Z\) frozen, whose drift is \(S(Z,O)\). The first derivative bound for such a divergence follows from (1) on the exterior product, using the same \(C\beta\) Hessian bound there. The curl error also includes the bounded frame brackets. This proves the first line using (85), with the density issue at the edge of the ball handled below.

For the scalar coefficients choose a positive degree at an inside link \(i\) of each nonconstant tuple. Use \(\lambda_{d_i}^{-1}\sum_a\langle D_{ia}b,D_{ia}\delta v\rangle_{\rm Haar}\) for coefficient at basis element \(b\). Represent the coefficient functional on \(D_{ia}\delta v\) by the same local method. For \(D_{ia}\delta u\), change from (84) to \(\mu(Y,O)dZ\) before moving this last derivative. The test then has factors
\[
          e^{S(Y,O)-S(Z,O)}\rho_Z(Y)\chi_Z(Y)\,h(Z,O)
\]
with the understood finite coefficient sums. Integrate in \(Z\) and collect one array at index \(ia\). Its first derivative norm in \((Y,O)\) is at most \(D_\eta\) times the order-1 test norm. In fact the ratio and its first derivatives on the support cost \(e^{CN}(1+C\beta)\), with action differences on a bounded list only. Use Cauchy–Schwarz in \(Z\) with the product normalized ball indicator, comparable on its support up to \(e^{CN}\) after exchanging the two Wilson densities. The derivatives of \(\rho\) and the representatives are bounded by \(D_\eta\) times that indicator for the product of the two factors, also after differentiation. Each \(ia\) receives only a bounded number of squares. The one divergence of §3 against \(\delta u\) proves the required estimate for the true term. For \(D_{ia}\delta(v-u)\) move both operators onto the test for fixed \(Z\) in the same changed measure. The adjoint is a full gradient after the single weighted derivative adjoint. There is at most one exterior test derivative. Derivatives of the density ratio and representatives through order two cost \(D_\eta\), and the additional local drift multiplier and its derivative cost at most \(C(1+\beta)\). Pair with (85).

For precision in all error terms after integration by parts choose the original projection in (85) with the larger ball density of radius \(2\eta\) and the coefficient extraction in (86) with radius \(\eta\). All previous bounds hold with these radii, with changed absolute constants. On the support of the smaller ball, the larger density is bounded below by \(c\eta^{-12}\) on the four links. Thus the pointwise derivative bounds for the smaller kernels in the preceding two paragraphs use (85) without division by a density tending to zero at its boundary. No derivatives of an exterior solution in \(Z\) are taken. This proves (86); it also gives the identities by distributional approximation for inputs in the form domain.

Use the Haar square potential on \(v\) exactly as in (70). By the first line of (86) its positive tuples equal full gradients of the potentials up to tested errors of order 1 and size \(D_\eta\sqrt q\). The constant tuple on the inside rows is small in the same sense by integrating the within-link curl. All the maps here are on the four polynomial variables with norm bounded in Haar, and changing to §17.1's norm costs only \(e^{CN}\). On substituting into the second line of (86) one additional exterior test derivative suffices, since the summed divergence moves as a single gradient. In the main part use the exterior operator for \(S(Z,O)\). Its difference from the exterior drift at \(S(Y,O)\) is the sum of the touching outside-face terms linear on one link, already in line two of §17.3's table, **and** the subtractions evaluated at \(Z\). The latter preserve the tuple and cost at most \(C\beta Z_0\) before division, where \(Z_0=C_0\sqrt{N(N+\beta)}\) is the test scale. They contribute an extra line with \(\ell=4\), cost \(CZ_0/m\), order 1. The common face has no exterior derivative.

We have therefore recovered (71) with tested error \(D_\eta\sqrt q\), with no high tuples since \(v\) is already a polynomial. The same substitution count applies. In the present range \(N\le1+\beta\) the factor \(D_*^N\) is at most \(3^N\), and the factors from either line with \(Z_0/m\) are bounded together by \((C\sqrt{1+\beta/N})^{4N}\) after extracting the \(N/m\)'s. The product of the latter still costs \(e^{CN}\). In particular we take this product bound **before** the simplification to \(e^{C(N+\beta)}\) in §17.3. All costs together are at most \(D_\eta\). This gives (72)'s tested estimate with \(D_\eta\sqrt q\) instead.

To recover the actual norm pair the selected rows against the same band vector \(z\) as in (73), this time integrating (84) with the smaller radius and the factor \(e^{S(Y,O)-S(Z,O)}\). This recovers the exact original pairing on \(u\) by integration in \(Z\). Replacing \(u\) by \(v\) costs at most \(D_\eta\sqrt q\) by (85). For the resulting tests on the polynomial coefficients, only exterior derivatives act. Every exterior derivative array of order \(l\) on the **difference** \(S(Y,O)-S(Z,O)\) is bounded by \(C^{l+1}\beta\eta\) on the support, by the mean value theorem on the four inside links and bounded incidence. Hence the exponential multiplier through order \(10N+20\) costs at most \(e^{CN} Z_0^l\) by the series argument of §17.3 with \(C\beta\eta\le C N\). Integrate \(Y\) with \(\rho_Z\), using Cauchy–Schwarz, the sup bounds on the polynomial basis and the marginal comparison of (84) on the assigned rows of \(z\). The band derivative bound applies as before. This proves \(|\langle u_Y,z_Y\rangle|\le D_\eta\sqrt q\). The final argument of (73), absorbing fixed powers of \(D_\eta\) into its absolute constant, proves (81).

**PROVED, logarithmically increasing coupling.** For each fixed \(A_1<\infty\) and \(1\le\beta\le A_1\log k\) with \(\liminf\beta/\log k>0\), both cutoffs in (80) may be taken of order \(\log k\), with different constants. In fact take \(N\) near \(c\log k\), where \(c\) is below half the positive lower limit and is so small that \(C c[1+\log(1+A_1/c)]<1/2\) in (81). Then \(k g_n\ge k^{1/2-o(1)}\). Use (15) and the last paragraph of §18.4. This proves a two-sided order statement for that growing-coupling range. It concerns the actual signed sum through the entire length interval. It does not presume a slow signal exists.

### 20. How often the turns must use each degree

**PROVED.** The following is about one decomposition of the true return, with all degrees available simultaneously. It gives more than the maximum scale in (80). At fixed coupling, a nonvanishing signal at \(l\asymp k\) has to pay attention even to a **single prescribed scalar coordinate** of a degree \(r\). At \(r\sim\theta\log k/(2\log\log k)\), \(0<\theta<1\), the number of its visits in the decomposition below must be \(k^{1-\theta+o(1)}\). This means an absolute estimate on grouped coefficients outside that range, with both an upper and a lower tail. It has no probabilistic interpretation for individual histories. The coordinates are normalized and assigned weights explicitly below. The weights matter for counts. The leading powers above are unchanged if they are reduced by fixed polynomial factors in \(r\).

#### 20.1 Removing the square-root loss

Use \(J=Y\) from §7, \(r_i=r\ge1\). The argument also works with different choices at separate links. Write \(B_m^2=\sum_i\|d m_i\|^2\). The following improvement of the linear-error estimate (61) holds:
\[
                         A\le C[(1+\beta)q+B_m].                  \tag{87}
\]
Indeed test against \(g_i^+=g_i-m_i\), which is orthogonal to **all** polynomials through \(r_i\). In the proof of (61) the entire last pairing with \(\delta w^i\) now vanishes. Equation (65) applies to \(g_i^+\) since these functions still have conditional mean zero. Hence
\[
   A^2\le A B_m+C(1+\beta)q(A+B_m).
\]
This gives (87), for example by splitting at \(A=2B_m\). In particular all high-tuple inputs of §17.2 above \(n=r-1\) now cost at most \(e^{C b}(q+B_m)\) in norm by (64). In §19.2, (85) holds with right side \(D_\eta(q+B_m)^2\) directly, without (83)'s square-root loss.

We record the resulting homogeneous inequality. Use \(b=1+\beta,\ \beta\ge1\), and
\[
 \Lambda_r=
 \begin{cases}
   C r[1+\log(1+\beta/r)],&r\le b,\\
   2r\log(1+r/\beta)+C(r+\beta),&r>b .
 \end{cases}
\]
Then
\[
       \langle u,H_{\rm diag}u\rangle
            \le e^{\Lambda_r}\left(Q(u)+\sum_{i\in Y}\|dm_i\|^2\right).
                                                                    \tag{88}
\]
For \(r\ge2\), normalize \(\|u\|=1\) and take \(q+B_m\le1\), the other case following by \(H_{\rm diag}\le H+C\beta I\). Use (73) with \(q+B_m\) on the right by the preceding high-tuple bound, or §19.3 with \(q+B_m\) in place of \(\sqrt q\) by the improved (85). The spectral projection error and all terms on \(du,\delta u\) cost only \(q\). The final lower bound on \(\|y\|\) and the diagonal conversion are unchanged. Squaring gives exactly (88) with the stated leading 2. For \(r=1\), \(p_i\) is constant in \(i\), so (87) and the curl estimate on \(c_i\) give \(\|y\|\le C(bq+B_m)\) immediately. Apply (5) on the other block as in (73). The polynomial cost in \(b\) fits \(\Lambda_1\). The fixed \(0<\beta<1\) version uses \(2r\log(1+r/\beta)+C_\beta r\).

#### 20.2 A stable choice of scalar coefficients

For each \(i\) fix a real Haar orthonormal basis of the degree-\(r\) harmonics \(\mathcal H_r\) of that link. Put \(d_r=(r+1)^2\). At fixed exterior let \(F:\mathcal H_r\to L^2(\mu_i)\) be \(I-P_i^{\le r-1,\mu}\) applied to these polynomials, where here \(\mu_i\) denotes the conditional probability. With adjoint for the indicated two norms, set
\[
           P=(F^*F)^{1/2},\qquad E=F P^{-1},\qquad
           a_i=E^* f_i,\qquad m_i=E a_i .                        \tag{89}
\]
The positive matrix \(P\) is invertible since no nonzero degree \(r\) polynomial belongs to the lower degrees. Thus \(E\) is a conditional isometry. In particular the coordinates \(a_{i,\alpha}\), functions of the exterior, give \(d_r\) scalar readings of the own row. These are a normalized version of (66). Their exterior derivative energies are included in the measurement.

Here are bounds avoiding the condition number of \(P\). A prescribed exterior frame derivative \(\partial\) differentiates the conditional density by its log derivative \(s\), with \(|s|\le C b\), zero unless the exterior link shares a face with \(i\). This follows by differentiating the normalizing integral. The derivative \(\partial F\) takes values in the lower polynomials. Differentiating orthogonality against these fixed polynomials gives \(\|(\partial F)P^{-1}\|\le C b\) as a conditional operator. Further,
\[
                 P\,\partial P+(\partial P)P=P(E^*s E)P .
\]
The derivatives of \(F\) are perpendicular to \(F\), which proves this equation. Diagonalize \(P\) at the point with eigenvalues \(p_j>0\). The \(jl\) entry of \((\partial P)P^{-1}\) equals \(p_j/(p_j+p_l)\) times that of \(E^*s E\), so its Hilbert–Schmidt norm is at most \(C b\sqrt{d_r}\). The formula also proves smoothness by invertibility of the displayed linear equation for the derivative. Differentiating \(E P=F\) now gives
\[
                 \|\partial E\|\le C b(r+1).                     \tag{90}
\]
There are only boundedly many such directions per link.

For an own derivative on all polynomials through \(r\) a rough polynomial bound suffices. On this space the generator \(D\) in the conditional inner product has Hermitian part of norm at most \(C b\) by integration by parts. Its eigenvalues are independent of the norm and imaginary of modulus at most \(r\), by the Haar action on the polynomial space. If \(D=A+B\) is its Hermitian plus skew decomposition, take real parts of the trace of \(D^2\). This gives \(\|B\|_{\rm HS}^2\le\|A\|_{\rm HS}^2+r^2\dim\mathcal P_r\). As the dimension is at most \((r+1)^3\), we may use \(C b(r+1)^3\) for the conditional operator norm of each own derivative. In particular, writing \(\|a\|_1^2=\sum_i(\|a_i\|^2+\|J^{\rm out(i)}_1a_i\|^2)\) in the exterior marginals,
\[
        B_m\le C b(r+1)^3\|a\|_1,\qquad
        \|a\|_1\le C b(r+1)(\|u_Y\|+\|J_1 u_Y\|).                \tag{91}
\]
For the second inequality differentiate \(a_i=E^* f_i\) in the exterior, including the density derivative. For the needed potential bound differentiate
\(\langle d_i f_i,d_i h\rangle_i=\langle u_i,d_i h\rangle_i\) at fixed test \(h\). It gives
\[
  \|d_i\partial f_i\|_i\le\|\partial u_i\|_i+\|s c_i\|_i,\qquad
                   E_i\partial f_i=-E_i(s f_i).
\]
Here \(\|\cdot\|_i\) is conditional. Use (63) and sum; the terms with \(s\) occur on the bounded neighbour list only. This proves (91), and shows these scalar measurements are continuous on the \(Y\) form space.

For one fixed coordinate label \(\alpha\) at each link let \(\ell_{r,\alpha}(u)^2\) be the corresponding part of \(\|a\|_1^2\), summed over \(i\in Y\). A permutation of the coordinate labels may be different at each link. For invariant \(v\) we have
\[
                          \|a(v)\|_1^2=d_r\ell_{r,\alpha}(v)^2.    \tag{92}
\]
Indeed (89) is equivariant under left and right translations since it uses the positive square root with the Haar metric at the input. The argument of (68) applies to the second moment of \(a_i\) and also to its exterior gradient with all derivative indices contracted. Exterior gauge motions are isometries, so these contracted moments commute with the same product representation. This proves (92). For general \(u\), (67) and (1) give
\(\|(I-\mathcal G)u\|+\|J_1(I-\mathcal G)u\|\le C\sqrt b\,q\), since \(Q((I-\mathcal G)u)\le Q(u)\). Apply (91) to that difference and (92) to \(\mathcal G u\). The result is
\[
          B_m\le C b^3(r+1)^5\big(\ell_{r,\alpha}(u)+q\big).
\]
Enlarging \(C\) in \(\Lambda_r\) absorbs the polynomial in (88). Thus (88) holds with \(\ell_{r,\alpha}^2\) in place of the entire degree cost. This version differs from merely requiring an exterior derivative to vanish. The scalar coordinate itself is included in \(\ell\).

#### 20.3 A positive resolution of the actual inverse

Given \(h\) in the \(X\) energy coordinates use \(x=A^{-1/2}h,\ y=-D^{-1}Kx\) as in §11.2. Here \(A\) denotes the diagonal block again. Define positive operators by
\[
 \begin{split}
 \langle h,W_{r,\alpha}h\rangle
   &=w_r\,\ell_{r,\alpha}(y)^2,\qquad
       w_r=\epsilon_0\, b^{-6}(r+1)^{-6},\\
 W_* &= R-\sum_{r\ge1}\sum_{\alpha=1}^{d_r}W_{r,\alpha}.
 \end{split}                                                       \tag{93}
\]
Take any fixed absolute \(\epsilon_0>0\) sufficiently small for the following bound. By (5), (1), and (91) the degree-\(r\) sum before the weight is at most \(C b^4(r+1)^2\|D^{1/2}y\|^2\). The last norm squared is \(\langle h,R h\rangle\). Choose \(\epsilon_0\) to make the total at most \(R/2\), using \(\sum_{j\ge2}j^{-4}\le1\). At a fixed \(0<\beta<1\) decrease this constant as needed using (5)'s fixed-coupling version. The sum converges in norm. This is an exact splitting **inside** the intervening inverse. In fact the forms \(w_r\ell_{r,\alpha}(D^{-1/2}\cdot)^2\) give positive contractions on its energy coordinates whose sum is at most \(I/2\). Sandwich these and the remainder between \(T^*,T\) as in §7. The star label includes a large part of the original inverse. We are deliberately measuring a fraction of the response.

For each label,
\[
 \begin{split}
 I-R+W_{r,\alpha} &\ge e^{-\Lambda_r} I ,\\
 0\le W_{r,\alpha}&\le (I-R)+d(r) I,\qquad
                   d(r)=e^{C b}(Cb/r)^{2r}.                      \tag{94}
 \end{split}
\]
The absolute constants in \(\Lambda_r\) may increase. For the first line apply the scalar version of (88) to \(x+y\). Its diagonal energy is at least \(\|h\|^2\), and \(Q(x+y)=\langle h,(I-R)h\rangle\). The weight \(w_r^{-1}\) costs only a polynomial. In particular this line charges absence of **one** coordinate even if every other component, including the remainder, is freely used.

Here are details for the second line. Take \(\|h\|=1\), use \(z,w,t\) of §18.2, and use (91), (76) to bound the contribution of \(w_Y\) by \(C w_r b^2(r+1)^2 t^2\). This is at most \(t^2/2\) after decreasing \(\epsilon_0\) once. For \(z\) one needs a bound on the conditional potential, since \(z\) need not be exact. Write \(f_i\) for (60) on \(z_i\). We prove
\[
 \sum_{i\in Y}\big(\|B_i^r f_i\|_{\mu}^2+
          \|J^{\rm out(i)}_1 B_i^r f_i\|_{\mu}^2\big)
                   \le e^{C b}(Cb/r)^{2r}\|z\|^2 .              \tag{95}
\]
This uses no small-curl assumption. In the removed measures of (75), let \(P_r'\) be the square-sum norm of \(D_i B_i^r f_i\) and \(D_i B_i^r J_1^{\rm out(i)} f_i\), and \(Z_r'\) the analogous norm of \(B_i^r z_i\) and \(B_i^r J_1^{\rm out(i)} z_i\) without the derivative \(D_i\). Allow \(B_i^0=I\). By (63) and the differentiated potential equation in §20.2, \(P_0'+Z_0'\le e^{C b}\|z\|\), using (1) on the band and one density comparison. Equation (75) in the removed laws gives \(Z_r'\le e^{C b}(C b)^r\|z\|/r!\).

On the link, the conditional potential equation reads
\[
              \Delta_i f_i=\delta_i^0 z_i+
                         D_i S\cdot (z_i-D_i f_i) .
\]
Apply \(B_i^r\) and test against \(B_i^r f_i\) in Haar. The first term uses Haar adjunction. On the second use the output gap \(r^2\) and the fact that the multiplier sees inputs only at degrees at least \(r-1\). Repeat after one exterior derivative. Differentiating the multiplier uses bounded incidence and leaves it linear in the link, of size \(Cb\). Summing in square gives
\[
                  P_r'\le C Z_r'+(Cb/r)(Z_{r-1}'+P_{r-1}').
\]
Induction gives \(P_r'\le e^{C b}(C b)^r\|z\|/r!\) with increased constants, since after multiplying by \(r!\) this is a geometric convolution. Use the Haar gap, convert back once, and use \(r!\ge(r/e)^r\) to prove (95). In (89) one can replace \(f_i\) by \(B_i^r f_i\) **before** differentiating, since the difference is a lower polynomial for each exterior. Apply (90) and the density derivative formula. This bounds the weighted contribution of \(z\) by \(d(r)\) with adjusted constants, using \(\|z\|^2\le C b\). Adding the two pieces by the squared triangle bound proves (94). All uses of (75)–(76) at fixed \(\beta<1\) work with constants depending on that coupling by replacing the compressed gap as before.

#### 20.4 Simultaneous counts, including all orders and signs

Select a finite list \(\mathcal A\) of coordinate labels \(a=(r,\alpha)\), write \(W_a=W_{r,\alpha}\), and put \(W_0=R-\sum_{a\in\mathcal A}W_a\). For \(l\) returns let
\[
 c_{l,\mathbf j}=[z^{\mathbf j}]
  \left\langle s_F,\left(W_0+\sum_{a\in\mathcal A}z_a W_a\right)^l s_G\right\rangle .
\]
The sum over all counts is the original \(c_l\). There is no projection of the field or resampling of the list between factors. Put \(g(r)=e^{-\Lambda_r}\). For any one \(a=(r,\alpha)\) on the list we have
\[
 \begin{array}{ll}
 |c_{l,\mathbf j}|\le e^{-l g(r)/4}, & j_a\le l g(r)/4,\\
 |c_{l,\mathbf j}|\le e^{-j_a/4}, & j_a\ge 4 l d(r).
 \end{array}                                                       \tag{96}
\]
Indeed the matrix norm on a product of circles is bounded by the norm with all variables replaced by their moduli. This follows from Cauchy–Schwarz on the stacked positive square roots in a bilinear pairing. Set all radii to one except that of \(a\). At \(1/2\) the matrix is bounded by \(I-g(r) I/2\), and at 2 it is bounded by \((1+d(r))I\), by (94). Cauchy's formula gives \(2^{j_a}e^{-l g(r)/2}\) and \(2^{-j_a}e^{l d(r)}\), respectively. These imply (96) since \(1/2\le\log 2\le1\). The proof does not use a simultaneous eigenbasis.

Here is one precise asymptotic form. Take \(\beta\) fixed positive, or \(1\le\beta=o(\log k)\), and \(s\) as in (79). Fix \(0<\theta_0<\theta_1<1\). Take **all** scalar labels of every degree \(\theta_0 s\le r\le\theta_1 s\). For each \(\epsilon>0\), the sum of \(|c_{l,\mathbf j}|\) for \(\lceil k/2\rceil\le l\le k\) and for which **any one** count is outside
\[
                  k^{1-r/s-\epsilon}\le j_{r,\alpha}
                                 \le k^{1-r/s+\epsilon}           \tag{97}
\]
is bounded by \(e^{-k^\delta}\) for all sufficiently large \(k\), with some \(\delta>0\) depending only on \(\theta_1\). Indeed both \(g(r)\) and \(d(r)\) have logarithms \(-(r/s+o(1))\log k\), uniformly in this range, by \(s/\beta\to\infty\), (79) and \(s+\beta=o(\log k)\). Hence a violating count satisfies the appropriate condition of (96), with a negative exponent of magnitude at least \(k^{(1-\theta_1)/2}\) eventually. There are at most \((k+1)^{1+O(s^3)}\) length and count tuples, absorbed by decreasing that positive power. This proves (97). For any chosen fixed degrees the first line of (96) gives a linear lower count at fixed coupling, even with all those fixed labels added to this same list. At \(\beta\) comparable to \(\log k\), (81)'s exponent in (94) similarly forces at least \(k^{1/2}\) visits per coordinate for \(1\le r\le c\log k\) with \(c>0\) small enough depending on the two comparison constants. For this last statement use \(C c(1+\log(1+A_1/c))<1/3\) and the same count bound.

**Free control.** For the Gaussian field use its conditional scalar potential from the own row, conditional polynomial degrees and the corresponding orthonormal coordinates. On every intervening solve for §7.2 the coefficients are linear in the field. With other links fixed the conditional law is Gaussian and the potential is a polynomial of degree at most two. Indeed the divergence of an affine row with linear Gaussian drift is quadratic, and the scalar weighted Laplacian acts invertibly on centered polynomials through degree two by diagonalizing the one-link covariance. Therefore all the coordinates at \(r\ge3\), including their exterior derivatives, vanish. In a finite Gaussian box the corresponding finitely many energy tests on these degrees can also be made bounded with a common sufficiently small positive weight for that box. To see this, use the affine conditional mean to translate the link to a centered Gaussian. The derivative of the translation is constant, and the conditional covariance is constant. The potential pairing against a fixed normalized positive-degree polynomial equals the row pairing with the gradient of its scalar inverse. Exterior differentiation in translated coordinates uses first derivatives of the input and constants, so these finitely many tests are bounded by the first Sobolev norm, controlled at fixed volume by the positive Gaussian precision. Their weights have no bearing on the zero outputs. In the expansion with these labels the first selected label acting on the unmodified wave sector thus contributes zero, and the remainder acts as the original return there. All the signal has zero counts in (97). There is a nonzero signal on a length interval of order \(s_{\rm box}^2\) for some fixed ratio of its endpoints. The lower truncation is §7.2, and the upper tail is small beyond \(C s_{\rm box}^2\) by the displayed free return there, whose norm on the sector is at most \(4/(2+2\omega^2)^2\), and the diagonal-tail estimate of §12.4. A bounded number of intervals of ratio two cover this range, so at least one carries nonvanishing absolute signal. These arguments also hold for the three-colour singlet. This establishes a difference for genuinely many turns.

**Limit of the count theorem.** The scalar coordinates use a rule for decomposing the quadratic form of the true solve. They do not amount to a spin observed by following a sampled path. Even a signed signal trapped in (97) could persist as \(k\) increases. No estimate on the sum **inside** those simultaneous count ranges follows from the two radii used for (96).

### 21. A single scalar coordinate in the middle, with the full exterior sum

**PROVED.** Fix the planes and middle region \(I\) as in §8. In §7's split, choose any degree \(r\ge1\) and one coordinate of (89) per \(Y\) link in \(I\). The coordinate choices may vary from link to link. Use just this part of (93), denoting its positive operator by \(W\). Thus outside \(I\) and on all the other components we count nothing. Define \(a_j\) by
\[
         \sum_{j\ge0}a_j z^j
            =\langle s_F,[I-R+(1-z)W]^{-1}s_G\rangle .           \tag{98}
\]
These coefficients include every other visit to every order. At \(z=1\) they sum to the true covariance. For \(\beta\ge1\), put \(x=d\, e^{-\Lambda_r/2}/\sqrt\beta\), with absolute constants in \(\Lambda_r\) increased as necessary. Then
\[
       |a_j|\le {C\over j+1}e^{-c\min(x,x^2/(j+1))},\qquad
       \sum_{j<L}|a_j|\le C e^{-c\min(x,x^2/L)}\quad(L\ge1).       \tag{99}
\]
There is an additional application **to the original partition of 2756**, counting just a single coordinate of conditional degree **one** on the middle time links. For that partition (99) holds with \(x=c d/(1+\beta)^C\). The constants apply to arbitrary square-integrable unit centered marks on the indicated planes using the source group. In particular all the uncounted crossings of the partition are summed, including those in the middle. At any fixed \(0<\beta<1\) use the same statements with constants allowed to depend on the coupling.

#### 21.1 Interior estimate

Write \(\mathcal B(y)=w_r\ell_{r,\alpha;I}(y)^2\) for the energy on the selected rows in (93). It satisfies \(0\le\mathcal B\le D/2\) as forms. It is diagonal in the **row index** though each term involves field dependence on other variables. For \(\Omega\) the inner region of §8.1 we claim
\[
           \|1_\Omega u\|^2\le e^{\Lambda_r}\big(Q(u)+\mathcal B(y)\big)
                   \qquad (u=x_{\rm row}+y).                     \tag{100}
\]
Use \(d\ge C_1(r+1)\) first. The estimates (64), (65), (87) hold for the restricted list in \(I\). Equations (91)–(92) on this list and (67) bound \(B_m\) there by a polynomial in \(b,r+1\) times \(q+\sqrt{\mathcal B(y)}\). In using (67) no norm of the invariant part of \(u\) was charged. If \(r=1\), the estimate on \(y_I\) itself follows already from (87) and \(u_i=d_i g_i+c_i\). It is a polynomial bound in \(b\). This also applies when the list consists of the time links for the original partition.

For \(r\ge2\) use just the spatial squares covering the \(Y\) rows in \(I\), all of whose links lie within one plane. The argument for (72) and its local-fit counterpart gives, on those rows,
\[
 |\langle u_{Y,I},h\rangle|
      \le e^{\Lambda_r/2}\big(q+\sqrt{\mathcal B(y)}\big)
             \max_{j\le C_2 r} Z_0^{-j}\|J_j h\|,\qquad
                      Z_0=C_0\sqrt{r(r+\beta)} .                   \tag{101}
\]
For clarity, no low-band assumption is made on \(h\). In the proof of (73) and the last pairing of §19.3 replace \(z\) by \(h\). The only band estimate used in the **pairing** was the bound on its derivative arrays. The scalar and curl errors in those proofs are global \(q\), paid by a single divergence and bounded incidence. For the high tuples or the local fit use §20.1, so the cost \(q+B_m\) is linear. The proof through the pairing is homogeneous. If this cost is large no normalization argument is needed. The norm reduction after the pairing in §17.3 is not used here. Thus no exterior norm has entered (101).

Apply the extension of the mixed commutator in §8.1 to each \(X\) link using the two opposite direction-1 rows in the known region, or two time links in the original partition. The same tested estimate now holds on all rows at least two layers inside. The extra \(L\), at most three local derivatives, and the subtracted inputs cost a fixed polynomial in \(Z_0,b\) and at most four extra test orders. For the reconstruction one may take the full four quaternion insertions on both opposite links, by including the repeated derivative on each. The transpose of the resulting matrix divided by four is its left inverse by the full Gram calculation of §4. Its polynomial entries therefore have the needed multiplier bounds. Using this version adds only a fixed number of orders. For \(r=1\) start with the order-zero estimate above and \(Z_0=C_0\sqrt b\).

Finally apply the order reduction of (21) with \(Z_0\) in place of \(Z\). In its commuted equation the error after applying the resolvent norm costs \(C b j(1+C/Z_0)^j/Z_0^2\) at \(j\le C_3(r+1)\), absorbed by taking \(C_0\) large. The multiplier, adjoint and exterior operator estimates at this scale were proved in §17.2. Thus each additional layer costs a constant, including the use of the row equation as in §8.1. After \(O(r+1)\) layers the loss \(e^{Cr}\) is absorbed in \(\Lambda_r\). This proves (100). Choose \(C_1\) large enough to leave the required layers on both arcs.

#### 21.2 The weighted inverse for a partial measurement

A technical point is that \(\mathcal B\) is a fraction of an energy and need not be a projection. For \(0<t<1\), (98) at \(z=1-t\) is the covariance pairing of the full inverse with the intervening block \(D\) replaced by
\[
  D_t=D(D-t\mathcal B)^{-1}D
      =D+t\mathcal B+t^2\mathcal B(D-t\mathcal B)^{-1}\mathcal B . \tag{102}
\]
Here use the same notation for the form and its map to the dual form space. The identities follow after conjugating to the \(D\) energy coordinates and inverting \(I-tD^{-1/2}\mathcal B D^{-1/2}\). Indeed \(D_t^{-1}=D^{-1}-tD^{-1}\mathcal B D^{-1}\), giving precisely \(R-tW\) after elimination. The last term in (102) is spatially nonlocal in general. Its positivity must be checked **after** the spatial weight.

Use the ramp \(P=e^{\theta\phi}\) of §8.2, acting on rows, changing only inside \(\Omega\). The real part of the conjugated \(D-t\mathcal B\) dominates \(D/2-C\beta\theta^2 I\). This follows by the paired \(\cosh\) estimate on \(D\), since the row-diagonal \(\mathcal B\) is unchanged. Use \(D\ge c/\beta\) and choose
\(\theta=c_0\sqrt{t e^{-\Lambda_r}/\beta}\), increasing the absolute constant in \(\Lambda_r\) to ensure \(e^{-\Lambda_r}\le c/\beta\). The lower bound is then at least \(D/4\). The inverse of this conjugated block has nonnegative real part on the dual space, as seen by pairing against its own solution. Both outside factors \(\mathcal B\) commute with the weight in the form pairing. Therefore the last term of (102) still has nonnegative real part after conjugation.

The full conjugated form now has real part at least
\[
        Q(u)+t\mathcal B(y)-C\beta\theta^2\|1_\Omega u\|^2
                      \ \ge\ \tfrac12(Q(u)+t\mathcal B(y))
\]
by (100). Both mark functionals cost at most \(\sqrt Q\) on unit marks by true adjunction. Testing at the source and receiver as in (23) gives \(C e^{-c x\sqrt t}\). For the complex-sector estimate use §8.2's spectral calculation with \(I-R+W\) in place of the reference positive block and \(W\) as the subtracted one. Indeed \(0\le W\le R\), \(I-R>0\) at fixed volume, and the normalized diagonal sum is one at \(z=1\). This also proves the unrestricted summation interpretation of (98). The coefficient argument of §8.3 gives (99), including bounded \(x\) when \(d<C_1(r+1)\). In the original partition the polynomial cost at \(r=1\) gives the asserted polynomial scale.

For example at any fixed coupling and any fixed degree \(r\ge3\) in §7, a separated correlation of size bounded below must use order at least \(d^2\) visits to **the chosen scalar coordinate in the middle**, in the sense that the remaining sum after deleting smaller counts retains a positive absolute lower bound. This follows by choosing a sufficiently small constant times \(d^2\) in (99) and the triangle inequality at \(z=1\). It holds for each choice of the coordinate. In the free example of §20.4 all such counts are zero. For the original partition even the degree-one test has zero counts on that free transverse sector. This is a price after the complete exterior sum. It is separate from the simultaneous statement (97) at a fixed range of total lengths.

### 22. Sampling a vanishing fraction of the middle links

**PROVED.** In (99) it suffices to look at one scalar coordinate on a deterministic set of at most \(C V/h^3\) links, where \(V\) is the number of sites and \(h\) is any positive integer with \(2h\) at most every period. In §7's split take any \(r\ge1\). In the original partition take \(r=1\). The links being measured are all in the middle. One may use
\[
 \begin{split}
  \Gamma&=\Lambda_r+C h\log(C(b+r+h)),\\
  x&=d\, e^{-\Gamma/2}/\sqrt\beta,\qquad
                d\ge C_4(r+h),\quad\beta\ge1.                    \tag{103}
 \end{split}
\]
Here we allow increases of the \(C\)'s in \(\Lambda_r\), **preserving** the 2 in front of \(r\log(1+r/\beta)\) for \(r>b\). The result for fixed smaller \(\beta\) uses its earlier constants. The count has exactly the meaning in (98), including the sum of all visits away from the chosen set. This uses the cell placement suggested by 2756 §4.1. We give its construction and the estimate needed for the growing degree and the unrestricted exterior below.

Divide each periodic coordinate into intervals of length in \([h,2h]\) in edges, appending any remainder to the last full interval. In each product cell use local coordinates increasing from its lower corner. Take \(a=1\) in §7 and \(a=0\) in the original partition. List the direction-\(a\) links on its own axis, and at level zero in direction \(a\) list also the \(a\)-links based on the other three axes, including their far endpoints. There are at most \(8h+1\) listed links per cell. In §7 include all four links of a 12 square through each listed link, choosing the sign in direction 2 that keeps it inside the cell. All are in \(Y\). In the original partition no extra links are needed. Keep just the cells contained in the middle \(I\). This proves the cardinality claim. Removing repeated entries leaves one measurement per selected link in (93).

For the original partition the selected rows have the order-zero tested bound of §21.1. For §7 use (101) on the chosen squares only. Its proof used coverage of the tested outputs and bounded incidence. All four links of each such square have the test, so the high-tuple and local fitting arguments are unchanged. We will need at most \(C_5(r+h)\) test orders in the combined proof. Choose the scale
\[
                   Z_1=C_0\sqrt{(r+h)(r+h+\beta)} .
\]
Here are the costs of this change in the estimates through (101). In the two descent tables (§§17.3, 19.3) each derivative factor \(Z_0\) increases by at most \(1+h/r\) times a fixed constant. There are at most \(C r\) such factors along a path, so their product costs at most \(e^{C(r+h)}\). In bounding derivatives of density ratios at the pairing, the increased order costs \(e^{C(r+h)}\) in addition to the old exponential bound, by the same exponential series with \(j!\le (C(r+h))^j\) through the new orders. In fact only the old orders are needed for the initial pairing. The commutator bounds are uniform at \(Z_1\) just as for \(Z_0\). This gives the initial tested estimate at order \(C_2 r\) with scale \(Z_1\), allowing \(e^{C(r+h)}\) extra cost. No power of \(r+h\) per **degree** has been incurred.

One round using the opposite pairs at level zero gives the other three axes. From all four axes one fills the cell in at most \(8h\) further rounds. Indeed an edge starting at \(x\) and pointing along \(i\) is on its axis or has \(x_j>0\) for some \(j\ne i\). The edges along \(i,j\) from \(x-e_j\) form the two known sides giving this edge, and have smaller coordinate sum. All squares used are internal. The rule works through seams by using lifted coordinates in each cell.

For completeness the error estimate for these rounds uses the actual equations, without any approximation by polynomial vectors on the newly added sides. Suppose the old rows have a tested bound \(M(q+\sqrt{\mathcal B})|f|_s\), with \(|\cdot|_s\) the norm at scale \(Z_1\), \(M\ge1\). The expansion in §8.1 for words with at least one derivative on each known side uses prescribed derivatives on the old entries, one scalar \(L\) at most in each term, and local multipliers, with the other terms on \(du,\delta u\) handled by §3. This works for adjacent sides too, because differentiating both leaves the same single common face. For opposite sides use the full Gram reconstruction of §21.1. For adjacent sides, in the orientation \(A B C^{-1}D\), use all four products of inserted axes spanning the quaternion basis as in §9.1. This gives \(u(D_{Cb}-D_{Db})\) by the transpose, and the first derivatives of those differences and the curl give \(u(D_{Cb}+D_{Db})\) by the bracket formula there. The transpose coefficients are differentiated with the expression. Each step thus adds at most an absolute \(C_6\) orders and multiplies \(M\) by at most \((C Z_1)^{C_6}\), by the bounds on prescribed derivatives, the full divergence, and \(L\) in §17.2. All multipliers in these reconstructions are bounded-degree polynomials, with coefficient derivative arrays of order \(j\) at most \(C^{j+1}\). Incidence per simultaneous round is bounded, since for each desired link one witnessing face suffices, and a square has four links. Old entries that are retained also satisfy the enlarged bound. The scalar error has a specified derivative at an input side, permitting the same single divergence at each round. This proves by induction the cost \(\exp[C h\log(C(b+r+h))]\) for propagation. In particular one does not take successive square roots of small errors.

All rows except for a boundary of \(O(h)\) layers inside \(I\) are now covered. Use the order reduction in §21.1 at \(Z_1\), taking \(C_5\) large enough for all added orders and then \(C_0\) sufficiently large. It needs at most \(C(r+h)\) additional layers. This yields (100) with \(\Gamma\) on \(\Omega\). The proof of §21.2 uses only row diagonality of the measurement, the interior estimate and the positive block inequality, so it gives (103).

**Consequences at large distance.** With \(\log\) natural, let \(0<\xi<1\) and \(1\le\beta\le A_1\log d\) for a fixed finite \(A_1\). Suppose all periods exceed twice the \(h\) chosen below. Take
\[
                 h=\left\lfloor c_\xi{\log d\over\log\log d}\right\rfloor .
\]
In the original partition use \(r=1\). In §7's split, when \(\liminf\beta/\log d>0\), one can take \(r=\lfloor c'_\xi\log d\rfloor\). When \(\beta\) is fixed one can take \(r=\lfloor c'_\xi\log d/\log\log d\rfloor\). Choose the positive constants sufficiently small, depending also on the coupling bounds. In each case (103) gives \(\Gamma\le(\xi/2)\log d\) eventually. For the growing degree in the first case use \(c'_\xi[1+\log(1+A_1/c'_\xi)]\to0\) and choose \(c'_\xi\) below the positive lower limit. At fixed coupling the leading term is \(2c'_\xi\log d\). The cell term divided by \(\log d\) is at most \(C c_\xi(1+o(1))\). Hence (99) gives
\[
             \sum_{j< d^{\,2-\xi}}|a_j|
                       \le C\exp[-c\, d^{\,\xi/3}]                \tag{104}
\]
for all sufficiently large distances. Indeed \(x^2/d^{2-\xi}\ge d^{\xi/2}/(A_1\log d)\) and \(x\ge d^{1-\xi/4}/\sqrt{A_1\log d}\), with rounding absorbed by the constants. The measured proportion is \(O((\log\log d/\log d)^3)\). The estimate applies separately to all translations of the cell construction. It makes no joint assertion about coefficients from distinct overlapping decompositions.

**What is excluded.** A unit neutral signal of nonvanishing size at these distances would require at least \(d^{2-\xi}\) middle visits of the indicated one scalar type on that sparse list, in the signed-sum sense of (104). For the free square in §7.2 even the whole covariance is in the zero-count coefficient when \(r\ge3\), as it is for the time-row test in the original partition. The polynomially large visit requirement is compatible with a very large total number of turns. Neither (104) nor the upper count in (96) is a bound on the signal that meets the requirement.

### 23. Spacing and order of the expensive visits

**PROVED.** This result uses the **original nested variational inverses** \(U_n,V_n\) of §7. It requires no scalar resolution weights. Fix \(\beta>0\), or \(1\le\beta=o(\log k)\). Let \(s\) be (79), \(0<\theta<1\), \(n=\lfloor\theta s\rfloor\). In a word of \(l\) returns record the \(j\) visits to \(V_n\). At each internal gap between successive such visits keep, in order, whether the number of intervening \(U_n\)'s is below
\[
                          H=\lceil k^{\theta-\epsilon}\rceil ,
                 \qquad 0<\epsilon<\min(\theta,1-\theta).
\]
Call these recorded gaps short or ordinary. Sum the matrix elements **at fixed \(l,j\) and fixed ordered binary string** \(\sigma\) before taking absolute values. The front and back runs of \(U_n\)'s are unrestricted. Denote the result before absolute value by \(c_{l,j,\sigma}\); the empty word of labels is used for \(j=0,1\). These give exactly \(c_l\) on summing. There is a number \(\delta>0\) such that for \(\lceil k/2\rceil\le l\le k\) the sum of \(|c_{l,j,\sigma}|\) **outside** the following conditions is at most \(e^{-k^\delta}\) for all sufficiently large \(k\):
\[
 \begin{split}
      k^{1-\theta-\epsilon/2}\le j&\le k^{1-\theta+\epsilon/2},\\
      \#\{\text{short entries of }\sigma\}&\le o(1)\,j .
 \end{split}                                                       \tag{105}
\]
The vanishing fraction is given below. In any remaining word there are at most \(k^{1-\theta-\epsilon}\) gaps longer than \(k^{\theta+\epsilon}\), by counting positions. Thus all but a vanishing fraction of the internal spacings must be of order \(k^{\theta\pm\epsilon}\). Consecutive complementary visits are short. In particular the number of actual changes between the two parts of the inverse is \(2j-o(j)\) in the remaining words. The latter is a combinatorial assertion within the kept classes.

**Proof.** Write \(U=U_n,\ V=V_n\). Equations (69), (74) give
\[
  0\le U\le(1-g)I,\qquad U+V=R\le I,\qquad
                 V\le a(I-U)+d_0 I ,
 \qquad
  a=o(1),\qquad g,d_0=k^{-\theta+o(1)} .
\]
Here \(d_0\) is the second coefficient of (74), using (37) with the factorial bound at fixed smaller coupling. Increase \(d_0\) to at least \(g\) if needed. In particular \(H d_0=o(1)\). For \(|z|<(1-g)^{-1}\) set
\[
 \begin{split}
 G(z)&=(I-zU)^{-1},\\
 K_J(z)&=\sum_{m\in J} z^m V^{1/2}U^m V^{1/2},
       \qquad J=S=[0,H)\ \text{or}\ O=[H,\infty)
 \end{split}
\]
with integer indices. The operators \(K_S,K_O\) need not commute. At a fixed length use the coefficient of \(z^l\) in
\[
 z^j\langle s_F,G(z)V^{1/2}
          K_{\sigma_1}(z)\cdots K_{\sigma_{j-1}}(z)
                           V^{1/2}G(z)s_G\rangle                 \tag{106}
\]
for \(j\ge1\), and just \(\langle s_F,G(z)s_G\rangle\) for \(j=0\). Multiplication gives exactly the claimed strings. Crucially, each internal summand is positive for real nonnegative \(z\). By Cauchy–Schwarz over its square roots, its sum at complex \(z\) has norm at most the positive sum's norm at \(|z|\).

For a nonnegative scalar function \(f\) of \(U\), the norm of \(V^{1/2}f(U)V^{1/2}\) equals that of \(f(U)^{1/2}V f(U)^{1/2}\), by using the two products of an operator and its adjoint. Thus at radius 1,
\[
   \|K_S(1)+K_O(1)\|\le1,\qquad
                    \|K_S(1)\|\le a+H d_0=:\eta ,
\]
by \(V\le I-U\), then by the displayed upper bound on \(V\) with the partial geometric sum. The factor \(a\) is paid only once for **all** short spacings.

Use first the radius \(p=1+g/8\). We have \(\|G(z)\|\le 2/g\),
\(\|K_O(z)\|\le8/7\) since \(1-p\lambda\ge(7/8)(1-\lambda)\) on the spectrum of \(U\), and \(\|K_S(z)\|\le2\eta\) since \(p^H\le e^{gH/8}\). For strings with \(m\) short entries, Cauchy extraction in (106) therefore gives
\[
   |c_{l,j,\sigma}|\le 4g^{-2} e^{-(l-j)g/16}
                           (8/7)^{j-1-m}(2\eta)^m .              \tag{107}
\]
The \(j=0\) case has bound \((1-g)^l\). For \(j\le kg/1000\) sum (107) over the ordered strings using \((8/7+2\eta)^{j-1}\le2^{j-1}\) eventually. The resulting sum including lengths and these \(j\)'s is exponentially small in \(kg\), absorbing the polynomial prefactors. For \(j>kg/1000\) with \(m\ge\tau_k j\), take
\[
                    \tau_k=4/\log(1/(2\eta)).
\]
Eventually \(0<\tau_k<1\) and \(\tau_k\to0\). Even \(2^{j-1}\) strings cost at most \(4g^{-2}(16/7)^j e^{-4j}\) together by (107), since \(j\le l\) for nonzero coefficients. Again the sum is exponentially small in \(kg\).

For the upper count use the smaller radius \(p'=1-2d_0>0\). Now \(\|G(z)\|\le1/(2d_0)\), \(\|K_S(z)\|\le\eta\), and \(\|K_O(z)\|\le a+1/2\). The last estimate follows by bounding the full geometric sum with \(V\le a(I-U)+d_0 I\), since \((1-\lambda)/(1-p'\lambda)\le1\) and \(d_0/(1-p'\lambda)\le1/2\). Consequently the **sum of absolute values over all ordered strings** at \(j\ge1\) costs at most
\[
                 (2d_0)^{-2}e^{4 k d_0}(3/4)^{j-1}
\]
eventually, using \(-\log(1-2d_0)\le4d_0\). Sum for \(j\ge 32 k d_0\) and over the lengths. Since \(\log(4/3)\ge1/4\) this is exponentially small in \(kd_0\). The surviving interval \([kg/1000,32kd_0]\) lies inside (105) for large \(k\). This proves (105), for instance with \(\delta=(1-\theta)/2\). No absolute sum over individual field paths was taken. The result distinguishes isolated visits from repeatedly visiting the high part in a short burst.

**Independent way to see the relevant scale.** For real \(p\ge0\) the scalar inequality \(pV\le I-pU\) is equivalent to \(pR\le I\). When \(I-pU>0\) it is also equivalent to \(p(K_S(p)+K_O(p))\le I\) by the two-product identity. Thus the potentially critical quantity is the full positive sum over spacings, even though individual short spacings cost very little. This algebra by itself supplies no strict inequality at \(p=1\). The actual estimates in this section are (105)–(107).

### 24. What remains

**FAILED for the unrestricted SU(2) sum at unit coupling.** The large-coupling estimates just proved suppress histories missing specified degrees, histories with too few visits in the middle, and histories with the wrong spacing profile. A surviving word can meet all these conditions. In (106) the price on \(K_S\) is real, but \(K_O(1)\) is bounded above only by one. The calculation has no strict loss for long strings of the ordinary factors. The failed repeated-face estimate in §15 is a different insufficient bound. Neither failure implies the existence of slow Wilson modes.

**GUESS for continuation.** Keep the exterior field dependence of two successive ordinary gaps. For instance split \(K_O(1)\) into intervals \([m,2m)\) and ask whether the directions nearly maximizing the sum can remain aligned after a second such interval at a different degree threshold. The estimates above used only the total mass of the positive operators at a single threshold. At two nested thresholds the differences of variational inverses come from nested projections in the *same* intervening energy. An attempted gain must exploit the Wilson matrix elements between these projections. Pure scalar majorization can saturate the single-threshold bound, since for scalar \(U=1-V\) with \(0<V<1\), \(V\sum_{m\ge0}U^m=1\). This example is an algebra check only. It is not a construction on the Wilson field. I have no proof of such a two-threshold loss. I also have no estimate carrying the strong-coupling gap of §§12–14 along a continuum trajectory.

### 25. Continuation on the unrestricted signal

**ARGUED.** Incoming SHA-256 `f70bba918cbdb89aedaa6dfed80461699158e0f2045ec1bb762cd398be8727ac`. Sections 1–24 remain earlier author work. The count in §23 permits the ordinary spacings. I will first try to keep terms on a common square together, and to use the local gauge constraint before bounding them. A separate possibility is to integrate a whole family of links at once. I use the actual Wilson density. No estimates of previous sessions are assumed unless rederived or explicitly identified.

#### 25.1 The target of this calculation

**ARGUED.** A high degree on a single link can be shared between all six of its staples. High total degree on a *particular plaquette* has just one source that raises it by four in one application of the Wilson drift. Keep that source as a map between colour spaces. This suggests measuring what flux must pass around **one square in one return**, with all other degrees and the exterior free. A sum over arbitrary individual spins does not answer this question.

I work with §2's law and metric. Take \(1\le\beta\), \(b=1+\beta\). The estimates also hold for any fixed \(0<\beta<1\) with constants allowed to depend on it. The intended range is \(n/b\) large. Define
\[
 F_m=(m/(2e\beta))^{m/4},\quad F_0=1,\qquad
 h_n=b^{3/4}n^{1/4},\qquad
 p_n=F_{4n}^{-2}=\left({e\beta\over 2n}\right)^{2n}.             \tag{108}
\]
Here \(m\) is the sum of the four polynomial degrees. The factor two in \(p_n\)'s base matters even when the leading logarithmic estimate of §18 is known.

On each of the squares in the list of §17.2 use Haar harmonic coordinates on its four links, with all other variables left as parameters. For degrees \(d_1,\ldots,d_4\) around the oriented square, each corner has two symmetric spinors, of degrees \(a,b'\) given by the meeting links. Label their total SU(2) representation by its degree \(j\), twice the spin. The four labels are compatible since the two ends of each link use different spinors. They act on scalar functions in the fixed frame, leaving any row indices alone. Let \(\mathcal B_p(n,L)\) consist of the blocks
\[
     4n\le m\le4n+7,\qquad
        \max_i |d_i-n|\le L,\qquad \max_v j_v\le L .              \tag{109}
\]
The symbol \(p\) on \(\mathcal B\) denotes a plaquette. We will use a width of order \(h_n\) on the individual links and corner labels. These are joint conditions. They leave open a great many states with every single link at high spin. In particular the total degree need only be observed on eight successive integers.

### 26. The exact four-link multiplier

**PROVED.** At a vertex with degrees \(a,c\) change one spinor by the antisymmetric unitary so the invariant pairing becomes \(t=x_1y_2-x_2y_1\). Use the factorial monomial norm of §5. Put \(D_t=\partial_{x_1}\partial_{y_2}-\partial_{x_2}\partial_{y_1}\). The summands of fixed bidegree are
\[
        t^s\ker D_t\big|_{a-s,c-s},\quad
      0\le s\le\min(a,c),\qquad j=a+c-2s .
\]
Indeed \(D_t\) is adjoint to multiplication by \(t\). Their commutator is \(2+N_x+N_y\) with \(N\) the degree operators. Thus on the indicated summand \(D_t t\) is the scalar \((s+1)(a+c-s+2)\). This proves orthogonality and gives the decomposition by splitting off the orthogonal complement of the range of \(t\) successively. The kernel has dimension \(a+c-2s+1\) at the reduced degrees by injectivity of multiplication. The orbit of \(x_1^{a-s}y_1^{c-s}\) spans it, since expanding simultaneous linear substitutions gives \(j+1\) nonzero vectors of distinct torus weights. Raising and lowering the common weight connects them all. This is the stated irreducible spin.

Let \(R_{\bf d}\) be §5's four rises. Its singular value on these corner labels, **in Haar**, is
\[
 {1\over2}\prod_v r_v,\qquad
 r_v^2={ (s+1)(a+c-s+2)\over
            \sqrt{(a+1)(a+2)(c+1)(c+2)}} .                     \tag{110}
\]
Each \(s\) increases by one. Indeed on the rank-one matrices §5 gives half the product of the four pairings. A degree \(a\) link contributes a factorial-to-Haar ratio \((a!)^2(a+1)\) in squared norms. Split its successive ratio \((a+1)(a+2)\) equally between its two ends. This proves (110). For \(a\le c\) the numerator is largest at \(s=a\), where the ratio squared is \((a+1)(c+2)/((a+2)(c+1))\le1\). Thus \(r_v\le1\), with equality for equal degrees in the singlet. Independently, on \(f=\chi_l(U_p)\), the character of degree \(l\), the raising coefficient is \(1/2\) by the geometric sum of weights on a diagonal SU(2) matrix. The character has norm one by integrating one link. This checks the normalization on the maximal channel.

One nuance in using (110) is that \(r_v\) need not be small when \(a,c\) are unequal and \(s\) is maximal. We will use the following combined bound. Put \(J=\max j_v\), \(m=\sum d_i\), \(E=\sum_i d_i(d_i+2)\). When \(m\) is large and the all-lower predecessor exists, the factor for the leading transition satisfies
\[
             {m^2\over4E}\prod_v r_v({\rm predecessor})
                    \le 1-c_0 (J/m)^2+C/m .                    \tag{111}
\]
In fact \(\sum d_i^2=m^2/4+\sum(d_i-m/4)^2\). If some \(|d_i-m/4|\ge J/8\), this proves the claim. Otherwise at a vertex attaining \(J\) the two degrees differ by at most \(J/4\). For input degrees \(a,c\) at this vertex the difference of the numerator in (110) from its maximum is
\[
             { (j+1)^2-(|a-c|+1)^2\over4}.
\]
The denominator is at most \(C m^2\) and \(j=J\). This gives (111), with no assumption that the exterior itself is a singlet.

**PROVED, two changes of sign.** In multiplication by \(h_p\) on scalars, any shift with three rises and one lowering has norm at most \(C((J+1)/m)^2\) on a prescribed input block. Here and below a numerical constant may change. If \(J\ge m/16\) use the norm bound one. Otherwise the degrees are comparable to \(m\) since adjacent differences are at most \(J\). For a lowered link the multiplier is the Haar adjoint of raising by the conjugate entry. The conjugate SU(2) matrix is the original matrix with both indices rotated by the real antisymmetric unitary. Thus at a vertex with one rise and one lowering the pairing becomes, up to sign, \(x\cdot\partial_y\) or \(y\cdot\partial_x\) in factorial norms. For clarity, contracting \(x_1y_2-x_2y_1\) against the rotated derivatives \((\partial_{y_2},-\partial_{y_1})\) gives \(-x\cdot\partial_y\). Its normalization for raising \(a\) and lowering \(c\) divides by \([(a+1)(a+2)c(c+1)]^{1/4}\). These operators commute with the common rotations and annihilate \(t\). The squared norm of \(x\cdot\partial_y\) on this summand is \((a-s+1)(c-s)\). Indeed its adjoint is \(y\cdot\partial_x\). Apply the product to the highest vector \(t^s x_1^{a-s}y_1^{c-s}\), then rotate. This gives \(C(J+1)/m\) after normalization. There are two such vertices. The other vertices are bounded by (110) or its adjoint. This proves the estimate. All these shifts preserve the four \(j\)'s. For the scalar operator \(\sum D_i h_p\cdot D_i\) the multiplier on a shift from \({\bf d}\) to \({\bf e}\) is multiplied by
\[
               (12+E_{\bf d}-E_{\bf e})/2 .                    \tag{112}
\]
This is the product rule for the square Laplacian. It includes the factor \(-m\) on four rises. The same reasoning gives the one-link version with 3 in place of 12 for a different face touching the square at one link.


#### 26.1 A norm for going backwards

**PROVED.** Multiply Haar norms blockwise by the product of the four factors \(w\) given by
\[
     w(a,c,s)^2=
       {\sqrt{a!(a+1)!\,c!(c+1)!}\over s!(a+c-s+1)!} .           \tag{113}
\]
Write \(\|\cdot\|_\diamond\) for the resulting orthogonal sum norm. Each \(w\) is at most one and at least \(e^{-C(a+c+1)}\), by the factorial ratios or the binomial formula. For the upper bound compare first at \(s=\min(a,c)\) and then decrease \(s\). The ratio \(w(a+1,c+1,s+1)/w(a,c,s)\) is \(1/r_v\). Thus \(R_{\bf d}\) is exactly one half an isometry in this norm. Its left inverse on the image, extended by zero on the other summands, has norm two and preserves all four vertex degrees. We will use this inverse throughout the descent.

Here are the costs of other moves, including the case of very uneven degrees. On raising a single link of degree \(a\), multiplication by any matrix entry has bounded norm. On lowering that link its norm on the block is at most \(C(m+1)/a\). To prove this at one end, the normalized raising operation in factorial norm is multiplication by \(x_i\) divided by \([(a+1)(a+2)]^{1/4}\), of norm at most one. The endpoint value of \(s\) either stays or increases by one. In the first case the squared weight ratio is \(\sqrt{(a+1)(a+2)}/(a+c-s+2)\le1\). For the second write the vector \(t^s g\) with \(D_t g=0\). In \(x_i g\) the part divisible by \(t\) in the decomposition above is \(t(\pm\partial_{y_{3-i}}g)/(j+1)\). This follows by applying \(D_t\) and the commutator, since the derivative is again in the kernel. The ratio of squared ladder factors from \(g\) and its derivative is
\[
        {(s+1)!\,(j+1)_{s+1}\over s!\,(j+2)_s}=(s+1)(j+1),
\]
where the subscript denotes rising factorial. The squared weight ratio is \(\sqrt{(a+1)(a+2)}/(s+1)\). The derivative costs at most \(\sqrt{c-s}\). Hence the squared normalized cost is at most \((c-s)/(j+1)\le1\). For lowering, the unweighted adjoint at the end has norm at most one. The squared weight ratios for reducing \(s\) by one and keeping \(s\) are \(s/\sqrt{a(a+1)}\) and \((a+c-s+1)/\sqrt{a(a+1)}\), respectively. Multiplication of the two endpoint bounds gives the claim. These operations cost only bounded branching, in either direction.

When all four degrees are comparable with \(m\), the three-rise one-lowering estimate holds also in this norm. At the two mixed corners the final \(s\) stays unchanged, and the squared ratio for a rise and a lowering there is \(\sqrt{(a+1)(a+2)/(c(c+1))}\). At the two pure rises the norm is exactly one before the global \(1/2\). This verifies the assertion directly. These estimates concern maps between the indicated coefficient spaces. They require no weighted bound on an arbitrary tangent rotation acting alone.

### 27. Upper price from the one-form equation

**PROVED.** For \(z=1_{[0,1]}(H)z\) and any list of squares of bounded multiplicity, let \(\Pi_{p,\ge M}\) denote Haar projection to total degree at least \(M\) on \(p\), acting on all frame coefficients. For \(n\ge Cb\),
\[
 \left(\sum_p\|\Pi_{p,\ge4n} z\|_{H^1(\mu)}^2\right)^{1/2}
             \le F_{4n}^{-1} e^{C h_n}\|z\|_\mu .                \tag{114}
\]
Here \(H^1\) sums the ordinary coefficient norm and first frame derivatives in all links. The same bound holds retaining any collection of blocks above the threshold, also if only rows in \(p\) are retained. In particular it holds for (109) with no lower bound on \(L\).

Use the removed probability \(\mu_p^\circ\) of §17.2, Haar on the square, with both density ratios bounded by \(e^{Cb}\). A block \(D=({\bf d},{\bf j})\) specifies all eight integers. For \(m>0\) let \(A_D\) be the supremum over unit \(z\) in the band of
\[
 \left(\sum_p\|J_1\Pi_{p,D}z\|_{\mu_p^\circ}^2\right)^{1/2}.
\]
All squares use a chosen cyclic order. The derivatives in the norm need not preserve \({\bf j}\), but their squared sum uses \(E_D\) on the square and the unmodified exterior derivative square. In particular the undifferentiated norm costs at most \(A_D/\sqrt{E_D}\). For any positive block these quantities are at most \(e^{Cb}\). For the inside derivative use the one-square Haar energy, sum by incidence and use (1). For exterior derivatives use the positive inside Haar gap applied to that derivative, then the second derivative bound for the unit band in §17.2. That bound at order two follows also by applying the scalar identity (1) to \(dz_i\) for each coefficient, and using \(Lz=Hz-A_{\rm frame} D_{\rm frame}z-Vz\) with \(V=O(b)\). This avoids a volume factor.

Separate on the left of the equation the scalar Haar Laplacian of the four links and the exterior operator of the removed law. The latter is the one-form operator on exterior rows and the scalar operator on inside rows. It commutes with \(D\)'s projection. Its energy plus the inside scalar energy is at least \(A_D(z)^2-Cb A_D(z)^2/E_D\) by (1), with \(A_D(z)\) denoting the quantity before the supremum. The omitted inside frame terms are first order with constant coefficients and bounded zero order. They preserve the link degrees and change corner degrees by bounded amounts. Indeed a generator on a spinor is \(x_i\partial_{x_k}\) in linear combination, which changes the degree label by at most two by the endpoint decomposition. Their operator cost is \(C(m+1)\) on a block. The removed action adds the following terms on the right, apart from signs.

* Scalar drift of the distinguished square. This is (112) times \(\beta\). The input degrees for four rises are \(d_i-1\), with unchanged \({\bf j}\). Any three-rise one-lowering term gains the two mixed-corner factors of §26.
* Scalar drift of other touching faces. Only one of the four links occurs and the input total changes by one. The cost is \(Cb\) times the full derivative norm of the input block.
* The change in Hessian and frame multipliers costs \(Cb\) times the undifferentiated norm. Degrees shift by at most one per link, in total by at most four. These terms have bounded incidence on the row indices. Only a bounded number of labels can contribute to any output, by the endpoint calculation. This remains true with a differentiated matrix entry of a face, which is still linear on each of its links.

Project, pair against the projected vector and sum over \(p\). The \(Hz\) term costs \(A_D A_D(z)/E_D\), since \(Hz\) belongs to the band and has norm at most one. Divide by \(A_D(z)\) and take the supremum, omitting zero denominators. In particular the coefficient of \(A_{D-}\) from four rises, before absorbing the left error, is exactly bounded by
\[
   {\beta(m-4)\over 2\sqrt{E_D E_{D-}}}\prod r_v(D-)
       \le {2\beta\over m}(1-c_0 (J/m)^2+C/m).                  \tag{115}
\]
Here \(D-\) is the all-lower predecessor, and \(E_{D-}=E_D+O(m)\). An absent input gives zero. The \(O(b/m^2)\) absorption is covered by \(C/m\) for \(m\ge Cb\).

For detail on the comparison fix a large constant \(B_0\) and use the majorant
\[
        a_m=F_m^{-1}\exp(B_0 b^{3/4}m^{1/4}),\qquad m\ge1 .
\]
Choose \(m_0=C_{B_0} b\) rounded up large enough that this decreases above \(m_0-8\). Freeze it at any \(M\ge m_0\) for larger indices. At \(m\ge m_0\) the ratio \(a_{m-u}/a_m\) for \(0\le u\le4\) is at most \((m/(2\beta))^{u/4}\exp[-B_0 u(b/m)^{3/4}/4]\), by integrating the log derivative, also after freezing. Forward ratios are at most one. In units of the supremum of \(A_D/a_m\) for \(m\ge m_0-4\), the contributions at \(m\ge m_0\) are therefore bounded as follows, writing \(x=b/m\).
\[
\begin{array}{c|l}
\text{four rises} &(1-c_0(J/m)^2+C/m)e^{-B_0 x^{3/4}}\\
\text{three rises on the square}&C x^{1/2}((J+1)/m)^2\\
\text{other square drift}& C x\\
\text{other faces' drift}&C x^{3/4}\\
\text{inside frame, changed multipliers, band source}&C/m .
\end{array}
\]
For example a changed multiplier costs \(Cb/m^2\) before the worst ratio \(m/(2\beta)\). The second line uses that the input and output \(J\)'s agree. Choose \(B_0\) large first, then \(C_{B_0}\) large. Using \(e^{-t}\le1-t/2\) for \(0\le t\le1\) absorbs the second line in the corner loss and the remaining errors in the exponential loss. The sum is strictly below one. For fixed freeze the supremum is attained if nonzero, since \(A_D\to0\) as \(m\to\infty\) by using one more inside derivative and the second derivative estimate. Thus it is bounded by the four initial totals, with ratio at most \(e^{Cb}\). Remove the freeze. The polynomial number of blocks per total and the geometric tail above \(4n\) are absorbed in \(e^{C h_n}\), including the final density comparison. This proves (114).


### 28. Lower price from the scalar divergence

**PROVED.** Return to the **original** split. Let \(Y\) be the time links and \(X\) the spatial links. For each \(i\in Y\) choose just one incident square \(p(i)\), by any rule fixed before seeing the field. These squares need not be disjoint. Define
\[
 B_i u_i=\Delta_i^{-1}\delta_i^0 u_i,\qquad
 {\cal M}_n(u_Y)^2=\sum_{i\in Y}
    \|\Pi_{p(i),\mathcal B(n,K h_n)}B_i u_i\|_{\mu_{p(i)}^\circ}^2. \tag{116}
\]
The superscript 0 means Haar, \(\Delta_i\) is the positive Haar scalar Laplacian, and its inverse omits constants. The projection acts on the resulting scalar. Each summand tests just one row, including how it depends jointly on the other three sides. All remaining links are parameters. For sufficiently large absolute \(K\) and \(n/b\), uniformly in all periods,
\[
 \boxed{\quad
 \|u\|\le F_{4n} e^{C h_n}
          \left(\sqrt{Q(u)}+{\cal M}_n(u_Y)\right).\quad}          \tag{117}
\]
The same proof works for any two groups with the bound (5) on the other group and its polynomial version at fixed smaller coupling. In particular it works for §7's split. We do not require that the other three sides belong to \(Y\). This is why the original split is available.

#### 28.1 Starting and ending the descent

Here are details of the error norms. Write \(q=\sqrt{Q(u)}\), initially with \(\|u\|=1\). In each copy indexed by \(i\in Y\) write \(p=p(i)\). In the removed law, let \(f_{\bf d}\) be the scalar potential on the four inside rows at a positive tuple as in (70). The tuple includes zeros as long as \(m>0\). Before splitting into corner labels,
\[
    u_{\bf d}=d f_{\bf d}+e_{\bf d},\quad
       \left(\sum_{i,{\bf d}}\|e_{\bf d}\|_{\mu_p^\circ}^2\right)^{1/2}
                  \le e^{Cb}q .                                  \tag{118}
\]
For completeness the inside potential is \(E_{\bf d}^{-1}\delta^0_p u_{\bf d}\) on the square. The inside difference has zero Haar divergence and its norm is bounded by its curl by (1) in Haar. On an outside row the error is that same potential map applied to the mixed curl, with norm at most \(1/\sqrt{3}\). Each curl pair is used only boundedly many times. All frame derivatives commute with the projection to separate degrees. The constant tuple on inside rows costs \(e^{Cb}q\) too, since a Haar-constant frame row has curl given by the Lie brackets, spanning that row. The density ratios are paid once. For \(d_i>0\) on the chosen row, \(B_i d_i f_{\bf d}=f_{\bf d}\), here writing \(d_i\) on a function for differentiation. Its operator norm on rows is at most \(1/\sqrt3\). Consequently on the terminal shell (109), where all four degrees are positive for \(n/b\) large, the square-sum norm of the indicated \(f\)'s is at most \({\cal M}_n+e^{Cb}q\). For all terminal tuples together it is at most
\[
                 F_{4n}^{-1} e^{C h_n}+e^{Cb}q.                 \tag{119}
\]
Indeed replace \(u\) by \(z=1_{[0,1]}(H)u\), at cost at most \(q\) in original norm, before forming the inside potentials. Use the bounded incidence of the inside rows and (114) on \(z\).

For the other end assume \(q\le e^{-C_1 b}\) with \(C_1\) large. Otherwise (117) already follows with adjusted constants. By (5), (1) and the cross term bound \(Cb\|u_Y\|\), one has \(\|u_Y\|\ge c b^{-C}\). Thus the squared norm of \(z_Y\) in the respective removed laws is at least \(e^{-Cb}\). Keep on those rows only the tuples with \(1\le m\le m_0\), \(m_0=\lceil C_2 b\rceil\) with \(C_2\) large and fixed. The constant tuple costs \(e^{Cb}q\) in norm. The larger tuples can be made smaller than any specified \(e^{-C_3 b}\) by (114) at a sufficiently large \(C_2\). Hence pairing the retained \(z_i\) against \(u_i\), in the removed laws, and using (118), gives
\[
    e^{-C b}\le
       \left|\sum_{i,1\le m\le m_0}
            \langle g_{i,{\bf d}}, f_{\bf d}\rangle_{\mu_p^\circ}\right|. \tag{120}
\]
Here \(g\) is obtained from the indicated rows of \(z\) by Haar divergence on the chosen link and tuple projection. We may increase \(C_1\) after fixing the lower bound. Only low tuples are used to start. Passing to corner labels is done after forming the scalar pairing. In particular we need no commutation of a frame derivative with the corner projections.

#### 28.2 Tests of variable order

**PROVED.** We give the order dependence because paying \(C n^2\) on every exterior Laplacian in (71) would lose the constant in (108). For any \(\epsilon>0\) small and order \(r\), put
\[
 Z=C_\epsilon b+\epsilon(r+1),\qquad
 |g|_{r,Z}=\max_{0\le l\le r} Z^{-l}\|J_l^{\rm out}g\|.
\]
Use the direct sum of removed exterior probabilities, the dual of (113) on coefficients, and the chosen row labels. Then the following bounds hold, with \(C\) independent of \(\epsilon\).
* The exterior \(L^\circ\) costs \(C Z^2\) from order \(s+2\) to \(s\), for \(s+2\le r\).
* A prescribed exterior derivative or adjoint costs \(C_\epsilon Z\) for one order. A bounded local multiplier made of a bounded number of matrix entries or their fixed derivatives costs \(C_\epsilon\) without loss of order.
* The initial tests in (120) cost \(e^{C_\epsilon b}\) at order \(r\), also after restricting to any list of initial blocks.

To verify these statements use §3's product rule with \(l/Z\le1/\epsilon\). Moving \(J_l\) through \(L^\circ\) costs at most \(C b l(1+C/Z)^l\) after scaling, by the differentiated drift formula in §3. This is at most \(Z^2\) on increasing \(C_\epsilon\), since \(l\le Z/\epsilon\). The undifferentiated divergence bound on \(J_l\) costs \(C(Z^2+\sqrt b Z)\), independently of \(\epsilon\). This proves the first assertion. For a prescribed derivative take it among the full array, and for its adjoint add its bounded drift using the same product rule. The multiplier sum costs \((1+C/Z)^l\). For the full band vector \(z\), the induction of §17.2 gives \(\|J_l z\|\le Z^l\), \(l\le r\). Indeed the right side in the induction for the squared next norm, assuming the previous ones, is at most
\[
 Z^l\big[(1+Cb(l+1)(1+C/Z)^l)Z^l+C A_{l+1}\big],
\]
with \(A_{l+1}\) the supremum on the band. This uses (1)'s scalar frame equation, including derivatives of its local potential. The coefficient of \(Z^l\) inside brackets can be made at most \(Z^2/2\), and \(C/Z\) small. This proves the induction starting at zero. Projection to low degrees in (120) commutes with the exterior derivatives. The inside divergence costs \(C m_0\) there, the density comparison costs \(e^{Cb}\), and (113)'s dual conversion at \(m\le m_0\) costs \(e^{Cb}\). The selected rows are summed only once. This proves the assertions. It is essential that the constant on the pure \(L^\circ\) term can be chosen independently of the slope \(\epsilon\).

#### 28.3 The recursion and its sources

**PROVED.** Project the scalar \(\delta u\) onto \({\bf d}+{\bf1}\) in the removed law, split by corners, and use (118). The scalar Haar part plus the drift of the non-touching faces gives \((E_{{\bf d}+{\bf1}}+L^\circ) f_{{\bf d}+{\bf1}}\). In this formula \(L^\circ\) acts only in the exterior. The distinguished face gives \(\beta m R_{\bf d} f_{\bf d}\) and its other shifts by (112). Any other touching face meets just one link of this square. Its interior drift has the one-link coefficient of (112), and its exterior drift has one prescribed derivative and a coefficient linear on that link. No exterior constant-tuple row can supply an output positive in all four degrees. This derives (71) without imposing a cutoff on \(u\).

Solve this equation for \(f_{\bf d}\) by the left inverse of §26.1 divided by \(\beta m\), and move the coefficients back onto the tests. The current vertex labels pass unchanged into the all-raised output. If a term uses any of the errors in (118) or the original scalar divergence it is a source and we stop it. In the dual test norm at order one all these source pairings together cost at most
\[
                 e^{Cb}(1+n+Z)^C q                            \tag{121}
\]
times that norm, for totals up to \(4n+7\). Here and in the recursion one may project the test to any specified predecessor and successor blocks. To see (121), the unweighted Haar norm of a test is at most its dual norm by \(w\le1\). The left inverse has dual norm two. Move the divergence on the errors onto the test in Haar and the exterior law, restoring the touching drift by a multiplier of size \(Cb\). Inside derivatives cost \(C(n+1)\). For the single scalar \(\delta u\), at a positive output link write the test as the Haar divergence of its gradient divided by that link eigenvalue. Move this one divergence onto \(\delta u\) in the removed law, then pass to \(\mu\) and group the tests by link and frame index. Each such link occurs in a bounded number of copies. The full weighted divergence of this array pairs against just one \(\delta u\). Its norm is bounded by (1) above by the first derivative norm plus \(C\sqrt b\) times its norm. The density ratio and its first derivatives cost \(e^{Cb}\), and inside tests have bounded degree \(4n+7\). This proves (121). In particular there is no factor equal to the number of plaquettes.

Follow the resulting substitutions from a low tuple until reaching a source or total \(m\ge4n\). For the following bookkeeping normalize the potential at total \(m\) to \(F_m f_{\bf d}\). Thus a step of total increment \(u\) costs the old operator bound times \(F_m/F_{m+u}\le (2\beta/m)^{u/4}\). A source at total \(m<4n\) costs the additional factor \(F_m\le F_{4n}\) for \(n/b\) large. Initial renormalization costs at most \(e^{Cb}\). The terminal \(F_m\) is at most \((1+n)^C F_{4n}\) for \(4n\le m\le4n+7\).

Call the scalar inside Laplacian and the exterior Laplacian the two principal choices. Both add one to each degree and preserve all \(j_v\). Write \(t\) for the number of other choices along a branch, \(l\) for the number of exterior Laplacians. Use \(r=2l+t+1\) in §28.2. This is enough to move every derivative, including a possible source derivative. All estimates are on the adjoints to the corresponding pairings. Put \(D_*=m_0+2t+1\). Each degree differs from the current \(m/4\) by at most \(C D_*\), and \(J\le C D_*\). In fact the other changes on the distinguished face preserve every vertex label and advance each degree by zero or two. A different face advances three by one and the fourth by zero or two. It changes the two adjacent vertex labels by one in absolute value. In particular all degrees are nondecreasing.

The principal inside step costs at most
\[
 {4E_{{\bf d}+{\bf1}}\over m^2}
      \le 1+C/m+C\min(1,D_*^2/m^2).                            \tag{122}
\]
This follows from the orthogonal deviation from the mean of the four degrees. The principal exterior step costs \(C Z^2/m^2\) with an absolute \(C\). These constants use exactly the factor two for the inverse. At the inside step there is no additional coefficient norm, choice of indices or norm conversion.

For the other steps temporarily set aside a factor \(C(m+1)/a\) for each lowering in the multiplication, \(a\) the larger degree there. By (113) and its consequences the following are upper bounds, using constants large enough to cover the finitely many shifts and neighbouring faces.
\[
\begin{array}{c|c|l}
 \text{origin}&\text{increment}&\text{normalized cost}\\ \hline
 \text{square with one lowering}&2&
        C(\beta/m)^{1/2}\min(1,C D_*^2/m^2)\\
 \text{square with }k=2,3,4\text{ lowerings}&2k&
        C(\beta/m)^{k/2}\\
 \text{other touching face}&u=3,5&
        C_\epsilon(\beta/m)^{u/4}(1+Z/m).
\end{array}                                                       \tag{123}
\]
For the first row use the two mixed vertices when \(m\) exceeds a sufficiently large multiple of \(D_*\). For the other values enlarge the constant in the minimum and use the entry bound. For the first two rows (112) costs \(C(m+1)\), cancelling the \(m\) in the divisor. For the last row use the one-link identity or the exterior test derivative of §28.2. A test multiplier in the exterior uses only boundedly many variables. The principal steps have no such multiplier.


#### 28.4 Summing all branches

**PROVED.** The cost of the set-aside factors in (123) is at most \(e^{C(b+t)}\) per path. For \(m>C D_*\) each factor is bounded. Earlier, at the \(v\)-th lowering of the same link, \(a\ge2v\) since that link advances by two. Hence their product per link in this early part is at most \((C D_*)^k/k!\le e^{C D_*}\) for \(k\) such steps. Multiplying (122) at distinct positive integers costs at most \((1+n)^C e^{C(b+t)}\) by the harmonic sum and the sum of \(\min(1,D_*^2/m^2)\). The factors \(1+Z/m\) together cost \(\le 2^t e^Z\) since their \(m\)'s are distinct, by expanding over subsets of size \(k\) and using \(m_1\cdots m_k\ge k!\).

The sum over the \(l\) positions of the exterior Laplacians costs at most
\[
                      {(C Z)^{2l}\over (l!)^2}.                 \tag{124}
\]
Indeed the coefficient of \(y^{2l}\) in \(\prod_{m\ge1}(1+y^2/m^2)\) is an upper bound before the numerator factor. The log of this product at \(y>0\) is bounded by the integral from 0 to infinity of the decreasing summand \(\log(1+y^2/x^2)\), at most \(C y\) by splitting at \(y\). Take \(y=l\) for \(l>0\), and use \(l!\le l^l\). It follows that after including \(e^Z\) we can sum (124) in \(l\) at cost \(e^{C(b+t)}\). In detail \(Z\le C_\epsilon b+\epsilon(2l+t+2)\). For fixed sufficiently small \(\epsilon\), when \(l\ge C' (C_\epsilon b+t+2)\), use \(l!\ge(l/e)^l\) and the absolute constant in (124) to get a geometric bound \(2^{-l}\). For lower \(l\) use \(Z\le C''(C_\epsilon b+t+2)\) and sum the exponential series squared. The \(C_\epsilon^t\) from the other steps can now be included in \(e^{C(b+t)}\). This argument explains the variable order of the tests.

The remaining weight for an exceptional position \(m\) can be taken to be
\[
 w_m'=(\beta/m)^{3/4}
                  +(\beta/m)^{1/2}\min(1,C D_*^2/m^2).
\]
The higher powers when \(m<\beta\) cost a total factor at most \(e^{Cb}\) by \(\prod_{m\le\beta}(\beta/m)^2\le e^{2\beta}\). Summing \(w'_m\) through \(4n\) costs \(C(h_n+\sqrt{b(b+t)})\), by summing below and above \(D_*\) separately. For the \(t\) positions this gives the \(t\)-th power divided by \(t!\). Choosing positions by current total is legitimate. Given the initial block, the two sets of occupied totals and the indicated exceptional choices, every other step is the unique inside step. Incompatible specifications contribute zero. Stopping at a source requires at most another \(4n+1\) choices. The bounded branching at the exceptional steps costs \(C^t\), with no such factor on principal steps. Polynomial factors in \(n,Z\) in (121) are bounded by \((1+n)^C\) since \(t+l\le 2n+1\) and \(b\le n\).

We have obtained, apart from \((1+n)^C e^{Cb}\), the bounds
\[
     \sum_{t\ge0}{[C(h_n+\sqrt{b t})]^t\over t!}\le e^{C' h_n},
 \qquad
     \sum_{t\ge K' h_n}{[C(h_n+\sqrt{b t})]^t\over t!}
                  \le e^{-A h_n}.                              \tag{125}
\]
The second holds for any fixed \(A\) on choosing \(K'\) sufficiently large. Indeed \(h_n\ge b\). Above \(K'h_n\) the ratio of the base to \(t/e\) is at most \(Ce(1/K'+1/\sqrt{K'})\). For the first estimate one may also split the numerator into the two powers using \(2^t\), and use the same factorial bound beyond a large multiple of \(b\) on the second power.

All terminal terms with \(t\le K'h_n\) lie in (109) for a sufficiently large \(K\). For these use (116)–(118). For the other terminal terms use (119) and the second estimate of (125), taking \(A\) large enough to absorb their \(q\)-independent part into half of (120). This is possible since \(h_n\) dominates \(b+\log(1+n)\) up to a constant. Choose \(n/b\) sufficiently large after \(K\) so that every tuple in the specified test has positive degrees. For all sources use (121). The polynomial number of initial blocks at \(m\le m_0\) is harmless. The result is (117). The proof was on smooth forms. The summands in (116) are bounded on coefficient \(L^2\) at fixed coupling, since one square's density ratio is bounded and \(B_i\) has bounded Haar norm. Approximation in the form norm gives (117) on its domain. This proof uses (5) for the initial mass, with the commutator and regularity estimates proved in §§2–4. It uses no gap in the full system.


### 29. The price in an unrestricted return with a specified component omitted

**PROVED.** Use the original time versus space split, or §7's split. Use a **new** \(U,V\) in this section. All returns are the true ones. Let \(\mathcal Y=\ker {\cal M}_n\) on the \(Y\) energy space and let \(P\) project onto \(D^{1/2}\mathcal Y\). In the notation of §7,
\[
         U=T^*P T,\qquad V=T^*(1-P)T,\qquad R=U+V .
\]
There are absolute constants such that with \(n/b\) sufficiently large,
\[
 \begin{split}
   I-U&\ge g I,\qquad g=p_n e^{-C h_n},\\
   V&\le a(I-R)+d_0 I,\qquad
                d_0=p_n e^{C h_n},\qquad a=e^{Cb}/n^2 .          \tag{126}
 \end{split}
\]
Thus at fixed coupling \(a=O_\beta(n^{-2})\). There is no thinning of the projection or freely chosen small label weight in (126). All components except the band (109) of one scalar potential on one incident square per row are allowed in \(U\).

Here is the connection to the crossing definition, rederived to specify exactly what is summed. Put \(A=H_X,D=H_Y,K=H_{YX}\) and \(T=-D^{-1/2}KA^{-1/2}\). At finite volume \(H\) has positive bottom by §2, hence \(H_{\rm diag}\le H+CbI\le C_{\rm vol}H\), which implies \(\|T\|<1\) by testing the normalized two-block form. The covariance is \(\langle dF,H^{-1}dG\rangle\), since the scalar Poisson inverse with constants omitted intertwines by differentiation and \(d^*d=L\). Eliminating the \(Y\) equation thus gives
\[
 \operatorname{Cov}(F,G)=\sum_{\ell\ge0}\langle s_F,R^\ell s_G\rangle,
 \qquad s_F=A^{-1/2}dF,\qquad \|(I-R)^{-1/2}s_F\|=\|F\|           \tag{127}
\]
for centered \(X\)-supported marks. In particular the source norms are at most one for unit marks. Each \(R\) uses both mixed Hessians once and the complete \(Y\) inverse between them. The other inverses are the complete \(X\) inverses. This gives exactly \(2\ell\) crossings. Positivity on the diagonal extends the identity to \(L^2\). No result about a crossing tail in row 2756 is used.

For \(h\) a unit input put \(x=A^{-1/2}h,\ y=-D^{-1}Kx,\ u=x+y\). Completing the square gives
\[
 \|D^{1/2}y\|^2=\langle h,Rh\rangle,\quad
 t^2=Q(u)=\langle h,(I-R)h\rangle,\quad
 \langle h,Vh\rangle=\inf_{v\in\mathcal Y}\|D^{1/2}(y-v)\|^2.
\]
The same minimization gives \(\langle h,(I-U)h\rangle=\inf_{v\in\mathcal Y}Q(x+v)\). Apply (117) and \(H_{\rm diag}\le H+CbI\) to obtain the first line of (126). This also shows why the price applies to the entire inverse between turns.

For the upper estimate let \(z=1_{[0,1]}(H)u,\ w=u-z\). Then \(\|u\|\le C\sqrt b\) by (5), \(\|w\|\le t\), and \(D w_Y=-K w_X-(Hz)_Y\) has norm at most \(Cb t\). The frame equation and (1) give \(\|J_1 w_Y\|\le C\sqrt b\,t\), \(\|J_2 w_Y\|\le Cb t\), exactly by applying the scalar differentiated energy bound to these coefficients. On each row of \(y\) remove its **entire** square Haar tail of total degree \(\ge4n\). What remains is admissible, since \(B_i\) preserves the four link degrees. On \(z_Y\) the removed energy norm costs at most \(F_{4n}^{-1} e^{C h_n}\) by (114) and (1). On \(w_Y\) the total-degree projection commutes with every frame derivative. In the removed law the square derivative gap on the tail is \(4n^2\). Apply it to the row and its derivatives, and pay the two density comparisons, giving cost at most \(e^{Cb}t/n\) in energy norm. Squaring the sum proves (126).

**A two-sided statement about the true field.** Let \(\rho=1-\|R\|\) on this box. Then
\[
         p_n e^{-C h_n}\le 1-\|U\|\le (1+a)\rho+p_n e^{C h_n}.   \tag{128}
\]
For the right side take approximate top vectors of \(R\). In particular on any boxes where \(\rho\le p_n\), at fixed coupling
\[
              \log(1-\|U\|)=-2n\log(2n/(e\beta))+O_\beta(n^{1/4}).
\]
This last statement is conditional on the displayed inequality about those boxes. We have not found boxes with \(\rho\to0\). The unconditional estimates are (126)–(128). Their constants inside the main exponential come from different calculations, the norm of the high-spin multiplier and a descending inverse using the corner norms. The \(O_\beta(n^{1/4})\) error allows subexponential factors. It does not determine a prefactor.

**PROVED, a per-turn loss.** For the coefficient with \(j\) uses of \(V\) in \(\ell\) returns, summed over orders, the absolute value for \(j\le g\ell/4\) is at most \(e^{-g\ell/4}\). Indeed on radius \(1/2\), \(\|U+zV\|\le\|U+V/2\|\le1-g/2\), by Cauchy–Schwarz on positive square roots. Extracting the coefficient costs \(2^j\). Thus at every fixed coupling the whole part missing this joint band, or visiting it too rarely, is charged at a positive volume-independent rate. In §7.1's argument the row weight preserves \(\mathcal Y\), since (116) tests one row at a time. Consequently the same bound (17) holds with the present \(g\). The comparison is not merely to low order in the action.

**Free check.** Use §7's split, with its alternating polarization, for the comparison that also makes many crossings. The Gaussian one-form equation is scalar Ornstein–Uhlenbeck plus the precision matrix on rows, by differentiating the drift. Both diagonal solves and both mixed steps preserve the row wave with coefficients linear in the transverse coordinates in §7.2. With exterior fixed these are affine on the four links. For the free test one may omit *every* polynomial degree at least \(4n\) in these four variables. Equivalently, an own-variable primitive of an affine exact row has degree at most two, using a centered Gaussian conditional solve for general affine rows as in §20.4. Such joint high-degree tests vanish on this sector. The constrained solve equals the whole solve on it, so \(V\) kills this sector. The return on the time Fourier coefficient with precision contribution \(b_q\) is the lazy two-step walk of §7.2 times \((2/(2+\omega^2+b_q))^2\). Its diagonal tail beyond \(C s^2\) for box side \(s\) is at most \(e^{-c C}\) by \(\omega^2\ge c/s^2\) and (127). Before \(\eta s^2\) its absolute contribution is at most \(C'\sqrt\eta+O(1/s)\) by §7.2's Fourier sum. The covariance at \(s/4\) tends to a positive number. Thus some length interval of ratio two at order \(s^2\) carries a nonvanishing signal along a subsequence. Every one of those returns avoids the joint test. Three independent colours with the normalized sum of the centered squares give the same answer. This comparison uses the free polynomial filtration. There is no Haar probability on a noncompact potential. In the original split the simpler comparison has no time-link crossings.

### 30. A charge for ordered strings of ordinary gaps

**PROVED.** The following applies at fixed \(\beta>0\), including \(\beta=1\). It gives a bound on **individual orders** even after satisfying the count and spacing tests. Fix \(0<\theta_0<\theta_1<1\), let \(k\) grow, and choose \(n\) with
\[
             k^{-\theta_1}\le p_n\le k^{-\theta_0}.
\]
Set \(L_n=\log(1/p_n)=2n\log(2n/(e\beta))\). In the interval \(k/2\le\ell\le k\), use the following exact decomposition of (127).
   
1. First group by \(\ell\) and the total \(j\) of band visits. Except for absolute sum \(\le e^{-k^\delta}\), one may keep just
\[
            k p_n e^{-C_4 h_n}\le j\le k p_n e^{C_4 h_n}.        \tag{129}
\]
2. Among those terms group by the **number** of internal gaps shorter than
\[
                H_0=\left\lfloor e^{L_n-C_5 h_n}\right\rfloor .
\]
The gap is the number of \(U\)'s strictly between consecutive \(V\)'s. Except for absolute sum \(\le e^{-k^\delta}\), at most \(C_\beta j/n^2\) gaps are short.
3. Now resolve every remaining word completely, including all gap lengths and both end runs. Each such matrix element is at most
\[
                       \exp[-j(L_n-C_6 h_n)]                     \tag{130}
\]
in absolute value. At each \(\ell,j\) removing **any** family of at most \(\exp[j(L_n-C_7 h_n)]\) of these words costs at most \(e^{-k^\delta}\) in total, also summed over the \(\ell,j\) in (129). In comparison even the number of all possible words at those \(\ell,j\) is at most \(\exp[j(L_n+C_8 h_n)]\).

All constants can be fixed in the stated order and \(\delta>0\) can be decreased finitely many times. For example a rule prescribing the next ordinary gap to within a list of \(e^{L_n-C_9 h_n}\) integers after seeing all the preceding ones, at every step, admits at most \((k+1)e^{(j-1)(L_n-C_9 h_n)}\) words. It cannot carry a persistent signal, even when the prescribed gaps have the right size. More generally the log of the allowable list sizes can be budgeted in total by a bound on the number of leaves. This is a statement about sums of Wilson matrix elements. No conditional probabilities for the words are asserted.

**Proof.** Use \(g,d_0,a\) of (126). At radius 2, \(U+2V\le I+d_0 I\) eventually, since \(a<1\). Hence \(j\ge4\ell d_0\) costs at most \(2^{-j}e^{\ell d_0}\). The lower side follows from §29's radius \(1/2\). Both omitted sums are exponentially small in a positive power of \(k\) because \(h_n=o(\log k)\). This proves (129).

Let \(G(z)=(1-zU)^{-1}\) and
\[
       K_E(z)=\sum_{m\in E} z^m V^{1/2} U^m V^{1/2}.
\]
They converge around the closed unit disk. For \(S=[0,H_0)\) and \(O=[H_0,\infty)\) restricted to integers one has
\[
             K_S(1)+K_O(1)\le I,\qquad
             K_S(1)\le (a+H_0 d_0) I\le C_\beta n^{-2}I .
\]
The first uses \(V\le I-U\). For the second use \(V\le a(I-U)+d_0 I\) between square roots of \(\sum_{m<H_0}U^m\), then interchange the products of an operator and its adjoint to bound the norm. Choose \(C_5\) sufficiently large in terms of (126). Coefficients in \(z,w\) of
\[
 z^j\langle s_F,G(z)V^{1/2}
        [K_O(z)+ w K_S(z)]^{j-1} V^{1/2}G(z)s_G\rangle           \tag{131}
\]
give precisely the first two groupings. At \(|z|=1,\ |w|=2\) the bracket costs at most \(1+C_\beta n^{-2}\) by positivity of the individual coefficients and the stacked square-root bound. Both end factors together cost at most \(g^{-2}\). Taking coefficients with more than a sufficiently large multiple of \(j/n^2\) short gaps gives \(\le g^{-2}e^{-c_\beta j/n^2}\) per count. This proves step 2 after summation. Keeping just the count here avoids paying for the locations of all the short gaps.

For step 3 there is no further grouping. At any single gap of length \(m\),
\[
 \|V^{1/2}U^m V^{1/2}\|
       \le \|(I-U)U^m\|\le {1\over m+1}.
\]
For the first inequality take the two products with \(U^{m/2}\), using \(V\le I-U\). End runs and the two exterior \(V^{1/2}\)'s cost at most one. The bound is therefore \(H_0^{-j+1+C_\beta j/n^2}\). Since \(L_n/n^2=o(1)\), this implies (130). Take \(C_7>C_6+1\). Summing costs just the polynomial number of \(\ell,j\). For the other side use \(\binom\ell j\le(e k/j)^j\) and (129). This proves all the estimates.

**Scope.** In step 2 it is the sum at fixed number of short gaps that is small. Resolving those discarded terms all the way to individual words before discarding them is not justified. Even within step 3 the near match of the two exponents leaves room for a full-size signal. The coefficient \(L_n\) in (130) includes the linear term in \(n\), as well as \(2n\log n\).


### 31. How successive ordinary gaps can be correlated

**PROVED.** There is a further loss which does not require a list with a large deficit in log cardinality. Resolve the gaps in any **one binary test**, for example whether an ordinary gap lies in a specified octave. The test can vary with \(k,n\) but is chosen in advance, and is the same at successive gaps. Let \(A\subset\{0,1,\ldots\}\) pass the test, \(B=A^c\). Put
\[
       \alpha=\|K_A(1)\|,\qquad \gamma=\|K_B(1)\|.
\]
One may replace either by any larger number up to one. A bound using no unknown norm is
\[
         \alpha\le\sup_{0\le u<1}(1-u)\sum_{m\in A}u^m           \tag{132}
\]
and similarly for \(B\), by \(V\le I-U\) and the two products as in §30. For \(A=[M,2M)\), \(M\ge1\), this is \(1/4\), since \(u^M(1-u^M)\le1/4\).

Start afresh from (129). At fixed \(\ell,j\), \(N=j-1\), keep the count \(a\) of gaps in \(A\) and the number \(s\) of switches between \(A,B\) in the successive \(N\) gaps. There is no restriction at the end runs. Sum at these four integers before taking absolute values. Write \(p=a/N\). For any \(0<\eta\le1\), outside
\[
 \boxed{\quad 2\max\{p(1-\alpha),(1-p)(1-\gamma)\}-\eta
      \ \le\ {s\over N}\ \le\ 2p(1-p)+\eta \quad}               \tag{133}
\]
each such absolute value is at most
\[
                 C g^{-2} e^{-c\eta^2 N} .                       \tag{134}
\]
Constants are absolute. The statement is for \(N\ge1\). Thus in (129) even \(\eta\to0\) with \(\eta^2 j\gg\log k\) gives a vanishing absolute sum over all the excluded classes, uniformly in the measured octave. The calculation is separate from step 2 of §30. It does not intersect two estimates made with different sign groupings.

For an octave the lower side includes \(3p/2-\eta\). For example a persistent fraction \(p=1/5\) requires a switch fraction between \(3/10-o(1)\) and \(8/25+o(1)\). The octave may be at a scale comparable with the mean gap. For \(p=1/4+o(1)\) the two limits agree at \(3/8\). These bounds price excessive clumping as well as excessive alternation.

**Proof.** The key is a positive contraction between consecutive gaps. Put \(C_A=K_A(1), C_B=K_B(1)\) and \(E v=(C_A^{1/2}v,C_B^{1/2}v)\). Then \(P=EE^*\) is a positive contraction on the two copies, because \(E^*E\le I\). Denote its diagonal and off-diagonal parts by \(D_0,O\), and the first coordinate projection by \(J\). For \(|z|=1\) factor \(K_A(z)=C_A^{1/2} S_A(z) C_A^{1/2}\) with \(\|S_A(z)\|\le1\). This follows by testing the series against two vectors and applying Cauchy–Schwarz to its positive coefficients, then extending on the closure of the range. Use the same construction for \(B\). It does not invert a possibly singular \(C_A\).

Mark each \(A\) by \(w\) and each switch by \(v\). Between successive diagonal factors \({\rm diag}(S_A(z),S_B(z))\) the product uses
\[
               w^{J/2}(D_0+vO)w^{J/2}.                          \tag{135}
\]
The two outer ends use \(E,E^*\) and the other half weights. This follows by multiplying the two-by-two blocks, since the connecting entry is \(C_i^{1/2}C_j^{1/2}\). Each internal diagonal factor acquires one whole \(w\) on its first coordinate. The resulting polynomial is independent of the square root. The two extra factors \(G(z)V^{1/2}\), \(V^{1/2}G(z)\) in (131) cost at most \(g^{-2}\) together. This represents the actual ordered coefficients, without absolute values on the unrecorded orders.

Take \(|w|=e^x, |v|=e^y\), with \(x,y\) small real. Diagonal phases are unitaries on the two sides of (135). The norm of the remaining matrix is at most the largest spectral value of the real-radius self-adjoint operator
\[
                  M(x,y)=e^{xJ/2}(D_0+e^y O)e^{xJ/2}.
\]
Indeed denote its two parts by \(D',O'\) and its top by \(\lambda\). Flipping the second coordinate gives \(D'-O'\le\lambda I\) as well. Then \(D'\ge0\), \(-(\lambda-D')\le O'\le\lambda-D'\). The pairing of \(O'\) on unit vectors \(u_1,u_2\) is bounded by the geometric mean of the two \(\lambda-D'\) quadratic forms, by conjugating with the inverse square root after adding a small identity and passing to the limit. Add the analogous bound for \(D'\) and apply two-term Cauchy–Schwarz. This gives \(\lambda\) even with arbitrary unit phase on \(O'\).

For a unit \(u\) put \(d=1-\langle u,Pu\rangle\) and \(q=\|Ju\|^2\). Then \(\|(I-P)u\|\le\sqrt d\). Expanding the exponentials gives, uniformly,
\[
 \langle u,M(x,y)u\rangle
    \le 1-d+xq+y\langle u,O u\rangle
                       +C(|x|\sqrt d+x^2+y^2).
\]
Here
\[
 \begin{split}
 \langle u,O u\rangle
   &=2q-2\langle Ju,PJu\rangle+O(\sqrt d),\\
 q^2-2\sqrt d&\le\langle Ju,P Ju\rangle\le\alpha q .
 \end{split}
\]
The lower estimate follows from \(\langle Ju,P Ju\rangle\ge|\langle Ju,Pu\rangle|^2\) by positivity and \(\langle u,Pu\rangle\le1\). The analogous formulas hold on the other copy. Consequently for \(y>0\)
\[
   \log\lambda\le\sup_{0\le q\le1}\{xq+2yq(1-q)\}+C(x^2+y^2).
\]
For \(y<0\) replace \(2q(1-q)\) by \(2q(1-\alpha)\), or by \(2(1-q)(1-\gamma)\). These follow on absorbing \(C(|x|+|y|)\sqrt d\) in the deficit. The case of a zero transfer is immediate.

Extract the coefficient on the three circles at \(z,w,v\). The upper exponent apart from \(g^{-2}\) is \(-xa-ys\) plus \(N-1\) times the stated log bound, and an endpoint cost \(|x|\). For the upper violation take \(y=c_1\eta,\ x=-2y(1-2p)\), so the supremum is attained at \(q=p\). For a lower violation take \(y=-c_1\eta\) and \(x\) equal to minus \(y\) times the slope of the violated linear bound, so again \(q=p\) works. Sufficiently small \(c_1\) proves (134) including a constant for the one missing transition. The argument permits noncommuting \(U,V\) and complex coefficient contours in all three variables.

**Check on sharpness of this calculation.** For scalar \(U=u,\ V=1-u\), with \(0<u<1\), the internal weights before fixing total length sum to the geometric probability \((1-u)u^m\). With \(A=[M,2M)\) and \(u^M=1/2\), independent gaps have pass probability \(1/4\) and mean switch fraction approaching \(3/8\). Direct expansion of the variance of the switch count gives \(O(N)\), because nonoverlapping pairs are independent. This is an algebra check on (133). These scalars have \(R=1\) and are not a finite Wilson example.


### 32. Ordered residues of the gaps

**PROVED.** There is a resolution where one can take absolute values at *every* string of labels, and still bound very small deviations from uniform sampling. Keep (129), put \(N=j-1\), and take any integer \(2\le H\le H_0\) of §30. At each internal gap record its residue modulo \(H\), in order. For a set \(\mathcal E\) of length \(N\) strings of these residues let \(c_\sigma\) be the signed coefficient at \(\ell,j,\sigma\), summing over all quotients and both end runs. Then
\[
 \begin{split}
  \sum_{\sigma\in\mathcal E}|c_\sigma|
    &\le g^{-2}\sum_{\sigma\in\mathcal E}\prod_{\nu=1}^N w_{\sigma_\nu},
 &w_r&={1\over H}+{a\over r+1}+d_0,\\
  \sum_{r=0}^{H-1} w_r
    &\le 1+\epsilon_n,
 &\epsilon_n&=a(1+\log H)+H d_0
                     =O_\beta(\log(n+1)/n) .                     \tag{136}
 \end{split}
\]
In particular if \(|\mathcal E|\le H^N e^{-sN}\), then with \(t=1/\log(2H)\)
\[
       \sum_{\sigma\in\mathcal E}|c_\sigma|
          \le g^{-2}\exp\!\left({N\over1+t}
                                   (C\epsilon_n-ts)\right).      \tag{137}
\]
For \(H=H_0\), a deficit of \(C_\beta(\log(n+1))^2\) in log cardinality **per gap** from \(H^N\) suffices for exponential smallness in \(N\log(n+1)/n\). This conclusion does not use a preliminary removal by the count of short gaps. In particular a prescribed string of residues alone can be very costly even after allowing arbitrarily many integer quotients.

For the proof sum the terms at one residue \(r\) before bounding. The first one has norm at most \(a/(r+1)+d_0\) by (126), interchanging the two products. For all the others together use \(V\le I-U\) and
\[
           \frac{(1-u)u^{H+r}}{1-u^H}\le\frac1H,\qquad 0\le u<1 ,
\]
by the sum of \(H\) powers in the denominator. On \(|z|=1\) the same bound holds by Cauchy–Schwarz on the positive coefficients. Multiply and extract in \(z\) as in (131) for each ordered string. This proves (136). For (137), \(H^t\le e\), \(t\le1\) and eventually \(w_r\le2\). Apply the mean-value bound to \(H^t w^{1+t}\) starting at \(1/H\), obtaining \(\sum_r H^t w_r^{1+t}\le1+C\epsilon_n\). Apply Hölder to the first line of (136). This proves (137).

There is a useful consequence for **prediction from the actual preceding gaps** at this resolution. Before seeing the next residue choose a subset of at most \(pH\) residues by any deterministic function of the prefix. It may use the fixed \(\ell,j\). The sum of absolute coefficients for strings with a success fraction at least \(p+\xi\), \(0<\xi\le1\), is at most
\[
                         g^{-2}e^{(C\epsilon_n-c\xi^2)N}.         \tag{138}
\]
Indeed at each prefix the total \(w\)-weight for success is at most \(p+\epsilon_n\). Inserting a factor \(e^u\) for success costs at most \(1+\epsilon_n+(e^u-1)(p+\epsilon_n)\) per step by induction from the end. Multiply by \(e^{-u(p+\xi)N}\) and take \(u=\xi/4\), using \(e^u-1\le u+u^2\) for \(0\le u\le1\). With any fixed \(\xi>0\) the loss is exponential in the number of visits. The predictor has access to residues, not the forgotten quotients. No inference that the original signed field paths are independently sampled is warranted.


### 33. Only four total degrees in the middle, with the entire exterior summed

**PROVED.** There is a version in which the count is local to the middle and there is **no bound at all on the number of turns outside it**. Here discard the two angular restrictions in (109) but use only four consecutive totals. Take a torus as in §2 with even time period and any two mark planes at time distance \(d\). Take arbitrary centered unit spatial marks on them. Use §7's partition except that on the two marked planes put all spatial rows in \(X\). Thus \(Y\) still omits time. In the middle halves \(I\) of both arcs each \(Y\) row belongs to a spatial 12 or 13 square entirely in \(Y\) on the same plane. Use one such square per \(Y\) row, or any covering list with bounded multiplicity. At a square \(p\) of this list test the **one scalar** obtained by taking the inside Haar divergence on the four rows and inverting the square Haar Laplacian off constants. Use its entire harmonic projection to
\[
                             4n\le m\le 4n+3.                   \tag{139}
\]
Here one scalar means a function, with all coefficients in (139) tested. It does not mean one Fourier coefficient. The measurement allows every higher and every lower total. The rule uses the four rows together. No conditions of any kind are imposed on the exterior rows.

Let \(J_c\) be the variational \(Y\) inverse subject to zero for these tests, \(J=D^{-1}\). Count uses of \(J-J_c\), summing all other intervening solves, all orders and all lengths at each count, as in (18). For \(n\ge C b\) write
\[
       x={d\over\sqrt{\beta}}\,
             \left({e\beta\over2n}\right)^n e^{-C h_n}.
\]
The resulting coefficients sum to the true covariance and obey
\[
 \boxed{\qquad \sum_{0\le j<L}|a_j|
           \le C\exp[-c\min(x,x^2/L)]\qquad (L\ge1).\qquad}     \tag{140}
\]
For fixed smaller couplings use coupling-dependent constants as before. For instance at fixed coupling set \(L_n/\log d\) in a closed subinterval of \((0,2)\), with \(L_n\) from §30. Then the part using fewer than
\[
                 d^2\exp[-L_n-C'_\beta n^{1/4}]                  \tag{141}
\]
visits is negligible for sufficiently large \(C'_\beta\). A nonvanishing neutral covariance would require at least this many visits in this resolution. This holds even when both marks use their entire spatial planes. In contrast, at fixed coupling if the *total* number of returns in §29's geometry is at most \(k\), testing (139) everywhere on its covering squares costs at most the upper rate of (126) in that geometry, since removing all totals \(\ge4n\) from each row on every incident tested square gives an admissible approximation. For overlapping projections this last approximation uses their joint Haar degree coordinates on the bounded union around the row. The costs are detailed below.

#### 33.1 An exact hole forces the whole higher tail to be small

Write \(f_p\) for the indicated potential, with exterior parameters. Assume the constraint (139). For **any** list of these squares of bounded incidence,
\[
               \sum_p\|d\Pi_{p,\ge4n} f_p\|_{\mu_p^\circ}^2
                                 \le e^{Cb} Q(u) .                \tag{142}
\]
No estimate on exterior row sizes is needed. Indeed put \(v_p=\Pi_{p,\ge4n+4} f_p\), the same as \(\Pi_{p,\ge4n} f_p\) under the constraint. Put \(A^2=\sum_p\|d v_p\|_{\mu_p^\circ}^2\). Then \((\sum_p\|v_p\|^2_{\mu_p^\circ})^{1/2}\le A/(2n)\). Equation (118) gives
\[
 A^2=\sum_p\langle d v_p,u\rangle_{\mu_p^\circ}
                                             +O(e^{Cb} A q).
\]
Orthogonality here uses the separate degrees, not the vertex labels. Moving the derivative onto \(u\) gives \(\delta u\) less the drift on the touching faces. **Every** touching coefficient changes the total by at most four. Thus the drift pairing uses only \(u\) projected at totals \(\ge4n\), on all rows. By (118) its square-sum norm is at most \(A+e^{Cb}q\). The cost is \(C b A(A+e^{Cb}q)/n\).

To bound the scalar source write \(v_p=\delta^0_p r_p\), \(r_p=d_p\Delta_p^{-1}v_p\), where here the subscript \(p\) uses only the four links. In the removed norm \(\|r_p\|\le\|v_p\|/(2n)\), \(\|J_1 r_p\|\le C(\|v_p\|+\|d v_p\|/n)\). Indeed inside derivatives use twice the Haar derivatives after the inverse, bounded by (1) on the Haar square, and exterior derivatives commute. Move the Haar divergence, multiply \(r_p\) by the density ratio, collect by its four row indices and use the true divergence as in (121). The resulting pairing costs at most \(e^{Cb}q A\). Absorb \(Cb/n\) for \(n\) large. This proves (142), first on smooth inputs. For general form inputs the identities in (118) hold in first derivative norms for the potentials. The source identity uses only the first derivatives of the \(r_p\)'s and the \(L^2\) scalar divergence. Hence all the identities before imposing the zero test extend by density, with the possibly nonzero intermediate shell kept until imposing the test. This avoids assuming density of a constrained smooth class.

#### 33.2 A weak estimate with the sharp exponential

For a small fixed \(\epsilon>0\) and \(r_0=C_0(n+1)\) sufficiently large, put
\[
    {\cal T}(h)=\max_{0\le j\le r_0}
       (C_\epsilon b+\epsilon(j+1))^{-j}\|J_j h\|_\mu .
\]
The constants in this subsection can be chosen for any sufficiently small slope, with \(C_\epsilon\) adjusted. On the measured \(Y\) rows the bound is
\[
          |\langle u_{Y,I},h\rangle_\mu|
                   \le F_{4n} e^{C h_n} q\, {\cal T}(h).         \tag{143}
\]
It applies to arbitrary smooth tests. To prove it go back to the tested equation of §28, with three changes.

* For each row use the chosen square and multiply its test by \(d\mu/d\mu_p^\circ\) before projecting. Products with that density ratio through order \(r\) in the \(Z=C_\epsilon b+\epsilon(r+1)\) norm cost \(e^{C_\epsilon b}\). Here is the variable-order check. In the exponential series a power \(v\ge1\) of the local face sum after extracting the coupling has derivative array at order \(j\) bounded by \(C^v(Cv)^j\). In the product rule the full cost for this power after scaling is at most \(C^v(1+C v/Z)^r\le C^v e^{Cv/\epsilon}\). Sum with \(\beta^v/v!\) and use the bounded normalization ratio. This proof also bounds the derivatives after the test has acquired the density ratio. The inside divergence on a starting total \(m_*\) costs \(C(m_*+1)\) and the dual conversion costs \(e^{C(m_*+1)}\). Only exterior derivatives are taken thereafter.
* Allow **every** starting total \(1\le m_*<4n\). The constant and (118) errors are paid directly, as are all totals \(\ge4n\) by (142). In (122)–(125) replace \(m_0\) by \(m_*\) in \(D_*\). Thus the additional factors are at most \(e^{C m_*}\) from the principal and set-aside products, and \(\sqrt{b m_*}\) added to the base \(h_n+\sqrt{bt}\) in (125). The latter adds at most \(e^{C(b+m_*)}\) after summation. Initial normalization divides by \(F_{m_*}\). For every fixed \(C\) the series \(\sum_{m_*\ge1} (1+m_*)^C e^{C m_*}/F_{m_*}\le e^{C' b}\), by splitting at a sufficiently large constant times \(b\) and using the factorial decay afterwards. This absorbs even the number of starting blocks. The test norm needed at order \(r=2l+t+1\) is bounded by \({\cal T}\) because its scale increases with the order.
* Every terminal input now costs at most \(e^{Cb} q\) by (142), with no term independent of \(q\). Only the first bound of (125) is needed. All constants from adjunction and the terminal \(F_m\) fit in \(F_{4n} e^{C h_n}\).

This proves (143). The use of \(F_{m_*}^{-1}\) is important for retaining the coefficient two when the test begins far above bounded total degree.

For all rows at least two layers inside \(I\), (143) holds with the same type of right side. Indeed for any \(X\) row use the two direction-1 sides of its square in §8.1. The commutator there tests the two known entries with at most four more derivatives including a scalar \(L\). One may include repeated-axis insertions at both links to obtain all four quaternion readings at each. The reconstruction is then a polynomial by the full Gram identity of §4. Thus one can use up to five extra derivative orders, enlarging \(r_0\) by a fixed amount. Fixed derivatives and \(L\) on tests in the norm of order \(r\) cost a polynomial in \(b+n\), by §28.2 in the full law. The scale change from \(r\) to \(r+5\) costs at most \((1+5\epsilon/(C_\epsilon b+\epsilon(r+1)))^r\le e^5\). The direct source and curl errors of the commutator cost just a polynomial times \(q\). This proves the claim, increasing \(C\) in (143). In particular the single same-plane weight used below preserves the four-row constraints.


#### 33.3 Getting back to the interior norm

A direct fixed-order reduction of (143) could lose an exponential in \(n\). The following use of the full low band avoids it. First get a crude bound on all rows in an interval \(J_0\) obtained by removing \(C(n+1)\) more boundary layers from \(I\),
\[
               \|u_{J_0}\|\le e^{C n\log(2+n)}q .              \tag{144}
\]
Indeed at the large fixed scale \(Z_0=C_1 b(n+1)^2\) of (21) the ratio of the test norms through \(r_0\) is at most \((C_1 b(n+1)^2)^{r_0}\). Use (21) one layer per order in the tested row equation. More explicitly, commute \(J_j\) through \((Z_0^2+L)^{-1}\) up to order \(s-1\). The commutator \(C b j(1+C/Z_0)^j\) is absorbed by \(Z_0^2\) for \(s\le r_0\). The scalar second derivative bound gains two orders with scaled cost \(C/Z_0^2\). Thus testing \((Z_0^2+L)u=Hu+(Z_0^2-V_{\rm frame})u-A_{\rm frame}D_{\rm frame}u\) against the scalar resolvent costs at most a constant times the preceding bound, as in §8.1, plus \(C q\) by form Cauchy–Schwarz. Only one layer of new rows occurs. Iteration proves (144).

Write \(z=1_{[0,1]}(H)u\), without a size assumption on \(u\). If \(J'\) is at least \(r_0+2\) layers inside \(J\), then
\[
             {\cal T}(z_{J'})\le C(\|u_J\|+q).                  \tag{145}
\]
To see this, \(\|z_J\|\le\|u_J\|+q\) and \(Hz\) is in the band with norm at most \(q\). For a fixed order \(r\le r_0\) use \(Z=C_\epsilon b+\epsilon(r+1)\) for all induction steps up to \(r\). On the full band, §28.2's bound gives \(\|J_j Hz\|\le Z^j q\) through this order. For \(z\) itself, bound the \(j\)-th derivative array on the rows obtained by deleting \(j\) layers from \(J\). When pairing to get the next derivative, the differentiated equation on the smaller set only uses rows in the preceding set, by the support of \(V_{\rm frame}\). The constant frame derivative stays on the same row. The free derivatives still run over **all** field variables. The same inequality as in §28.2, after division by \(\|u_J\|+q\), closes the induction. Taking the top order for each \(r\) proves (145).

Test (143) on the smaller set with \(z_{J'}\), using \(\|u-z\|\le q\). For \(B=F_{4n}e^{C h_n}\) large enough this gives
\[
                  (\|u_{J'}\|+q)^2\le B q (\|u_J\|+q) .         \tag{146}
\]
Indeed the replacement error is at most \(q\|u_{J'}\|\), absorbed on the right. Starting at (144) and taking \(C_2\log(n+2)\) successive square roots reduces its excess factor to a constant, since \(2^{-C_2\log(n+2)} n\log(n+2)\) is bounded for \(C_2\) large. A zero \(q\) is already covered by (144). The total width used is \(O((n+1)\log(n+2))\). Thus in the middle quarters \(\Omega\) of the arcs
\[
              Q(u)\ge p_n e^{-C h_n}\|1_\Omega u\|^2             \tag{147}
\]
when the arcs are long enough. This is a bound on a form with no restriction on the size of its exterior response.

#### 33.4 Returning to the covariance

Take \(\mu_*=p_n e^{-C h_n}\le c/b\) in (147). The positive bottom \(D\ge c/b\) follows from (5) because \(Y\) omits time. Only fixed-volume positivity of the other block is needed. For real \(0<t<1\) the inverse with \(J_c+(1-t)(J-J_c)\) in (18) comes from \(t Q(x+y_c)+(1-t)Q(x+y)\), with a common \(X\) row block and one constrained \(Y\) block. This is verified by eliminating the two \(Y\) unknowns separately. The squared-norm variance identity bounds \(t(1-t)Q(y-y_c)\) by this energy. Together with (147) it gives (22) with \(\mu_*\). A row weight constant on each plane preserves (139) exactly, including the sum over four rows. Ramp its log by at most \(c\sqrt{t\mu_*/\beta}\) per layer inside \(\Omega\), from zero to at least \(c'd\sqrt{t\mu_*/\beta}\) on each arc. The real-part cost from off-diagonal blocks is quadratic in this increment, by pairing opposite entries. By (22) and (1) it is at most half the energy. Testing at the two ends gives (23) with \(x\) as in §33, adjusting \(C\).

The remaining analytic step is precisely §8.2–3. The positive contraction obtained by normalizing \(K^*(J-J_c)K\) by \(A-K^*J_c K\) gives sector boundedness of the generating function at \(1-t\) and a total absolute bound one on the coefficient sum. Interpolating (23) in the fixed log rectangle and using the sides \(1-a+y\pm i y\) of §8.3 gives \(C(j+1)^{-1}e^{-c\min(x,x^2/(j+1))}\), hence (140). For shorter arcs \(x\) is bounded, so use the total absolute bound. Inserting (141) into (140) proves the assertion there. The alternating free comparison can keep both marks on even planes and polarization 3. Its wave and linear coefficient sector still reduces the blocks, since the extra change at those planes affects only other polarizations. The joint test is again absent in the polynomial comparison.

For clarity about the upper approximation mentioned after (141), work now with §7's original partition and test (139) on its covering squares everywhere. On each affected row remove the union of tails for all incident tested squares. These projections commute since the totals are functions of the separate Haar degrees. In the law removing the faces touching their union of links they are orthogonal degree projections and commute with all frame derivatives. The union cost in squared first derivative norm is bounded by the sum of the individual costs in that law. All changes of measure cost \(e^{Cb}\) since a row has at most six incident squares. The approximant has zero (139) on every square, as the inside divergence preserves link degrees. Apply (114) and the high-energy estimate of §29 to get the same upper inequality in (126) for this new complement. This upper estimate concerns lengths where the total is recorded. It has not been used to truncate the exterior of (140).


### 34. The relative sign and rate in two adjacent bands

**PROVED.** At fixed coupling there is a more precise local result than dividing two estimates with \(e^{C_\beta n^{1/4}}\) errors. Move the four-degree window by four. After a known change of normalization, the new signal must be **opposite in sign** to the old one transported by the four simultaneous rises, up to relative error \(O_\beta(n^{-3/4})\) and an error controlled by the energy. This statement is on the Wilson response before taking the squares that count visits. In this section constants may depend on a fixed \(0<\beta<\infty\). Use either partition of §28, one arbitrary incident square per \(Y\) row, and all the copies and removed laws of (116).

Write \(m\) on a projection for total degree exactly \(m\). Use (108) and define
\[
 \begin{split}
   X_n(u)&=\left(F_m\Pi_{p,m} f_p\right)_{i\in Y,\ 4n\le m<4n+4},\\
   Y_n(u_Y)&=\left({F_m\over F_{4n+3}}\Pi_{p,m} B_i u_i
                           \right)_{i\in Y,\ 4n\le m<4n+4},\\
   r_n&=F_{4n+3}/F_{4n+7}
           ={\beta\over2n}\big(1+O_\beta(1/n)\big).
 \end{split}                                                     \tag{148}
\]
Here \(p=p(i)\), and \(f_p\) is the four-row potential of §33.1. All corner labels are allowed. Norms use the orthogonal sum of scalar Haar blocks and the exterior probabilities. The \(X_n\) are used in the proof. Only \(Y_n\) will be measured, even on squares which also use \(X\) rows. Denote by \(S_n\) the isometry shifting each tuple by \({\bf1}\), given on each corner block by \(R_{\bf d}\) divided by its singular value (110). Thus carriers have an identified target space at the next total, with no phase choice. The estimate is
\[
 \boxed{\quad
   \|Y_{n+1}(u_Y)+r_n S_n Y_n(u_Y)\|
      \le C n^{-3/4} r_n\|Y_n(u_Y)\|+{C\over n}\sqrt{Q(u)} .
       \quad}                                                    \tag{149}
\]
There is also a lower bound at a single group of **four**, on just these own-row readings,
\[
       \|u\|\le F_{4n+3} e^{C n^{1/4}}
                         \big(\sqrt{Q(u)}+\|Y_n(u_Y)\|\big).     \tag{150}
\]
We give the proof since the two absolute bounds on \(X_n\) alone do not imply the relative precision in (149).

#### 34.1 Exterior frequencies on the band

**PROVED.** Put \(h=\lceil n^{1/4}\rceil\) in this section. For \(z=1_{[0,1]}(H)z\), and \(4n-8\le m\le4n+12\), the following parts of \(F_m\Pi_{p,m} f_p(z)\) have summed norm at most \(e^{-A h}\|z\|\) for any preassigned \(A\), with \(K=K(A,\beta)\) sufficiently large.
* A corner degree exceeds \(K h\).
* The scalar exterior \(L^\circ\) in the corresponding removed law exceeds \(K^2 h^2\).

The bounds also hold for \(F_m\Pi_{p,m}B_i z_i\), and for the first exterior derivative of the potential **after** the stated spectral cut. For the corner cut the derivative is on the selected scalar blocks. All estimates in this paragraph sum over the indicated copies and totals. An imbalance \(\max |d_i-m/4|>C K h\) implies one of the corner violations because adjacent differences are at most the corresponding corner degree.

Here are details of the stronger version of (114) used for this claim. For \(s\le h\), take the maximum over such \(s\) in the definition of \(A_D\) in §27 after replacing the projected vector by \(Z^{-s}J_s^{\rm out}\Pi_{p,D} z\), \(Z=C_\beta h\). Denote this supremum by \(A_D'\). Then
\[
              A_D'\le F_m^{-1}\exp(C_\beta m^{1/4}
                         +C_\beta h-J),\qquad m\ge C_\beta\sqrt h+8 .
                                                                    \tag{151}
\]
To verify it, commute only the exterior derivatives through the projected equation. They leave the two principal square drift coefficients exactly unchanged, including (115) and the two mixed vertices. The scalar exterior commutator contributes \(C_\beta s(1+C/Z)^s\) times the maximum of the scaled undifferentiated norms on this same block, by §3. It therefore costs \(C_\beta h/m^2\) in the paired estimate. The exterior one-form terms can be left on the scalar side as errors. The constant frame first derivatives cost \(C/m\) in the estimate, since the full derivative of \(J_s^{\rm out}\) occurs on the left. For an ordered word with a prescribed exterior derivative at its right end, use the full ordered array of length \(s+1\) (for a row-dependent derivative use the subarray with that specified last index). Its norm is bounded by the same full gradient norm. No commutation of the individual frame letters is needed. Exterior potential matrices and commutators of local multipliers cost bounded constants before pairing by \((1+C/Z)^s\) and bounded incidence, hence \(C_\beta/m^2\) for zero order terms with unchanged total. All changed multipliers and other-face terms of §27 have their previous bounds times a fixed constant by the same product rule. The band source \(Hz\) belongs to the band with norm at most \(\|z\|\).

For explicit comparison start at \(m_*= \lceil C_1\sqrt h\rceil+8\). For \(m\ge m_*-4\) use
\[
     F_m^{-1}\exp\!\left(B_1 m^{1/4}
                   +B_2\sum_{v=m_*-4}^{m}{h\over v^2}-J\right).
\]
The factor \(e^{-J}\) is unchanged on the principal inputs and costs a bounded factor elsewhere. The ratio for four rises now gains the additional factor \(\exp[-cB_2 h/m^2]\). Choose \(B_1,B_2\) large enough for the table of §27 and the added commutator, then \(C_1\) large and \(n\) large, so the comparison decreases in \(m\) with \(J\) fixed. For the supremum argument freeze the total-dependent part at \(M\), and **also** replace \(J\) by \(\min(J,M)\). This preserves the ratio bounds and makes the reciprocal majorant bounded at fixed \(M\). The suprema tend to zero at infinity before division, using one extra derivative on the full unit band as in §27. For the initial totals \(A_D'\le e^{C_\beta h}\) by the full derivative estimate of §28.2 through \(h+2\) and the positive square gap. To sum over copies here, apply one inside derivative to the full array with the projected inside degree removed by the gap, then sum using the bounded incidences. Taking the full derivative norm of the projection uses the scalar inside Casimir, so the same comparison applies when this derivative is inside. The possible initial factor \(F_{m_*}e^{m_*}\) costs \(e^{O_\beta(\sqrt h\log(2+h))}\le e^{C_\beta h}\). Finally the extra sum in the exponent is \(O_\beta(\sqrt h)\). Removing the freeze gives (151).

Both potential maps use at most one inside derivative and division by a positive eigenvalue. A frame derivative changes the vertex labels by bounded amounts. Thus (151) gives the first assertion by summing the polynomial number of blocks. For the second, \(L^\circ\) costs \(C_\beta Z^2\) for two orders in the scaled norm through \(h\), by the commutator and divergence bound of §28.2. Take \(a=\lfloor h/2\rfloor\) powers. On the part above \(K^2 h^2\) the spectral bound gains \((K h)^{-2a}\), or \((K h)^{1-2a}\) for a first derivative. This dominates \(e^{C_\beta h}(C_\beta h)^{2a}\) with the desired exponential saving on choosing \(K\) large. These estimates use no differentiation of a spectral cutoff with respect to the exterior.

#### 34.2 Controlling the forward error by one window

**PROVED.** For any \(u\), on a given list of squares, the high tail calculation of (142) without a hole gives
\[
 \left(\sum_p\|d\Pi_{p,\ge4n+4} f_p\|^2\right)^{1/2}
 \le C_\beta\left(q+
           \left[\sum_{p,\ 4n\le m<4n+4}\|\Pi_{p,m} f_p\|^2
                      \right]^{1/2}\right).                    \tag{152}
\]
The change is the touching drift paired against the derivative of the four intermediate totals. In that term move the derivative off the intermediate potential using the removed adjoint. The multiplier and its derivative and the removed drift on the finitely many touched links are bounded at fixed coupling. The result costs \(C_\beta A\) times the indicated intermediate norm, with \(A\) as in §33.1. This proves (152). It avoids any derivative assumption on the measured window.

For now use \(u=z\) in the unit band and \(q=\sqrt{Q(z)}\). From (117), (118) and (152),
\[
                 \|z\|\le e^{C h}\big(\|X_n(z)\|+F_{4n}q\big).    \tag{153}
\]
Indeed (117) tests only balanced tuples with \(d_i>0\). On those, \(B_i z_i\) agrees with \(f_p\) up to the bounded operator on the error (118). For the upper four totals use (152) and the inside gap, and for the lower four use \(F_m\ge F_{4n}\). Consequently the \(e^{-A h}\|z\|\) remainders of §34.1 can be made smaller than \(e^{-c h}(\|X_n\|+F_{4n}q)\). Fix \(A\) and then \(K\) this way throughout the next calculation.

For \(4n+4\le m<4n+8\), project the scalar equation of §28.3 on the output at total \(m\), keeping \(J\le Kh\) and exterior \(L^\circ\le K^2 h^2\). The exterior projection is the same for predecessor and successor on each square. The principal terms at each tuple \({\bf d}\) are
\[
       (E_{\bf d}+L^\circ) f_{\bf d}
                   +\beta(m-4) R_{{\bf d}-{\bf1}}
                                         f_{{\bf d}-{\bf1}} .    \tag{154}
\]
All four predecessor degrees are nonnegative. In this region \(E_{\bf d}=m^2/4+O_K(m+h^2)\). The factor in (110) satisfies \(r_v=1+O_K((h+1)^2/m^2)\) by its maximum and the numerator difference in §26. Since \(F_m/F_{m-4}=(m/(2\beta))(1+O(1/m))\), multiplying (154) by \(4F_m/m^2\) gives the corresponding entries of \(X_{n+1}+S_n X_n\), up to \(C_\beta/n\) times the two norms. The **plus** sign comes from the negative sign of the action and the \(-m\) in (112). The principal transport has no missing output on this cut. Indeed \(s=(a+c-j)/2\ge1\) at every corner, so all output blocks there have predecessors.

We bound all the other entries of the projected equation in the same units.
* In testing its scalar source \(\delta z\), the divergence construction in (142) on arbitrary unit tests in the output has cost \(C_\beta q\) before multiplication by \(4F_m/m^2\). Indeed an output test has first derivative norm at most \(C_K n\), and its square inverse gradient has first derivative norm bounded by \(C_K\) by the two separate inside and exterior bounds. The divergence terms on (118)'s errors cost \(C_\beta n q\). The total normalized cost is \(\le C_\beta F_{4n+7}q/n\).
* For input totals \(m'\in[4n,4n+7]\), a touching face different from \(p\) has \(m'=m\pm1\). Its inside derivative costs \(C_\beta n\) and its exterior derivative can be moved to the test at cost \(C_\beta(1+Kh)\). The largest normalization ratio is \(F_m/F_{m-1}\le C_\beta n^{1/4}\). Hence the cost is at most \(C_\beta n^{-3/4}\) times the two window norms.
* For another sign choice on \(p\) with \(m'=m-2\), the square preserves \(J\) and §26 supplies the extra factor \(C_K(h/n)^2\). Even with \(F_m/F_{m-2}\le C_\beta n^{1/2}\) this fits the preceding bound. For \(m'\ge m\) within those two windows the ratio is at most one, so the cost is \(O_\beta(1/n)\).
* For all future inputs above \(4n+7\), use (152) **starting at \(n+1\)**. The drift costs at most \(C_\beta\) times the full derivative norm there. The result costs at most
\[
     C_\beta {F_{4n+7}\over n^2}
             \big(q+\|X_{n+1}\|/F_{4n+4}\big).
\]
The ratio of the two \(F\)'s is \(O_\beta(n^{3/4})\). No still later window has to be estimated by dividing two absolute factorial bounds.

There are only boundedly many neighbouring harmonic blocks and shifts. In the few estimates using just total degrees, use the orthogonal direct sum and the bounded multiplier before projection. On removing the output cut in the two principal terms, §34.1 and (153) give the stated negligible error. The predecessor term is controlled on exactly the same labels and exterior frequencies because \(S_n\) preserves them. Thus
\[
 \|X_{n+1}+S_n X_n\|\le
       C_\beta n^{-3/4}(\|X_n\|+\|X_{n+1}\|)
                             +C_\beta F_{4n+7}q/n .              \tag{155}
\]
This is a local evolution in the four degrees, with a uniform error for the whole low band. By the triangle inequality and the isometry, the term involving \(\|X_{n+1}\|\) can be removed on enlarging the constants for \(n\) large.


#### 34.3 Returning to one row

On \(J\le K h\) all four link degrees are at least \(n/2\) for large \(n\). Here \(B_i\) acting on the error in (118) costs at most \(C/n\), by the Haar eigenvalue on the chosen link. On the omitted part bound both \(B_i z_i\) and \(f_p\) by §34.1. Thus for \(a=n,n+1\),
\[
 \|F_{4a+3}Y_a(z_Y)-X_a(z)\|
          \le C_\beta F_{4a+3}q/n+e^{-A h}\|z\| .
\]
Apply (153), absorbing the small multiple of \(\|X_n\|\) for the \(a=n\) identity. Substitution in (155) and division by \(F_{4n+7}\) proves (149) on the band. The same substitution in (153) gives (150) there. For arbitrary \(u\) use \(z=1_{[0,1]}(H)u,\ w=u-z\). Then \(\|w\|\le q=\sqrt{Q(u)}\), \(Q(w)\le q^2\), and \(\|J_1 w\|\le C_\beta q\) by (1). The \(Y_a\) tests on \(w_Y\) cost at most \(C_\beta q/n\), by the inside gap on the tested total degrees applied **before** \(B_i\), which preserves total. The scaled weights \(F_m/F_{4a+3}\) are at most one. Sum by the single chosen row per square copy and use bounded density comparison. This proves (149)–(150) on the whole form domain.

### 35. A relative law for the actual counts

**PROVED.** At a fixed \(\beta>0\), fix a sufficiently large integer \(n_0\) and a sufficiently small constant \(\epsilon_\beta>0\). Define for all \(n\ge n_0\) at once, with \(x,y\) from §29,
\[
       Z_n h=\sqrt{\epsilon_\beta}\,Y_n(y),\qquad
       W_n=Z_n^* Z_n,\qquad W_*=R-\sum_{n\ge n_0} W_n .          \tag{156}
\]
The input to \(Z_n\) is the normalized \(X\) vector \(h\), not the order parameter \(h_n\). The sum is at most \(R/2\) as forms since the four-total windows are disjoint, the weights in (148) are at most one, and
\[
  \sum_i\|B_i y_i\|_{\mu_p^\circ}^2
        \le C_\beta\|y\|^2\le C_\beta'\|D^{1/2}y\|^2 .
\]
For example one can take \(1/(2C_\beta')\) using the bound \(e^{42\beta}/(3\inf D)\) for \(C_\beta'\) with any uniform lower bound from (5) used for \(\inf D\). Indeed there are at most 21 faces meeting a square, each of action magnitude \(\le\beta\). Keep the same constant for every \(n\). These positive operators resolve fractions of the actual energy in the intervening solve. The \(W_n\) are a new resolution, different from \(V\) in §29. The four weights in (148) are included to compare adjacent bands at relative precision.

Write \(D_R=I-R\). Equations (149)–(150) and the completed square in §29 give
\[
 \begin{split}
 \|(Z_{n+1}+r_n S_n Z_n)v\|
   &\le C_\beta n^{-3/4}r_n\|Z_n v\|+
                           C_\beta n^{-1}\|D_R^{1/2}v\|,\\
 D_R+W_n&\ge p_n e^{-C_\beta n^{1/4}} I .                        \tag{157}
 \end{split}
\]
For the second inequality use \(H_{\rm diag}\le H+C_\beta I\) and absorb polynomial factors into the exponential. In particular the norm of the *sum* on the first line is small even though neither output has been thrown away. Squaring with a relative tolerance \(n^{-3/4}\), using the reverse triangle inequality for the lower comparison, yields
\[
 -C_\beta n^{-5/4} D_R-C_\beta n^{-3/4}r_n^2 W_n
    \ \le\ W_{n+1}-r_n^2 W_n\
    \le C_\beta n^{-5/4}D_R+C_\beta n^{-3/4}r_n^2 W_n .           \tag{158}
\]
For example use \(2AB\le n^{-3/4}A^2+n^{3/4}B^2\) on the contribution from \(n^{-1}D_R^{1/2}\). One can equally use a decomposition testing the sum and difference of the two amplitudes in (157) instead of their two squares. The parallelogram law keeps their total unchanged when using \(Z_{n+1}\) and \(r_n S_n Z_n\), leaving \((1-r_n^2) W_n\) in the remainder. The sum channel is suppressed by the **square** of the relative error on slow inputs. This is a sign-sensitive loss.

Fix \(0<\theta_0<\theta_1<1\) as in §30. In a single expansion record all \(n\) in the indicated range and their successors, counting \(W_n\) uses as \(j_n\). Sum the orders with those counts at each \(\ell\). For \(k/2\le\ell\le k\), up to an absolute sum \(\le e^{-k^\delta}\) over the excluded count vectors and lengths, simultaneously
\[
 \boxed{\qquad
 j_n\ge k p_n e^{-C_\beta n^{1/4}},\qquad
 \left|{j_{n+1}\over j_n}\left({2n\over\beta}\right)^2-1\right|
                               \le C_\beta n^{-3/4} .\qquad}     \tag{159}
\]
This determines a ratio to vanishing relative error where (129) alone allows factors diverging exponentially in \(n^{1/4}\). There is no assumption that at least one count vector carries a surviving signal.

Here is the joint coefficient bound. Every unrecorded label is included in the positive remainder. As in §29, on a product of circles the operator norm of the polynomial for one return is bounded by its value at the radii, using the positive square roots of **all** summands. Taking just one radius \(1/2\), (157) proves the first estimate with exponentially small error as in (129). For the ratio, put \(p=r_n^2,\ e=n^{-3/4}\), and take radii \(e^{\sigma t}\) at \(n+1\) and \(\exp[-\sigma t p(1+\sigma B e)]\) at \(n\), where in the exponential notation the base is Euler's number. Here \(\sigma=\pm1,\ t=c e\), \(B\) is sufficiently large and \(c\) sufficiently small, both fixed. All other radii are one. The positive polynomial is bounded by
\[
 R+\sigma t(W_{n+1}-p W_n)-t B e p W_n
                         +C t^2(W_{n+1}+p^2 W_n).
\]
By (158) the \(W_n\) increment is nonpositive and the \(D_R\) increment is at most \(D_R\), so the norm is at most one. When \(\sigma(j_{n+1}-p j_n)>2B e p j_n\), coefficient extraction gives \(\exp[-c' n^{-3/2}p j_n]\). With the first estimate already imposed this exponent has magnitude at least a fixed positive power of \(k\). The number of count vectors times lengths is at most \((k+1)^{O(\log k)}\). Decreasing \(\delta>0\) absorbs it. The \(O_\beta(1/n)\) in (148) is smaller than the error in (159).

For example take any \(l=o(n^{3/4})\) with the whole interval in range. Multiplying the ratios and using the exact telescope of \(r_n\) gives on the same retained vectors
\[
                j_{n+l} F_{4(n+l)+3}^2
                  =(1+o(1)) j_n F_{4n+3}^2 .
\]
At unit coupling the leading fraction passed to the next band is \(1/(4n^2)\) under (156). This is a ratio of counts of positive **pieces of the inverse**, not a law of successive classical spin measurements.


### 36. How freely the two heights can be ordered

**PROVED.** The relative loss in (157) also prices highly organized orders **with the right counts**. It is possible to keep the exact ordered string of the two labels, then take absolute values on those strings. Here the gaps between their uses are summed at the specified total length. Unlike the residue test of §32, these labels describe properties of the field solve.

In the expansion (156) keep the two labels \(n,n+1\), summing all other labels into \(U=R-W_n-W_{n+1}\). Group by total length \(\ell\), number \(j\) of the two recorded labels together, and their binary string \(\sigma\) of length \(j\). Denote the coefficient by \(b_{\ell,j,\sigma}\). Give the upper label probability
\[
                     \pi={r_n^2\over 1+r_n^2}.
\]
Write \({\bf P}_\pi\) for the product probability on those strings. This is only a **comparison** distribution. At fixed coupling in §30's range of \(k,n,\ell\), for every choice of sets \(\mathcal E_{\ell,j}\) with
\[
           {\bf P}_\pi(\mathcal E_{\ell,j})
                   \le \exp[-C_\beta n^{-2/3}\log(n)\,\pi j],
                                                                    \tag{160}
\]
one has, for some \(\delta_0>0\),
\[
           \sum_{\ell,j}\ \sum_{\sigma\in\mathcal E_{\ell,j}}
                       |b_{\ell,j,\sigma}|\le e^{-k^{\delta_0}}. \tag{161}
\]
For \(j=0\) the empty string is allowed. For example choose any deterministic rule using the preceding labels, and mark some positions for attention just before their current label is exposed. If \(B\) positions were marked, the strings with \(B\ge j/3\) and an upper-label fraction there differing from \(\pi\) by more than \(C'_\beta n^{-1/3}\sqrt{\log n}\,\pi\) satisfy (160). Thus even a rule adapted to the past cannot impose such a bias on a substantial part of a surviving sequence. This statement is about an absolute sum of the actual grouped coefficients. No concentration of individual field configurations is being assumed.

**Proof.** All constants below may depend on \(\beta\). Put \(V=W_n+W_{n+1}\), \(G=(I-U)^{-1}\). By (157), \(0\le U\le (1-g)I\) with \(g=p_n e^{-C n^{1/4}}\). In these energy coordinates put
\[
       P=G^{1/2} V G^{1/2},\qquad D'=I-P=G^{1/2}D_R G^{1/2}.
\]
These operators are positive contractions. The normalized label operators are
\[
      C_1=G^{1/2}W_{n+1}G^{1/2}=\pi P+\Delta,\qquad
      C_0=G^{1/2}W_n G^{1/2}=(1-\pi)P-\Delta .
\]
Take \(\varepsilon=n^{-2/3}\) in the squared comparison after (157). The cross term costs \(C n^{-2}/\varepsilon\) on \(D_R\), by Young's inequality. Thus
\[
        -E\le\Delta\le E,\qquad
         E=C_\beta\big(\varepsilon\pi I+n^{-4/3}D'\big).         \tag{162}
\]
In particular \(\Delta=E^{1/2}B_0 E^{1/2}\) with \(\|B_0\|\le1\). The second term in (162) can be much larger than \(\pi\). Treating it as a scalar error would not prove (161).

For \(|z|=1\) let \(S=(I-U)(I-zU)^{-1}\). The string coefficient is the coefficient at \(z^\ell\) of
\[
 z^j\langle G^{1/2}s_F,\,
       S C_{\sigma_1}S C_{\sigma_2}\cdots S C_{\sigma_j} S
                                        G^{1/2}s_G\rangle .      \tag{163}
\]
This follows by summing each intervening run of \(U\)'s and includes both end runs. The two source norms cost together at most \(g^{-1}\). Crucially,
\[
        S^*S\le\operatorname{Re}S,\qquad
       \|D'^{1/2} S (P S)^m D'^{1/2}\|\le C/\sqrt{m+1} .          \tag{164}
\]
For the first inequality check the scalar \((1-u)/(1-zu)\), since \(1-u\le1-u\operatorname{Re}z\). It also gives \(\|S\|\le1\). To prove the second put \(Q_0=P^{1/2}S P^{1/2}\). Then \(Q_0^*Q_0\le\operatorname{Re}Q_0\), so \(2Q_0-I\) is a contraction. The binomial expansion of \((I-Q_0)Q_0^v\) gives
\[
           \|(I-Q_0)Q_0^v\|\le C/\sqrt{v+1}.
\]
Indeed the coefficients are half the successive differences of the binomial probabilities, including the end differences with zero, whose absolute sum is the largest probability after the factor \(1/2\). At even \(v=2s\) that maximum is \(\prod_{j=1}^s(1-1/(2j))\le(s+1)^{-1/2}\) by the harmonic sum. An extra fair step cannot increase it. Also
\[
 P^{1/2}S^* D' S P^{1/2}\le I-Q_0^*Q_0 .
\]
Therefore \(\|D'^{1/2}S P^{1/2}Q_0^v\|^2\le 2\|(I-Q_0)Q_0^v\|\), by the difference of the two norm squares on a unit vector. Use the adjoint estimate at the other end, since \(S^*\) satisfies the same first inequality. Split \(S P^{1/2} Q_0^{m-1}P^{1/2}S\) at the midpoint for \(m\ge1\). This proves (164), and \(m=0\) follows by contraction.

It follows that
\[
        \|E^{1/2} S(P S)^m E^{1/2}\|
                  \le C_\beta\left(\varepsilon\pi+
                               {n^{-4/3}\over\sqrt{m+1}}\right). \tag{165}
\]
For the mixed terms the one-sided bound from the same proof is \(C/(m+1)^{1/4}\). Apply it and the geometric mean inequality. More explicitly, factor \(E\) as the row times its adjoint with entries \(\sqrt{C_\beta\varepsilon\pi}\, I,\sqrt{C_\beta}n^{-2/3}D'^{1/2}\). The sandwiched norm is the norm of the resulting two-by-two matrix by the polar decomposition of the row. This proves (165) with its full dependence on \(m\).

Expand (163) at the positions carrying \(\pm\Delta\). Suppose there are \(t\ge1\) such positions, with \(m_1,\ldots,m_{t-1}\) unmarked positions between them. Factoring \(\Delta\) as in (162) bounds the product, apart from the scalar label weights and source norms, by \(C\) times the product of (165) at the internal spacings. Both end runs cost a constant. The \(t=0\) product is bounded by one. For
\[
                         \lambda=C_1\varepsilon\pi
\]
choose \(C_1\) large enough that the sum over \(m\ge0\) of \(e^{-\lambda m}\) times the bound (165) is at most \(1/8\). Indeed this sum is at most \(C_\beta(\varepsilon\pi/\lambda+n^{-4/3}/\sqrt\lambda)\) by integral comparison, and \(\pi\asymp_\beta n^{-2}\). The exponent \(2/3\) in \(\varepsilon\) balances the two terms.

At the \(t\) error positions there are two choices each with no scalar probability factor. Elsewhere there are the product weights. Consequently the absolute sum of the scalar factors over an event \(\mathcal E\) is at most
\[
               \min\{2^t,\ \pi^{-t}{\bf P}_\pi(\mathcal E)\}
\]
for large \(n\), since the smaller label probability is \(\pi\). Sum over the positions by their gap lengths, bounding the number of choices for the two end lengths with fixed sum by \(j+1\). The exponential damping costs at most \(e^{\lambda j}\) on restoring the terms. Thus the total for \(t\ge1\), at the coefficient as well as on the circle, is bounded by
\[
 C_\beta g^{-1}(j+1)e^{\lambda j}
          \sum_{t=1}^j 8^{1-t}
                    \min\{2^t,\ \pi^{-t}{\bf P}_\pi(\mathcal E)\}.
                                                                    \tag{166}
\]
For \(t=0\) use \(g^{-1}{\bf P}_\pi(\mathcal E)\). Split (166) at \(t_*=\lceil C_2\lambda j\rceil\) with fixed large \(C_2\). Above this use the geometric tail of \(2^t/8^t\), below use \(\pi^{-t_*}{\bf P}_\pi(\mathcal E)\). Since \(\log(1/\pi)\le C_\beta\log n\), (160) with large enough constant makes the result at most a polynomial in \(k,g^{-1},1/\pi\) times \(e^{-c\lambda j}\).

For the very small \(j\)'s we must retain absolute values over strings here as well. Each individual word with \(j\) recorded positions has norm at most \((1-g)^{\ell-j}\) by the \(U\) bound. For \(j\le k g/(100\log k)\) even \(2^j\binom{\ell}{j}\) times this is \(e^{-c k g}\) for large \(k\). Otherwise \(\lambda j\) dominates a fixed positive power of \(k\). Summation proves (161). For the adaptive example, under the comparison product law, if \(X\) counts upper labels on marked trials, the expectation of \(\exp[t(X-\pi B)-C t^2\pi B]\) is at most one for \(|t|\le1\). Condition one step at a time, using the scalar Bernoulli generating function and the fact that selection precedes the label. Take \(t\) of either sign of size a small constant times the relative deviation. On \(B\ge j/3\) this gives (160) with the claimed choice of \(C'_\beta\).

**Interpretation.** The intervening runs in (163) include every other mode of the field. The comparison survives the exact length extraction because (164) holds on the whole circle. The Wilson input is the relative transport (149). A single-threshold norm bound would allow the two labels to select disjoint slow spaces, which would not give this conclusion.


### 37. The first contribution of the neighbouring faces

**PROVED.** One can compute the evolution through order \(n^{3/4}\) adjacent windows instead of accumulating the error in (149). Keep fixed coupling and the notation of §34. Orient the distinguished square cyclically, and for each of its four vertices take a unit complex two-vector \(\xi_v\) with uniform probability on the unit three-sphere, independently of the other three and of the removed exterior law. These are coordinates for harmonic coefficients. For a scalar on a tuple of exact degrees take its homogeneous harmonic representatives as in §5 and evaluate at
\[
                 X_{v,v+1}=\xi_v\xi_{v+1}^\dagger .
\]
Use the adjugate for a reversal in a polynomial. Write \({\cal C}\) for this operation. For a chosen fourth root \(\zeta\) of \(-1\) set, in each copy,
\[
 \begin{split}
  \Psi_n(u)&=\sum_{r=0}^3\zeta^r F_{4n+r}\,
                         {\cal C}\Pi_{p,4n+r} f_p(u),\\
  B_p(\xi,U_{\rm out})&=\sum_{q\ne p,\ q\cap p\ {\rm has\ a\ link}}
                               {\cal C} h_q,\qquad
  B=\operatorname{Re}(\zeta B_p),\qquad
  \tau_n={2^{1/4}\over4}(\beta/n)^{3/4} .
 \end{split}                                                      \tag{167}
\]
The scalar \({\cal C}h_q\) means to substitute just on the common link. There are twenty terms, of absolute value at most \(1/2\) by the rank-one trace bound. Norms below sum over copies and integrate these unit spinors and the actual removed exterior. For \(u\) in the unit band of \(H\), \(q_0=\sqrt{Q(u)}\),
\[
 \boxed{\quad
 \|\Psi_{n+1}+(1-\tau_n\zeta B_p)\Psi_n\|
       \le {C_\beta\over n}\big(\|\Psi_n\|+F_{4n+7}q_0\big).
             \quad}                                               \tag{168}
\]
Consequently for \(0\le l\le T n^{3/4}\) with \(T\) fixed, \(l\) integral,
\[
 \|\Psi_{n+l}-(-1)^l e^{-l\tau_n\zeta B_p}\Psi_n\|
 \le C_{\beta,T} n^{-1/4}
                  \big(\|\Psi_n\|+ F_{4(n+l)+3}q_0\big).         \tag{169}
\]
The sign, coefficient and exterior dependence here do not follow by a ratio of factorial upper estimates.

**The coordinates.** At a vertex \({\cal C}\) substitutes a unit spinor and its antisymmetric conjugate in \(x,y\), so \(t\) has value one with signs chosen in the invariant pairing. For a direct normalization check use the highest vector in §26. Its squared factorial norm is
\(s!(j+2)_s(a-s)!(c-s)!\) by the determinant commutator. Its evaluated squared norm is \((a-s)!(c-s)!/(j+1)!\), by integrating the powers of the two squared moduli, uniform on the segment by polar coordinates. The local divisor in passing from the factorial squared norm to the original Haar squared norm is \(a!c!\sqrt{(a+1)(c+1)}\) by splitting the link divisor between the two endpoints. Thus the ratio is exactly \(w^2\) in (113). The vertex rotations act unitarily, so the calculation holds on the irreducible summand and different spins are orthogonal. The phases of the four unit spinors give the four consecutive differences of link degrees as their integer weights. Equal differences require that the two tuples differ by a constant, impossible at distinct totals less than four apart. Hence the four totals in (167) and distinct tuples at each such total are mutually orthogonal. We have realized precisely the norm of §26.1. Moreover \({\cal C}(2R_{\bf d})={\cal C}\), and a rise on one link by a neighbouring face becomes multiplication by \({\cal C} h_q\). In both cases the discarded lower harmonics have a determinant factor which vanishes on the rank-one inputs.

By (110), (113) on \(J\le K h\) the weights are bounded below by a fixed positive constant for large \(n\). In detail, shift both incident degrees and \(s\) by the same integer \(v\ge0\). The successive weight ratios are \(1/r_v\), and the weights tend to one by the finite factorial ratios with \(a-s,c-s\) fixed. The sum of the deficits from one of the \(r_v\)'s is \(O((1+K h)^2/n)\) by (110), summing \((n+v)^{-2}\). Together with §34.1 and (153) this gives
\[
             \|X_n(u)\|\le C_\beta(\|\Psi_n(u)\|+
                                               e^{-c h} F_{4n} q_0).
\]

**Computing the leading error.** In §34.2 retain the rise of one degree for each other touching face. At output total \(m=4n+4+r\), the coefficient from the common link at input degree \(d_i-1\), in units \(4F_m/m^2\), is
\[
           {4\beta(d_i-1)\over m^2}\,{F_m\over F_{m-1}}
              =\tau_n(1+O_\beta(n^{-3/4}))
\]
on the balanced region. This is (112) at one link. Its exterior drift after adjunction costs only \(C(1+K h)\) before normalization, giving \(O_\beta(n^{-3/2})\) after the largest ratio \(F_m/F_{m-1}\). A lowering on that link costs \(O_\beta(n^{-5/4})\) for an input in either window. All other errors of §34.2 already cost \(O_\beta(1/n)\) or less relative to the two window norms, with the same \(C_\beta F_{4n+7}q_0/n\) source bound. The principal four-rise factor can be kept as \(2R_{\bf d}\) to this precision. The omitted exterior and corner cuts can be removed on the single-link raising term too. Indeed for the corner cut the input labels move by at most one. For the spectral cut, multiplication by one exterior staple has derivatives of order \(v\) bounded by \(C^{v+1}\) on its bounded support. The \(Z^{-s}J_s^{\rm out}\) estimate in (151) survives this multiplication by the product rule with \(s/Z\) bounded. Apply the same high spectral estimate from §34.1 to this product, increasing \(K\) first. This avoids commuting the spectral cut with multiplication.

Write \(x_r\) and \(y_r\) for the four evaluated summands without their phases at heights \(n\) and \(n+1\). The four equations, up to the stated errors, are
\[
 y_0=-x_0-\tau_n B_p x_3,\qquad
 y_r=-x_r-\tau_n B_p y_{r-1}\quad(1\le r\le3).
\]
Replacing \(y_{r-1}\) in the last term by \(-x_{r-1}\) costs \(O_\beta(\tau_n^2)\) times the window norms plus the source error. Use (155) to bound the next norm by the present one and the source. Summing with \(\zeta^r\) gives (168), since \(\zeta^4=-1\). Iterating the pointwise multipliers costs at most \(\exp(10\sum \tau_m)\le C_{\beta,T}\). The sum of their squared sizes \(\sum \tau_m^2\) is \(O_{\beta,T}(n^{-3/4})\) over the interval, and \(\sum|\tau_m-\tau_n|=O_{\beta,T}(n^{-1/4})\) by differentiation of the power. Summing the errors in (168), using the same product bound also on the intermediate norms and the increasing \(F\)'s, proves (169).

**PROVED consequence.** On a sequence with \(F_{4(n+l)+3} q_0\le\|\Psi_n\|\ne0\), the squared-amplitude measures at the two ends, each normalized to mass one, differ by \(O_{\beta,T}(n^{-1/4})\) in total variation **after** tilting the first by \(e^{-2l\tau_n B}\) and renormalizing. This follows by Cauchy–Schwarz on the difference of squared moduli in (169). The multiplier has modulus bounded above and below by positive constants depending on \(\beta,T\). In particular if \(l/n^{3/4}\) stays bounded below, the mean of \(B\) decreases by at least \(c_{\beta,T,l/n^{3/4}}\operatorname{Var}_n(B)-C_{\beta,T} n^{-1/4}\), with a positive uniform constant if that ratio has a positive lower bound. Differentiate the mean under the tilt \(e^{-s B}\). Its derivative is minus the variance there. All such variances dominate a fixed multiple of the original variance by the bounded density ratio and the minimum over constant approximants. This is a drift of the **actual exterior factor in the harmonic amplitude**. No lower bound independent of \(n\) for that variance is asserted.


### 38. A rare set of the actual exterior on a putative slow band

**PROVED.** The spinors in (167) can be fixed in advance, separately at each square. There is a concentration cost on the remaining Wilson field. The following statement concerns the **unmodified** return. Work at a fixed positive coupling and use the original split or §7's split. Let \(N\) be a large integer, \(k\) so large that
\[
                   L_{2N+2}\le \tfrac13\log k,\qquad
           \mathcal L_k=1_{[1-k^{-1/2},1]}(R).
\]
Take any finite family \(v_a\) of gauge-invariant inputs in the range of \(\mathcal L_k\), not all zero. Allow arbitrary positive weights by scaling the vectors. For each take the original intervening row \(y_a=-D^{-1}K A^{-1/2}v_a\). Use only this row block and define
\[
     P_{n,i}(y)=\sum_{r=0}^3\zeta^r F_{4n+r}\,
               {\cal C}\Pi_{p(i),4n+r} B_i y_i .
\]
In this formula all the spinors are now fixed. Let \(\nu_n\) be the probability on the real line obtained by reading \(B\) of (167) under the sum of the exterior measures
\[
             \sum_{a,i}|P_{n,i}(y_a)|^2\,d\mu_{p(i)}^\circ ,
\]
divided by its total mass. Read the relevant \(B\) in each copy. Then
\[
             {1\over N}\sum_{n=N}^{2N-1}
                    \operatorname{Var}_{\nu_n} B\le C_\beta N^{-1/4}.
                                                                    \tag{170}
\]
In particular for each such family, write \(b_n=\int B\,d\nu_n\) and choose
\(E_{n,i}=\{|B-b_n|\le N^{-1/16}\}\) in the exterior of each copy. With the **same center** for all links and inputs at a given \(n\),
\[
 \begin{split}
  \mu_{\rm exterior}(E_{n,i})&\le C_\beta N^{-1/16}
                               \quad\text{on every copy},\\
  {1\over N}\sum_{n=N}^{2N-1}
      {\sum_{a,i}\|1_{E_{n,i}^c}P_{n,i}(y_a)\|_{\mu_{p(i)}^\circ}^2
           \over\sum_{a,i}\|P_{n,i}(y_a)\|_{\mu_{p(i)}^\circ}^2}
                           &\le C_\beta N^{-1/8}.                \tag{171}
 \end{split}
\]
The first bound holds in both the original exterior marginal and the removed one, and even with all but one specified exterior link fixed. The second holds also if all removed marginal norms there are replaced by original exterior marginal norms, at a change of the fixed-coupling constant and keeping the original centers. In particular, a band transmitting without the unrestricted price cannot just excite lots of spins in a typical portion of each conditional link law. Its **projected amplitudes** must concentrate on thin sets of a specific surrounding staple reading. The centers depend on the family. No fixed set has been shown to work for every possible input.

**Proof.** Write \(u_a=A^{-1/2}v_a+y_a\), \(z_a=1_{[0,1]}(H)u_a\) and normalize \(\sum_a\|v_a\|^2=1\). By the completed square, \(\sum_a Q(u_a)\le k^{-1/2}\), while \(c_\beta\le\sum_a\|u_a\|^2\le C_\beta\). For the lower bound use \(H_{\rm diag}\le H+C_\beta I\) and the unit input energy. Thus \(\sum_a\|z_a\|^2\ge c'_\beta>0\). Equations (153) and (167)'s norm comparison give, for the direct sum of the \(\Psi_n(z_a)\),
\[
                  \|\Psi_n\|\ge e^{-C_\beta N^{1/4}}
                         \qquad(N\le n\le 2N).
\]
Indeed \(F_{4n+7} k^{-1/4}\le k^{-1/12}\) in the indicated range. The constants in estimates of the low band are uniform on this direct sum, by the squared sum norm. The error in (168) is therefore at most \(C_\beta\|\Psi_n\|/n\). The same holds at every step in this interval.

Let \(m_n\) and \(s_n^2\) be the mean and variance of \(B\) under the normalized squared \(\Psi_n\) in these copies, for the moment integrating the independent spinors. Squaring (168) changes that probability to the one tilted by \(1-2\tau_n B+\tau_n^2 |B_p|^2\) up to total variation \(C_\beta/n\), by Cauchy–Schwarz and the bounded multiplier. Expanding the numerator and the normalizing denominator for the mean, and using \(|B_p|\le10\), gives
\[
                m_{n+1}=m_n-2\tau_n s_n^2+O_\beta(1/n).
\]
Here \(\tau_n^2=O_\beta(n^{-3/2})\). Sum from \(N\) to \(2N-1\). The means stay in \([-10,10]\), and the sum of the errors is bounded. Since \(\tau_n\ge c_\beta N^{-3/4}\), this proves (170) for these amplitudes.

Replace \(\Psi_n(z_a)\) by \(P_{n,i}(y_a)\) with the spinors still integrated. The comparison in §34.3 applies before evaluation, separately on the balanced blocks. On the other blocks §34.1 bounds both terms. Evaluation in the indicated direct sum norm is a contraction by (113) and the phase orthogonality. The sum norm of the change is at most
\[
            C_\beta F_{4n+3} k^{-1/4}
                   +C_\beta e^{-A n^{1/4}}
\]
for any fixed \(A\), since \(\sum_a\|u_a-z_a\|^2\le k^{-1/2}\). In using §34.1 the cutoff \(K\) may be enlarged for this choice. Take \(A\) larger than the constant of the lower norm bound times \(2^{1/4}\) plus one. The relative error is exponentially small in \(N^{1/4}\). Thus all the variances of this bounded real reading change by a negligible amount.

Every \(v_a\) and hence \(u_a,z_a,y_a\) is invariant as a form under simultaneous gauge pullback. This holds for the solves since gauge acts separately on each link by isometries, preserving the action and the component blocks. The inside Haar potential and all degree projections in the preceding comparison are equivariant. A gauge change acts on the four evaluation spinors by the independent vertex matrices because \(\xi_v\xi_{v+1}^\dagger\) transforms by left and right multiplication. It acts on the exterior variables in the ordinary way, preserving the removed law. The scalar \(B_p\) is unchanged under this joint action, since every continued trace still contracts its indices at every vertex. Any four unit spinors can be taken to any other four by these independent rotations. Therefore the integrals of the squared amplitudes times any bounded function of \(B\), on a single copy, are independent of the chosen unit spinors. This proves (170) with fixed spinors. Chebyshev's inequality gives the second line of (171).

For the first line choose a side of the square and a transverse axis outside its plane. On its neighbouring face in that direction choose the opposite parallel exterior link. It belongs to no other one of the twenty terms. Indeed a face adjacent to the square uses either an edge incident at the square or a translate of its common edge by one transverse step. The chosen link has neither endpoint on the square, and the other parallel side is displaced by a different axis. Periods at least four preclude an identification. With all other links fixed this term in \(B\) is half the real part of a phase times an inner product of two unit complex spinors with one Haar SU(2) matrix between them, allowing inversion and absorbing fixed matrices into the spinors. The image of a fixed unit spinor under Haar is uniform on the real unit three-sphere. The real coordinate has density \(2\sqrt{1-x^2}/\pi\) on \([-1,1]\) by slicing the sphere. Thus every interval of width \(2N^{-1/16}\) has probability at most \(C N^{-1/16}\). The conditional Wilson density costs at most \(e^{12\beta}\) in either law, by the six incident faces. For the original exterior marginal first condition also on the four square links, then average this uniform bound. The change of norms in the last assertion uses the bounded density ratios. This proves (171).

**Application to the actual long sum.** For gauge-invariant centered unit marks \(F,G\), \(s_F,s_G\) are invariant. In (127), for \(k/2\le\ell\le k\), removing \(I-\mathcal L_k\) from the pairing costs at most \(e^{-\sqrt{k}/2}\) per coefficient by the spectral theorem. For example take as the family in (170) both \(\mathcal L_k R^{\lfloor\ell/2\rfloor}s_G\) and \(\mathcal L_k R^{\lceil\ell/2\rceil}s_F\) over all these lengths. If they are all zero the whole interval already has the stated small bound. Otherwise the concentration holds for the family together. This localizes a part of the response of the original coefficients without putting a penalty into the law. It does not bound those coefficients by the small probability of the sets. A square-integrable function depending on a link can have a large conditional norm on a rare set.


### 39. Turning that concentration into an actual charge

**PROVED.** One can select the rare measurements **before expanding any of the histories they charge**. Here is a source-dependent version. It has a deterministic schedule of operators, the same for every history and every final length. No choice uses a field sample. The cost holds in either split of §28, for a given centered gauge-invariant sending mark \(G\) of norm at most one and **all** centered receiving marks \(F\) on \(X\) of norm at most one. Work at fixed coupling. Fix \(N\) large, \(J=\lceil N^{7/8}\rceil\). At position \(t\) of the product, starting at the sending end, use one height \(n_t\in[N,N+J)\) and one interval \(I_t\subset\mathbb R\) of width \(2N^{-1/32}\). On every chosen square keep just the four-total amplitude at that height from §38, only on the exterior event \(B\in I_t\). Its conditional probability at the link specified in §38 is at most \(C_\beta N^{-1/32}\). Put
\[
 \begin{split}
 \langle v,W(n,I)v\rangle
   &=c_\beta(n+1)^{-C_0} F_{4n+3}^{-2}
       \sum_i \|1_{\{B\in I\}} P_{n,i}(-D^{-1}K A^{-1/2}v)\|_{\mu_p^\circ}^2,\\
  W_t&=W(n_t,I_t),\qquad U_t=R-W_t .
 \end{split}                                                      \tag{172}
\]
One can and will use gauge averaging of the quadratic form on the right, by applying the field gauge group to the **input** \(v\) and integrating its quadratic form. This gives the same number as displayed on invariant inputs and preserves that space as an operator. Equivalently, work in the invariant energy spaces, compressing all operators to them. This last convention is used below. The factor \(c_\beta>0\) is fixed sufficiently small, independently of \(N\). One may take \(C_0=20\). Indeed at fixed degrees a normalized Haar matrix basis takes values of magnitude at most \(\sqrt{d_i+1}\) on the rank-one inputs on each link by the symmetric-power formula. The number of basis entries through degree \(4n+3\) per link is \(O((n+1)^3)\). Cauchy–Schwarz over four links therefore costs at most \(C(n+1)^{16}\) in squared norm. The remaining bounded density, own potential and energy comparisons are those of (156). Thus \(0\le W(n,I)\le R/2\) even before compression, with a positive resolution inside the intervening inverse. In particular the schedule does not change the field law or the return on adding back the two pieces.

There is a choice of the schedule with
\[
 \begin{split}
        g_N &= \exp[-L_N-C_\beta N^{7/8}\log N],\\
 \sum_{\ell\ge k}\sum_{j\le g_N\ell/8}
   \left|[z^j]\left\langle s_F,
       (U_\ell+zW_\ell)\cdots(U_1+zW_1)s_G\right\rangle\right|
       &\le C g_N^{-2} e^{-c g_N k} .                            \tag{173}
 \end{split}
\]
At each length the sum over all counts is exactly the original coefficient. The schedule is constructed to capture a fraction \(1-O_\beta(N^{-1/16})\) of the **whole chosen height's squared amplitude** on the vectors described next, whenever those vectors have low energy. Merely partitioning the possible \(B\)'s into intervals and taking the largest could only guarantee a fraction comparable to the width.

**Proof.** First strengthen (170) for a finite family of invariant inputs with \(\sum_a\|v_a\|^2=1\). There is no spectral support requirement here. Suppose
\[
 \sum_a\langle v_a,D_R v_a\rangle\le
             \kappa=F_{4(N+J)+7}^{-2}\exp[-C_1 N^{1/4}].
\]
Take \(C_1\) large enough. The entire proof of (170) applies on these \(J\) steps. In fact the only use of the old spectral condition was to make \(F_{4n+7}(\sum_a Q(u_a))^{1/2}\) negligible compared with \(e^{-C N^{1/4}}\). That follows now by the choice of \(C_1\). The telescoped mean is still bounded by a constant, giving average variance \(C_\beta N^{3/4}/J\le C_\beta N^{-1/8}\). Hence for some \(n\) an interval of radius \(N^{-1/32}\) about the mean captures at least \(1-C_\beta N^{-1/16}\) by Chebyshev. The total norm at that height is at least \(e^{-C_\beta N^{1/4}}\) by (153) and the comparison in §38. Thus (172) at that choice has summed quadratic form at least \(c_\beta(n+1)^{-20}F_{4n+3}^{-2} e^{-C_\beta N^{1/4}}\). Both this lower bound and \(\kappa\) exceed \(2g_N\) with \(C_\beta\) in (173) sufficiently large, by integrating the derivative of \(L_s\) from \(N\) to \(N+J+2\).

Start with \(v(z)=s_G\). At every position use as a family the coefficient vectors of the polynomial constructed so far, multiplied at degree \(j\) by \(2^{-j}\). Normalize their summed squared norms to one. If the sum is zero, the product has already vanished on this source. If the normalized family has energy above \(\kappa\), any permitted measurement works. Otherwise make the preceding choice, using the whole family together. Freeze this choice, and replace \(v(z)\) by \((U_t+zW_t)v(z)\). This defines a deterministic sequence by induction. For instance use the first minimizing height for the variance and the corresponding mean, with a fixed default in the high-energy case. No position depends on the realized label of any history.

On \(|z|=1/2\) the squared output norm is bounded by \(\langle v,(R-W_t/2)v\rangle\). Indeed test against a unit vector, use Cauchy–Schwarz on the two stacked positive square roots with the modulus weights, and use \(R-W_t/2\le I\) on the test. Integrating on the circle sums the weighted coefficient squares exactly. In both cases the integral contracts by at least \(g_N\) of its previous value. Consequently each coefficient at step \(\ell\) costs at most \(2^j(1-g_N)^{\ell/2}\) in norm. Pair with \(s_F\) and sum in the indicated range to obtain (173). Noninvariant components of the receiving input pair to zero, since the sending input and all products are invariant. For the comparison with the free transverse square, every sufficiently high four-total projection vanishes on its affine row sector, as in §29. Any further restriction on the exterior still gives zero there.

**Scope.** The intervals are a property of the deterministic expansion for the source. They are neither assumed from measurements nor uniform in all sources. The test in (172) extracts a harmonic coefficient before restricting the exterior. Its squared norm is not the probability of seeing a path through a rare random set of spatial locations. In particular (173) does not follow by multiplying Wilson probabilities of rare events.


### 40. Prescribing the rare sets in advance, without a source or a label weight

**PROVED.** There is a different way to restrict the exterior. It gives a **single orthogonal split**, the same on every visit, for every input, with no need to find a center from the signal. One can demand a specified exterior event of arbitrarily small positive conditional probability, even one shrinking with the degree.

Fix a positive coupling, an integer \(M\ge1\) independent of the volume, and use either partition of §28. Choose an incident square \(p(i)\) per \(Y\) row, and at most \(M\) exterior links per copy. These links need not be near that square. Choose a measurable exterior event \(E_i\), depending on these links and allowed to use the **entire remaining exterior** as parameters. Require that it has conditional probability at least \(\eta\), \(0<\eta\le1\), in these links given the remaining exterior. Use either the original or removed marginal. Equivalently for the proof, its Haar measure in those links must be at least \(c_{\beta,M}\eta\) almost everywhere. This follows by the bounded change from Haar on the chosen links, also after integrating the square.

Use (109) with \(4n\le m\le4n+3\) in place of its eight totals, the same width \(K n^{1/4}\) on degrees and corners for a sufficiently large fixed \(K\), and call its scalar projection \(P_{p,n}\). In the variational \(Y\) inverse impose **only**
\[
                  1_{E_i}\,P_{p(i),n} B_i y_i=0
                                             \quad (i\in Y).    \tag{174}
\]
Every higher and lower total, every other angular label, and even the tested block off the event is left open. Let \(U_E,V_E\) be the corresponding orthogonal resolution of \(R\) as in §29. The constants below can depend on \(\beta,M\), independently of the sets and links. For \(n\) sufficiently large,
\[
 \boxed{\begin{split}
     I-U_E&\ge p_n\exp[-C n^{1/4}(1+\log(1/\eta))]\,I ,\\
     V_E&\le C n^{-2}(I-R)+p_n e^{C n^{1/4}}I .
 \end{split}}                                                     \tag{175}
\]
This charges a part of every actual many-turn coefficient as in §29 with the first displayed deficit. For example, on every return one can test just when a chosen exterior plaquette lies in a specified ball of Haar volume \(\exp[-\sqrt n]\) in SU(2). Take its four links disjoint from \(p(i)\). Even given all but one of its links its probability is between \(e^{-12\beta}\) and \(e^{12\beta}\) times that volume. The deficit is still at least
\[
                 \exp[-2n\log(2n/(e\beta))-C_\beta n^{3/4}].
\]
This keeps even the linear term in the log price. The event can be gauge invariant, for instance a ball about the identity for the round metric. No particular choice of such a ball is needed. The result is not a claim that almost all amplitude lies in an arbitrarily prescribed ball. That would be incompatible with disjoint choices. The estimate concerns the loss on **omitting** that ball's part of the solve.

#### 40.1 Derivatives through a large multiple of the fourth-root scale

**PROVED.** Write \(h=\lceil n^{1/4}\rceil\), \(z=1_{[0,1]}(H)z\), \(g_i=F_{4n+3}P_{p(i),n} B_i z_i\). For every fixed sufficiently small \(\epsilon>0\), any integer \(s\) between \(h\) and \(A h\), with \(A\) any fixed constant, and \(0\le v\le s+2M\), one has
\[
 \left(\sum_i\|J_v^{\rm out}g_i\|_{\mu_p^\circ}^2\right)^{1/2}
 \le Z^v \exp[C_\epsilon h+
           C_{\epsilon,M}\sqrt{s+2M}\log(2+s+2M)]\,\|z\|,
 \qquad Z=C_\epsilon+\epsilon(s+2M+3).                           \tag{176}
\]
The constants in the exponent are independent of \(A\), though the starting \(n\) can depend on it. This independence is needed below.

Here is the scale check on the derivation of (151). Use \(r=s+2M\) in place of its highest exterior order \(h\), and the \(Z\) displayed in (176). The initial full derivative induction up to \(r+2\) still holds by §28.2, with \(C_\epsilon\) large. All the product-rule sums previously bounded by a constant are at most \(\exp(C/\epsilon)\), independently of \(r\). The added commutator now costs \(C_\epsilon r/m^2\), and all the principal four-rise and mixed-vertex factors stay unchanged since they contain no exterior variables. Start at \(m_*= \lceil C_\epsilon'\sqrt{r+1}\rceil+8\). Use the comparison in (151)'s proof with \(B_1 m^{1/4}+B_2\sum_{j=m_*-4}^m r/j^2\) in the exponent, increasing both constants according to \(\epsilon\) before choosing \(C_\epsilon'\). The added sum is \(O_\epsilon(\sqrt{r+1})\). The initial derivative cost **after dividing by \(Z^v\)** through order \(r\) is only \(C_\beta Z^2\), from the two extra full derivatives bounding the square sum over copies. Thus the initial reciprocal weight including \(e^{m_*} F_{m_*}\) costs at most \(\exp[C_\epsilon\sqrt{r+1}\log(2+r)]\). There is no factor \(C^r\) on that initial bound. The remaining comparison is the same decreasing-majorant argument of §27. At the four selected totals the term \(B_1 m^{1/4}\) is at most \(C_\epsilon h\). The polynomial number of blocks, ratio \(F_{4n+3}/F_{4n}\), and inside operator \(B_i\) cost at most a polynomial in \(n\), absorbed by increasing \(C_\epsilon\). This proves (176).

For sufficiently large \(K\) the **unrestricted** norm of these particular tests has the following lower bound:
\[
          \|z\|\le e^{C h}
             \left(F_{4n+3}\sqrt{Q(z)}
                       +\big(\sum_i\|g_i\|^2\big)^{1/2}\right).   \tag{177}
\]
Indeed start with (150) on \(z\). In \(F_{4n+3} Y_n(z_Y)\) the deleted corner blocks and all degree imbalances outside the width cost at most \(e^{-A' h}\|z\|\) by §34.1 for \(A'\) larger than the constant in (150), since a large imbalance forces a large incident spin. Fix \(K\) accordingly and absorb. On the retained blocks replace \(F_m\) by the larger \(F_{4n+3}\) in the squared norm. This proves (177).

#### 40.2 Extrapolation from an arbitrary measurable event

**PROVED.** For a smooth Hilbert-valued \(g\) on a product of at most \(M\) unit three-spheres with normalized Haar \(\sigma\), and \(E\) of measure at least \(b_0>0\), the following elementary inequality holds for every integer \(s\ge1\):
\[
 \|g\|_{L^2(\sigma)}
 \le (C_M/b_0)^{s+1}\|1_Eg\|_{L^2(\sigma)}
            +{C_M^{s+1}\over s!}
                     \sum_{v=0}^{2M}\|J_{s+v}g\|_{L^2(\sigma)} . \tag{178}
\]
In particular the second term does **not** pay the small measure. A polynomial approximation followed by applying a small-set bound to its entire error would lose this feature.

Take a point of maximum norm, and pair with a unit vector attaining this norm there, taking the real part. On a subset of \(E\) of measure at least \(b_0/2\) the vector norm is at most \((2/b_0)^{1/2}\|1_Eg\|\). Use product exponential coordinates centered at the maximum, in the product of tangent balls of radius \(\pi\). The measure has density bounded by a constant depending only on \(M\) against Euclidean volume, by the separate factors \((\sin r/r)^2\). The cut loci have measure zero. In polar coordinates in the full tangent space, some outward radial line meets the good subset in length at least \(c_M b_0\), since the total radius is at most \(\pi\sqrt M\) and the radial Jacobian is bounded there. Pick \(s\) points in that one-dimensional set with spacing at least \(c_M' b_0/s\), by successively excluding intervals of twice that radius in length. Interpolate the scalar pairing on this ray back to zero. In their sorted order the product of differences at point \(j\), numbered from zero, is at least
\((c_M'b_0/s)^{s-1} j!(s-1-j)!\). The sum of the absolute Lagrange coefficients is at most \((C_M/b_0)^s\), by the binomial sum. The remainder costs at most \((\pi\sqrt M)^s/s!\) times the maximum absolute \(s\)-th derivative, by applying Rolle's theorem successively after subtracting the interpolating polynomial and an appropriate multiple of the monic vanishing polynomial. If the maximum point is a node the first term alone suffices.

A unit-speed product geodesic is a product of one-parameter rotations with constant frame coefficients of squared sum one. Its \(s\)-th derivative is bounded by the norm of the ordered frame array \(J_s g\) by tensor Cauchy–Schwarz. On these products the supremum norm of that array is bounded by \(C_M\sum_{v\le2M}\|J_{s+v}g\|\). For example on one sphere use Cauchy–Schwarz in the harmonic series with multiplier \(1+\Delta\). The diagonal sum of squared evaluations on degree \(l\) is \((l+1)^2\), constant by rotations and integration. Thus \(\sum_l(l+1)^2/(1+l(l+2))^2\) converges. Take the product estimate and expand the product of \(1+\Delta_i\) on the array entries, using \(\Delta_i=-\sum_a D_{ia}^2\). The resulting finite contractions cost constants independent of the number of entries in the array. This proves (178), including vector-valued tests. It also covers zero selected links by the trivial full-measure case.

#### 40.3 The charge

Apply (178) to each \(g_i\) with the selected variables of that copy, conditioning on the rest. The inside square coordinates may be left as a Hilbert space. Both conditional density comparisons cost \(e^{C_\beta M}\), since only \(6M\) faces are at issue. Integrate and sum in square. By (176) the remainder in summed norm is at most
\[
 {C_{\beta,M}^{s+1}\over s!} Z^{s+2M}
       e^{C_\epsilon h+C_{\epsilon,M}\sqrt{s+2M}\log(2+s+2M)}
       \|z\|.
\]
Choose \(\epsilon\) so small that \(2e C_{\beta,M}\epsilon<1/4\). **Afterwards** take \(s=\lceil A h\rceil\) with \(A\) a large fixed constant. For large \(n\), \(Z\le2\epsilon s\). By \(s!\ge(s/e)^s\) the remainder can be made less than \(\tfrac12 e^{-C h}\|z\|\) with \(C\) from (177), because the square-root term is \(o(h)\) for every fixed \(A\). Hence (177) holds with the rare restrictions added and its prefactor replaced by \(\exp[C_{\beta,M} h(1+\log(1/\eta))]\).

For a form satisfying (174), put \(z=1_{[0,1]}(H)u\). The restricted tests of \(z\) then equal those on \(z-u\), costing in summed norm at most \(C_\beta F_{4n+3}\sqrt{Q(u)}\). Use the bounded own-row operators in the removed norms and \(\|u-z\|\le\sqrt{Q(u)}\). This proves the analogue of (117) with the asserted log cost. Minimization gives the first line of (175), absorbing \(F_{4n+3}/F_{4n}\) into the exponential. The same high-tail approximant as in §29 satisfies (174) whatever the sets, giving the second line. The constraints are closed in the form norm even for measurable sets, since all tested maps are bounded into \(L^2\). A time weight constant on each row preserves these constraints. Thus §7.1 also gives the distance bound (17) with this deficit and the corresponding restriction on counts.

The distinction from §39 is substantive. Equation (175) permits arbitrary advance choices and uses the full orthogonal complement. Equations (170)–(173) instead find narrow intervals carrying almost the entire projected amplitude. Neither estimate replaces the same exterior variable on successive returns by fresh independent samples.

**PROVED, a prescribed extreme of the same reading.** Take the twenty opposite links, one on each touching face of §37. They are all different, and each occurs only in its own term of \(B_p\). Indeed each has both endpoints off the square, whereas the two side connectors of every touching face have a square endpoint. Opposite links based on different parallel sides have distinct displacements, including the two outward translates in the plane of \(p\), by periods at least four. Conditional on the rest, in product Haar each of the twenty real summands of \(B\) is half an independent first coordinate on a three-sphere, by §38. For \(0<\delta<1/4\),
\[
 c_\beta\delta^{30}\le
        {\mathbb P}(10-B\le\delta\mid\text{remaining exterior})
                         \le C_\beta\delta^{30}.                 \tag{179}
\]
The same holds at the negative extreme. For the upper bound every deficit is at most \(\delta\), and for the lower bound require each deficit at most \(\delta/20\). Each one-coordinate probability is comparable to \(\delta^{3/2}\) by the sphere density. Apply bounded comparison on the twenty links only once. They need not be conditionally independent under Wilson. Thus at any preassigned unit spinors even the extreme opposite to a proposed concentration center can be required in (174). For \(\delta=e^{-\sqrt n/30}\) this has the same log price bound as the small ball example of §40. This tests the entire indicated angular projection on the specified exterior. It does not substitute the one evaluated scalar of (167) for that projection.


### 41. What still escapes the charge

**FAILED for the full sum at unit SU(2) coupling.** The new price in (149) is a relation between two amplitudes. After squaring it gives a loss on the sum channel and a very specific way to use the difference channel. The total operator in (156) adds both back. An ordered signal can use the bands at the required rates. The counting entropy in (161) is measured against a product probability of total mass one. Dropping the small sets and then summing the large set with a norm bound of one does not give a strict contraction. Nothing proved here rules out a persistent correlation inside that set. Nor has any such Wilson correlation been constructed. The scalar check in §31 does not implement the gauge law.

**ARGUED.** The sign also explains why simply imposing the two neighbouring tests as if they were independent constraints would be risky. On a low-energy input, the two weighted images are almost collinear under \(S_n\). The gap between separate upper and lower factorial estimates would have hidden this. The first unpaid sum is the one over ordinary strings in which the four-link amplitude actually follows this near-isometry. The proof has no loss there after the whole sum.

**FAILED on multiplying rare probabilities.** The weight in (172) is a function of the same field on every return. Equations (170)–(171) control its concentration, not an independent redraw in each gap. In particular even a successful predictor of the exterior level \(B\) need not pay its one-link probability repeatedly. The first unproved estimate for this approach is a loss after letting the next intervening solve recover a concentrated amplitude on its own selected interval.

**GUESS for the next calculation.** Use two incident squares with one common side. In the projection for the first, the opposite link of the second is still a free exterior variable. In the projection for the second, it is one of the four measured links. Compute the overlap of the two concentrated projections in the energy of the intervening inverse, retaining the dependence in (167) before averaging that opposite link. A small overlap by itself would only separate the tests. One must follow the common scalar potential from (118) through the next solve, or through a whole ordinary gap of §30. The pure raising multipliers already commute in the rank-one variables, so their leading terms alone do not supply this estimate.

**CITED / ARGUED on the target.** The operator with the claimed mass gap in Jaffe and Witten §4 is the physical Hamiltonian. \(H\) here is a weighted differential operator on a finite configuration space. Even an unrestricted positive estimate for this \(H\) at one bare coupling would still need a physical comparison and control under refinement. I see no reason to change the Clay statement on the evidence here. The narrower question worth testing is which part of a neutral covariance must enter a lossy component of the *full inverse*. The estimates above address that question without identifying lattice-time units with physical units.


### 42. Another attack on the unsplit signal

**ARGUED.** Incoming SHA-256 `14cd8b9bbfd18c2d1997d4ec8cf188f69b602f9437309d9647ddd4ef0dd3ad1c`. I return to the unrestricted question in §41. The leading multipliers there can commute. An argument directly on the neutral sector could avoid the need to force incompatible successive high harmonics. I will keep the Wilson measure and allow a change of representation of its correlations.

#### 42.1 Which part of the signal?

**ARGUED.** A measurement inside a return can change every subsequent return. Instead I will examine what can couple into the *unrestricted* sum of long returns. In particular I want a norm estimate on the whole space into which that sum can send a signal. The distinction is important near spectral value one. A bound for the gradients before applying the last inverse square root can lose an arbitrarily large factor there.

**CITED for the question.** Jaffe and Witten §4 requires, in addition to the spectral property, a nontrivial theory with local fields and axiomatic properties. The physical Hamiltonian in that question differs from the diffusion in §2. I find no contradiction in the continuum question. The crossing calculation of 2756 §§13.88–89 suggests using spectral projections on one-forms. Here I derive the needed identities anew. I also considered the positive-delay comparison of 2757 §§83–85, 90–92. Its logarithmic loss is unresolved here. My first test will concern an entire space of inputs to a different operator, the sum including **all** returns, on finite tori. In particular it must make sense without a lower estimate on a two-point function.

### 43. The number of independent link changes seen by a signal

Use the ordinary isotropic Wilson law of §2 with \(b=1+\beta\), any \(\beta>0\). The constants \(c,C\) below are absolute unless indicated otherwise. Take any set \(I\) of links no two of which belong to a common plaquette. Given its exterior, these links are independent. Conditional integration \(E_i\) over one of them has density proportional to \(\exp(B_i\cdot X_i)\) on the unit three-sphere, where \(B_i\) is the sum of the six oriented staples times \(\beta\), with the orientation adjusted to the real inner product. Set
\[
 p_i=1-E_i,\qquad w_i=\sqrt{1+|B_i|^2},\qquad
 M=\sum_{i\in I} w_i p_i .
 \tag{180}
\]
These are commuting operators, also when applied to the coefficients of a form in the invariant frame. They act on the original probability space. With exterior fixed, a function has an orthogonal decomposition indexed by subsets \(J\subset I\), centered on every variable in \(J\) and independent of \(I\setminus J\). Its \(M\) value there is \(\sum_{i\in J}w_i\). A large value thus measures simultaneous sensitivity to many conditional changes. Weak staples get less weight. There is no conditioning on the field having typical staples.

**PROVED.** Write \(\partial\) for the array of all frame derivatives on coefficients. Then
\[
       \langle a, M a\rangle\le C\|\partial a\|^2 .
 \tag{181}
\]
For the single-link estimate put \(t=|B_i|\), \(h=(B_i/t)\cdot X_i\) at \(t>0\). In the one-form energy on that link move to Haar measure by multiplying by the square root of the density. For the resulting one-form \(v\) the expression is
\[
 \int\left[|\nabla v|^2+
  \left(2+\tfrac14 t^2(1-h^2)-\tfrac12 th\right)|v|^2\right]
 =\int\left[|\nabla v-\tfrac t6 dh\otimes v|^2+
  \left(2+\tfrac29 t^2(1-h^2)\right)|v|^2\right].
\]
Indeed the connection Laplacian contributes \(-3th/2\) in addition to the positive square potential, and the action Hessian contributes \(th\) since \(\nabla^2h=-h\,g\). The Ricci tensor is \(2g\). The second equality is integration by parts using \(\Delta h=-3h\). This reproduces the one-link calculation in §16. For a bound growing with \(t\), combine a fixed small fraction of the first expression with the second. This bounds the energy below by \(c\int(|\nabla v|^2+t^2(1-h^2)|v|^2)-Ct\|v\|^2\), but the subtraction could spoil the estimate. Instead the second expression alone controls \(\int(|\nabla v|^2+t^2(1-h^2)|v|^2+|v|^2)\) up to a constant by the triangle inequality. Use
\(\operatorname{div}(h\nabla h)=1-4h^2\). Integrate this identity against \(t|v|^2\) and use Cauchy–Schwarz. It gives
\[
  3t\|v\|^2\le 4t\!\int(1-h^2)|v|^2+
               2t\!\int\sqrt{1-h^2}|v||\nabla v|.
\]
For \(t\ge1\) this proves the required linear growth. The constant term covers \(t\le1\), including zero. The same lower bound holds for centered scalars by differentiating scalar eigenfunctions, using compact ellipticity. Apply this conditional inequality to each coefficient and sum over the links. This proves (181).

**PROVED, change of weight.** For \(W=\exp(\alpha M/b)\), \(0<\alpha\le c\), both signs satisfy
\[
 \left(\sum_j\|[\partial_j,W^{\pm1}] W^{\mp1}a\|^2\right)^{1/2}
       \le C\alpha\|M^{1/2}a\|.
 \tag{182}
\]
Here \(j\) runs over individual frame indices. On each link the factor of the exponential is \(E_i+e^{\pm\alpha w_i/b}p_i\). For \(j\) exterior to \(I\), its derivative only affects a bounded number of these factors. The log-weight derivative is bounded by \(C\alpha\) since \(|\partial_j B_i|\le C\beta\). The conditional expectation commutator is the conditional covariance with \(\partial_jB_i\cdot X_i\). Its conditional operator norm on \(p_i a\) is at most \(C\beta/\sqrt{w_i}\), by (181) on the linear function. It is multiplied by a coefficient bounded by \(C\alpha w_i/b\). At an index on \(i\in I\), the commutator with \(E_i\) is \(-E_i\partial_j\), a conditional pairing with the derivative of the log density by Haar invariance. That derivative has conditional mean zero and second norm at most \(Ct/\sqrt{w_i}\) by the same linear-function bound. All other factors cancel with their inverses since even the differentiated factor acts on just that conditional coordinate, with the exterior held fixed. The claimed squared sum follows by bounded incidence. This argument loses no power of \(b\) at weak staples.

For the coefficient scalar Laplacian \(L=\partial^*\partial\), its conjugated pairing on \(a\) is the pairing of \(\partial W a\) and \(\partial W^{-1} a\). Move the two exterior factors of \(W\) across and use (182) on the two remaining errors. Thus its real part is at least \(\frac34\|\partial a\|^2\) for small absolute \(\alpha\). In the invariant frame the one-form operator \(H\) differs from coefficient \(L\) by a first derivative with constant bounded connection matrices on the row link and by multipliers with row and column norm sums \(Cb\). Indeed the weighted exterior anticommutator is the connection energy plus Ricci and the action Hessian, by commuting the two covariant derivatives and differentiating the drift. In expanding the connection energy only the row link has a connection term, and differentiating a staple only reaches links on its face. Each multiplier depends on a bounded number of links, so conjugation changes its bound by at most a constant factor. To see this, cancel the conditional factors for all links in \(I\) on which the multiplier does not depend, then bound each remaining factor and its inverse by \(e^{C\alpha}\). The same reasoning gives the corresponding bound for the mixed Hessian \(K\) of any deterministic two-group split. Consequently
\[
 \operatorname{Re}\langle a,WHW^{-1}a\rangle
     \ge \tfrac12\|\partial a\|^2-Cb\|a\|^2,\qquad
 \|W K W^{-1}\|\le C\beta .
 \tag{183}
\]
Smooth functions suffice to prove these inequalities. At fixed volume the operators \(W^{\pm1}\) are bounded on the first Sobolev space by (182) and preserve smoothness. The pairing inequalities extend by closure.


### 44. An exponential moment on the entire sum of long returns

**PROVED.** Let \(D\) be the two diagonal compressions together and \(K=H-D\). Set
\[
 S_*=-D^{-1/2} K D^{-1/2},\quad
 V=(1-S_*)^{-1/2}D^{-1/2}d,\quad
 P_\tau=1_{\{|S_*|\ge\tau\}},\qquad 0<\tau<1.
\]
Use any split in which each group omits at least one coordinate direction. For \(\beta\ge1\) the following estimate holds for the *same* \(M\) as (180), on the scalar output space, with no upper bound on \(|I|\):
\[
             \boxed{\quad \|e^{c M/b} V^* P_\tau\|
                       \le C b\,e^{C/\tau} .\quad}
 \tag{184}
\]
For smaller positive couplings the prefactor \(C b\) can be replaced by \(C b(1+\beta^{-1})^C\). A more general version with \(C(1+\sqrt{b/\lambda_D})\) as prefactor applies to any deterministic split with \(D\ge\lambda_D>0\). The singular end \(S_*=1\) has **no distance cutoff** in (184).

**Normalization derived here.** The smooth finite-volume identity \(Hd=dL\) follows by \(d^2=0\). The scalar kernel consists of constants and a harmonic one-form is closed, hence exact on the simply connected product, then zero by adjunction. The compact elliptic operators have positive bottoms off the kernels at fixed volume. Since \(D-K\) is \(D+K\) with one group negated on both sides, both dominate a positive multiple of \(D\) there by boundedness of \(K\). Thus \(\|S_*\|<1\) in that box and \(V^*V\) is the projection off constants:
\[
 \langle dF,H^{-1}dG\rangle
   =\langle F,L L^{-1}G\rangle=\operatorname{Cov}(F,G),
 \qquad H^{-1}=D^{-1/2}(1-S_*)^{-1}D^{-1/2}.
\]
All inverses of \(L\) here omit constants. The bounded \(V\) extends by density. In expanding the middle inverse, the coefficient at \(j\) crossings is
\(\langle VF,(1-S_*)S_*^j VG\rangle\). Each fixed count includes both signs and the full block inverses. Thus after \(2k\) crossings the remaining sum, including that count, is exactly \(\langle VF,S_*^{2k}VG\rangle\). For two readings in the same group all odd terms vanish. This derives the crossing identities without a distance estimate from another row.

**Proof of (184).** Work on the range of \(P_\tau\). This is finite dimensional at fixed volume by compactness of \(D^{-1/2}\), with smooth representatives after applying \(D^{-1/2}\) by the elliptic block equations. Define the maps out of this space by
\[
 U=D^{-1/2}(1-S_*)^{-1/2},\quad
 J=D^{-1/2}(1-S_*)^{1/2},\quad f=\delta U=V^* .
\]
Here \(f\) is a map too. The important estimates and equations are
\[
 \|f\|\le1,\qquad \|J\|\le\sqrt{2/\lambda_D},\qquad
 HJ=-KJ(S_*^{-1}-1),\qquad
 L f=\delta H U=-\delta K J S_*^{-1}.
 \tag{185}
\]
Indeed \(K D^{-1/2}=-D^{1/2} S_*\), and \(\delta H=L\delta\). In the last equation the dangerous negative half power of \(1-S_*\) has changed to a **positive** half power. Directly estimating \(\|U\|\) would lose the result.

Let \(Y=\|WJ\|\), \(W=e^{\alpha M/b}\), for the small absolute constant in (182). Test the weighted \(HJ\) equation on each unit input by its weighted output. By (181) and (183)
\[
       \|M^{1/2} W J\|^2\le (Cb/\tau)Y^2 .
\]
Here and below the double bars on maps are operator norms. The high part \(M>A b/\tau\) of \(WJ\) therefore has norm at most \(Y/2\) for \(A\) large. On the other part bound \(W\) by \(e^{\alpha A/\tau}\). Hence \(Y\le C e^{C/\tau}/\sqrt{\lambda_D}\).

Next use the second equation in (185). On any unit input \(z\), with \(a=W fz\), the weighted divergence on its right pairs against \(W^{-1}\partial W a\). By (181)–(182) this has norm at most \(C\|\partial a\|\). The real lower bound for the conjugated \(L\) then yields
\[
           \|M^{1/2} W f\|\le C\beta Y/\tau .
\]
Split at \(M=b\), using \(\|f\|\le1\) on the lower part. This proves the version with \(\lambda_D\). For the indicated direction splits use (4)–(5), derived here in §§2–4. More explicitly, for a normalized form supported on one group and \(Q\le1\), the scalar projection of its coefficients below \(C b\) has squared norm at least \(1/2\) by (1). Each active row has the two opposite missing witnesses in its plane with the omitted direction. In (4) use this projection as test. Its first three derivative arrays cost \(C b^{j/2}\) at order \(j\) by commuting the scalar drift as in §3. For \(\beta\ge1\) this gives \(1\le C\sqrt b\sqrt Q\). For smaller \(\beta\) use \(B\) of §2 in place of \(b\). This finishes (184).

**PROVED, consequence for a whole sector.** No smoothness of the reading is needed. At \(\beta\ge1\), put
\(q_m(F)=\|1_{\{M<m\}}F\|\). Use the original uncentered function for this test, since \(V\) kills constants. For any integer \(k\ge1\),
\[
 \begin{split}
 \|P_\tau VF\| &\le q_m(F)+C b e^{C/\tau-cm/b}\|F\|,\\
 \|S_*^k VF\| &\le q_m(F)+
       \left[\tau^k+C b e^{C/\tau-cm/b}\right]\|F\| .
 \end{split}                                                     \tag{186}
\]
This follows by adjunction and spectral calculus. In particular, for an absolute \(A\) large enough and \(m>A b\) take \(\tau=A b/m\), leaving an error \(C b e^{-c' m/b}\). For two inputs \(F,G\) the **sum of absolute values** of the grouped coefficients at \(2l,2l+1\), over \(l\ge k\), is at most
\[
                    \|S_*^k VF\|\,\|S_*^k VG\| .                 \tag{187}
\]
Indeed the pair uses the positive multiplier \((1-S_*^2)S_*^{2l}\), and the sum on a diagonal is \(\|S_*^k VF\|^2\). Cauchy–Schwarz twice gives the assertion. For marks in one group this is the absolute sum by actual return count. The exponent \(k\) in (186) can be made arbitrarily large. For fixed \(m\) a nonzero residual remains. This estimate alone is insufficient for a fixed local plaquette.


### 45. Charging the full sum on broad classes of neutral readings

**PROVED.** In a spatial slice take disjoint nonempty lists \(C_j\) of links, \(1\le j\le m\). Require that no face contains links from two different lists. There can be any interactions within one list. The motivating geometry has all links in direction 1, with a different base coordinate \(x_1\) for each list. Write \(K_j=|C_j|\), and
\[
                   \Lambda=\frac1{b^2}\sum_{j=1}^m\frac1{K_j}.
 \tag{188}
\]
In the following theorem \(F\) can be **any** second-integrable function in the indicated space. Given the complement of the lists, let \(\mathcal A_j\) be the linear span of all matrix entries of \({\rm Ad}(X_i)\), \(i\in C_j\). Require
\[
               F\in \mathcal A_1\otimes\cdots\otimes\mathcal A_m
           \quad\text{on almost every exterior.}               \tag{189}
\]
In particular no scalar term can replace a whole list. Coefficients depending on the exterior are arbitrary. Center \(F\) **after** using (189). An example is the color dot product of two magnetic readings after parallel transport from one to the other, using paths that cross each prescribed section on one of its links exactly once. Take arbitrary superpositions. The sections can be wide, the paths can turn between them and the number of paths is immaterial. Inversion transposes the real adjoint matrix. All links between sections can still carry the full Wilson field. The estimate includes gauge-invariant dressings formed on the remaining links.

Take \(\beta\ge1\) and any direction split as in §44. For absolute \(A,C,c>0\), when \(\Lambda>A\) we have
\[
 \begin{split}
 |\mathbb EF|&\le e^{-c\Lambda}\|F\|,\\
 \|1_{\{|S_*|\ge A/\Lambda\}} VF\|
     &\le C b\,e^{-c\Lambda}\|F\|,\\
 \boxed{\quad\|S_*^k VF\|
     &\le \big[(A/\Lambda)^k+C b\,e^{-c\Lambda}\big]\|F\|,
                      \qquad k\ge1 .\quad}
 \end{split}                                                      \tag{190}
\]
The first estimate holds also for \(\Lambda\le A\). All these statements hold with the link coordinate functions in place of the adjoint entries on any designated list, choosing one type for the whole list. At \(0<\beta<1\) use the prefactor in §44. By (187) the two factors in (190) for two readings multiply to bound the complete absolute tail by return count when both are in one group. For unit centered norms divide the bounds on the corresponding uncentered inputs by at most the loss factor \((1-e^{-2c\Lambda})^{1/2}\) in their norms, i.e. multiply by its reciprocal. In particular at fixed coupling and large \(\Lambda\) there is a geometric price through order \(\Lambda/\log\Lambda\) returns and an exponential bound in \(\Lambda\) for **the entire remainder**. This does not assert an exponential rate as \(k\to\infty\) at fixed \(\Lambda\).

#### 45.1 The one-link fluctuation

**PROVED.** For any traceless symmetric real \(4\)-by-\(4\) matrix \(Q\), the conditional link satisfies
\[
  \operatorname{Var}_i(X_i^t Q X_i)\ge
                      c w_i^{-2} \|Q\|_F^2 .                     \tag{191}
\]
All adjoint entries have that form by the quaternion formula for \(X a\bar X\) on imaginary \(a\). The quadratic has zero Haar mean by isotropy of the rotated vector, so its symmetric coefficient has zero trace. The same variance bound holds for linear functions with the Euclidean coefficient norm. Complex coefficients follow by adding the bounds on real and imaginary parts.

Here is a proof including near the preferred pole. Write \(X=(h,\sqrt{1-h^2}\,u)\) along the staple, with \(u\) uniform on the unit two-sphere and independent of \(h\). Use any axis at zero staple. For \(t\ge1\), \(s=t(1-h)\) has density proportional to
\(s^{1/2}(2-s/t)^{1/2}e^{-s}\) on \([0,2t]\). Its normalizing integral is bounded above absolutely and it has an absolute positive density lower bound on \([1/8,1/2]\). In particular \(\operatorname{Var}(h^2)\ge c/t^2\) by taking two separated subintervals and using \(h\ge1/2\) there. On this interval \(1-h^2\ge c/t\). For a trace-free block diagonal part write the top left entry as \(a\) and the lower block as \(Q_0-aI/3\), \(\operatorname{tr}Q_0=0\). If the off-diagonal vector is \(v\), the expression becomes
\[
       a(4h^2-1)/3+2h\sqrt{1-h^2}\,v\cdot u+
                                      (1-h^2)u^t Q_0 u .
\]
After centering, the three parts are orthogonal by the angular mean and sign. The angular second norms of the last two angular functions bound their squared coefficient norms below up to constants by injectivity on fixed finite-dimensional spaces. This proves (191). For a linear function use \(\operatorname{Var}(h)\ge c/t^2\) and the same angular mean. At \(t\le1\) the density is bounded below relative to Haar, so taking the minimum over centering constants proves the claim.

#### 45.2 Tensorizing without counting paths

**PROVED.** Color each \(C_j\) with 19 colors so that links of one color have no common face. Greedy coloring works because each link has at most 18 neighbors. Independently in each list pick one uniform color, allowing empty colors. Their union is an admissible \(I\) for §43. Fix the exterior of **all** lists. The conditional law on the different lists is a product because the action has no face in two lists. For a single list, let \(M_j\) denote its selected part of \(M\) and let \(P\) belong to its span. Thus \(P=\sum_{i\in C_j}X_i^t Q_i X_i\) in the adjoint case. Conditional on the nonselected links of this list, the decomposition of \(P\) has only the constant and centered single-link terms. Therefore the exact squared norm loss for \(e^{-\alpha M_j/b}\) in this conditional space is
\[
             \sum_{i\ {\rm selected}}
                (1-e^{-2\alpha w_i/b})\operatorname{Var}_i(X_i^t Q_i X_i).
\]
This is at least \(c b^{-2}\sum_{i\ {\rm selected}}\|Q_i\|_F^2\) by (191), \(1\le w_i\le C b\), and \(1-e^{-2\alpha w_i/b}\ge c w_i/b\). Average over the other links and the color. Since \(|P|^2\le K_j\sum_i\|Q_i\|_F^2\), the compression of the average of \(e^{-2\alpha M_j/b}\) to the span is between zero and \((1-c/(b^2 K_j))I\). The same proof applies to the linear type.

Conditional on the exterior, \(M_j\) acts on just this list, since each selected staple is independent of every other list as a function of the variables. Independence of the color choices makes the compression of the average of the product the tensor product of these compressions. Its norm is at most \(e^{-c\Lambda}\). Integrating the exterior gives
\[
       \mathbb E_{\rm colors}\|e^{-\alpha M/b}F\|^2
                       \le e^{-c\Lambda}\|F\|^2 .                \tag{192}
\]
The argument holds for every vector of the tensor product, including sums with cancellations and many choices of path. There is no bound by a sum of absolute coefficients.

The constant function is fixed by the exponential. This gives the mean estimate, even conditionally on the exterior. Choose a color realization attaining at most the average in (192) and pair with (184). This gives \(C b e^{C/\tau-c\Lambda}\) for the norm ratio on \(P_\tau\) after changing absolute constants. Choose \(\tau=A/\Lambda\) with \(A\) sufficiently large and use the norm bound on \(V\) elsewhere. This proves (190).

**An additional check on the interpretation.** At arbitrary separation the ordinary conditional mean outside all the lists already costs \(e^{-c\Lambda}\). Alone that observation gives a covariance estimate for exterior marks but says nothing about its expansion. For instance the total covariance with an independent mark can vanish by cancellations. The diagonal sum of all returns after \(2k\) on the **same** mark is nonnegative and (190) bounds it. Its proof required the weighted one-form and scalar equations. No exterior-measurability condition at all is imposed on the second mark in (187).


### 46. A spatial wave for which the return count matters

**PROVED.** There is a family of centered unit neutral readings at times \(0\) and \(N\) on a periodic box of side \(8N\), \(N\) even and increasing. In the Wilson law with equal spacings, choose lists of any common width \(K\) that fit between the endpoints as below. If
\(L=N/(K b^2)\) exceeds a sufficiently large absolute constant, the absolute sum of **all** return coefficients from \(k\) onwards is at most
\[
            C\left[(C/L)^{2k}+ b^2 e^{-c L}\right],\quad k\ge1 .
 \tag{193}
\]
This applies also to the diagonal of either mark. At \(1\le\beta\le A_0\log N\) and \(K\le N^{1-\epsilon}\), the entire tail from \(k=\lceil L\rceil\) is exponentially small in \(L\) for large \(N\). In the one- and three-color free laws, using the same geometry, curl components, normalized averages over paths and smearing, the signed sum at separation \(N\) from \(k=\lfloor c_0 N^2\rfloor\) onwards is bounded **below** by a positive constant. Here \(c_0>0\) is fixed and small. The comparison uses the linear free curvature with trivial parallel transport in the color space. It tests an untruncated expansion on both sides.

**Choice.** Take real nonnegative smooth nonzero functions \(f,g\) supported in small open boxes of the spatial continuum torus of side 8, with first coordinate in \((-3,-2)\) and \((2,3)\) respectively. Use the unit positive \(23\) plaquette at \(x\) and write \(B(x)\) for the imaginary quaternion part of its ordered product based there. For the two windows take
\[
      F_N=\sum_{x,y} f(x/N)g(y/N)\,
             B(x)\cdot
         \left[\sum_{P:x\to y} a_P {\rm Ad}(U_P)\right] B(y),
       \qquad a_P\ge0,\quad\sum_{P:x\to y}a_P=1 .
 \tag{194}
\]
The convention for \(U_P\) takes color at \(y\) to \(x\). Choose \(N\) successive sections of direction-1 links at heights starting at \(x_1=0\), each with \(K\) choices. Use only paths moving forwards in 1 between the two windows, with arbitrary transverse legs on the intervening planes, crossing on one listed link at each height. For example average uniformly over all \(K^N\) choices, joining successive sites by deterministic coordinate paths. No face contains selected links from different heights. Endpoints require no thinning. Conjugation at the two ends proves gauge invariance. The reading is nonconstant for large \(N\). With fields in a common circle subgroup, every transport preserves its axis. One can make the two smeared magnetic sums independently nonzero along that axis by varying a single direction-3 link in each window where the neighboring direction-2 weights differ. Such a difference exists by the support and nonvanishing, and the two adjacent faces give opposite sine contributions. The identity configuration gives zero. Continuity and the positive density give positive variance.

Use the following split. In \(X\) put all spatial links on even slices and all direction-1 links on odd slices. Put the rest in \(Y\). Thus \(X\) misses time and \(Y\) misses direction 1. The time-0 and time-\(N\) readings lie wholly in \(X\). Apply (189)–(190), then (187), to get (193). No extra power of the volume enters. In particular a widely smeared sum with exponentially many terms is covered. Its normalization is by its own standard deviation.

**Free comparison.** On the same torus let the action be \(\beta/2\) times the sum of squared curls and squared divergence of a real link field. Give the harmonic constants any positive precision. Take one such field or three independent copies and use the same color dot product. Divergence completion and the constant mode do not affect the curls. Expanding and commuting differences gives scalar lattice Laplacian precision times \(\beta\) on each polarization at nonzero frequency. Replace \(B\) by the forward curl \(23\) and each color rotation by identity. Now (194) is the product of two smeared curls, summed over colors. Denote the single-color smeared linear variables by \(Z_f,Z_g\). The free reading for three colors is invariant under constant orthogonal color rotations.

Here are normalization and long-delay details. Write \(s=8N\), let \(p=2\pi r/s\) with centered spatial representatives \(r\in\mathbb Z^3\), and put
\[
 a(p)=4\sum_{j=1}^3\sin^2(p_j/2),\qquad
 d(p)=4\sum_{j=2}^3\sin^2(p_j/2),\qquad
 \cosh u=1+a(p)/2 .
\]
For \(p\ne0\) the time column at separation \(j\in[0,s]\) is
\[
         D_j(p)=\frac{e^{-uj}+e^{-u(s-j)}}{2\beta\sinh u\,(1-e^{-us})}.
\]
Indeed it solves the homogeneous difference equation off zero and its jump at zero gives the unit source. If \(\widehat f_N(p)=s^{-3/2}\sum_x f(x/N)e^{-ipx}\), the two-by-two cross-covariance matrix \(C_j\) of the linear variables has \(f,g\) entry
\(\sum_{p\ne0}\overline{\widehat f_N(p)}\widehat g_N(p)d(p)D_j(p)\), with the corresponding diagonal formulas. It is real positive semidefinite. At \(j=0,N\), both diagonal entries lie between \(c N^4/\beta\) and \(C N^4/\beta\) with constants depending on the windows. Indeed for every fixed integer \(M_0\) one has
\[
 |\widehat f_N(p)|+|\widehat g_N(p)|
                 \le C_{M_0}N^{3/2}(1+|r|)^{-M_0}.
\]
Use repeated summation by parts along a largest component of \(r\) and bounded derivatives of the windows. Also \(d(p)D_j(p)\le C|r|/(\beta N)\) since \(su\ge c\), \(u\asymp |r|/N\). For each window there is a fixed \(r\) with \((r_2,r_3)\ne(0,0)\) and nonzero continuum Fourier coefficient, or it would be constant in the transverse variables. The Riemann sum there supplies the lower bound since \(d(p)D_j(p)\ge c_r/(\beta N)\). Gaussian pairing gives centered product covariance
\((C_j)_{ff}(C_j)_{gg}+(C_j)_{fg}^2\) per color, with independent colors adding. Hence the normalized time-\(N\) correlation is at least \(d_0>0\) uniformly. The same estimates using \(d(p)\) alone give \(\|d Z_f\|^2+\|d Z_g\|^2\le C N\), since these are deterministic derivative norms. The centered normalized product \(F\) has
\[
                           \|dF\|^2\le C\beta/N .               \tag{195}
\]

For completeness, on the relevant Gaussian one-forms the crossing expansion is finite dimensional before summing the powers. On rows in polarizations 2 and 3 at nonzero spatial frequency, with coefficients linear in the free variables of nonzero spatial frequency, \(H\) is the scalar Gaussian generator on coefficients plus the precision on rows, by differentiating the linear drift. The same algebra as §44 applies on this space since the scalar generator on centered quadratics has positive eigenvalues and differentiation stays inside the indicated space for our marks. Diagonalize the linear coefficient generator, with eigenvalue \(\beta q\ge0\). On a spatial row frequency \(p\) the two diagonal blocks equal \(\beta(2+a(p)+q)\), and the mixed blocks are minus \(\beta\) times the two time shifts. On even layers \(S_*^2\) is thus
\[
       (2+\mathrm{shift}_2+\mathrm{shift}_{-2})/(2+a(p)+q)^2 .
\]
For \(l\le N^2\) each entry of its \(l\)-th power has modulus at most \(C/\sqrt{l+1}\). The time Fourier average is bounded by the average of \(|\cos(2\pi j/s)|^{2l}\) on the \(s/2\) modes. Bound the summands by Gaussians in the distance to \(\pi\mathbb Z\), then compare the decreasing sums to the integral and an endpoint term \(C/s\). Both gradients are supported on their single time layers. By (195) and Cauchy–Schwarz over the other frequencies, the actual coefficient at \(2l\) crossings is at most \(C/(N\sqrt{l+1})\) in modulus. Thus the part through \(l< c_0 N^2\) costs \(C\sqrt{c_0}+C/N\), less than \(d_0/2\) for small fixed \(c_0\) and large \(N\). This proves the free lower bound.

**Scope.** The paths in (194) constrain the *reading*. They impose no restriction on any interior part of the Wilson covariance. The price (193) acts even on trajectories that could follow all of §§25–41's rules for harmonic visits. The free result is insensitive to the chosen normalized path averaging since its comparison connection on the color indices is trivial. There is no identification here between (194) and a renormalized local field. In particular a small norm after one physical step could affect a comparison normalized instead by a pair at positive delay.


### 47. A sharp limitation from the same Wilson law

**PROVED.** The reciprocal widths and the two powers of \(b\) in (188) have a converse for (189) as an angle with exterior scalar functions. Use direction-1 links in a spatial slice at distinct heights as in §46, now choosing the transverse positions within each section spaced by at least six in the periodic max distance. Take periods at least eight. Write \(\mathcal A\) for the space (189) with real adjoint entries and arbitrary exterior coefficients. At every \(\beta\ge1\) its orthogonal projection \(\Pi\) in the Wilson law satisfies
\[
             e^{-C\Lambda}\le \|\Pi 1\|^2
                            \le e^{-c\Lambda} .
 \tag{196}
\]
The projected function is gauge invariant. Moreover any bounded gauge-invariant exterior reading \(G\), in particular one on another time slice, can be made into \(F=\Pi G\in\mathcal A\) with
\[
             \|F-G\|^2\le (1-e^{-C\Lambda})\|G\|_\infty^2 .
 \tag{197}
\]
One can take \(G\) on the same slice away from the lists as well. Here the exterior coefficients in (189) and the projection can use adjacent times. A small-\(\Lambda\) conclusion about a purely spatial preparation would require respecting that distinction. Below I also give a version confined to one slice.

The closest approximation to a constant is useful here because arbitrary \(G\) then travels with it. In particular, for any deterministic split and **all** counts \(k\) at once, \(\|S_*^k V F-S_*^k V G\|\le\sqrt{C\Lambda}\,\|G\|_\infty\). Thus allowing wide sections can preserve a putative slow exterior component. This constructs actual Wilson approximations. It does not construct the slow component.

#### 47.1 Two estimates on staples

**PROVED.** Put \(t_i=|B_i|\). Uniformly for the chosen links,
\[
 \Pr(t_i<\beta)\le C e^{-c\beta},\qquad
 \Pr(t_i<z,\ t_l<y)\le C z^3 y^3,\quad 0<z,y\le1 ,
 \tag{198}
\]
where the pair in the second estimate is distinct in the same list. Its one-link version is \(Cz^3\).

Here is the probability input for the first bound. For any face \(p\), \(h_p=\operatorname{Re}U_p\), write \(z_0=\int e^{\beta h}\,dX\) on one sphere. Then
\(\mathbb E e^{-\beta h_p}\le1/z_0\). For proof use the direction of one edge of \(p\) as transfer time. The one-step kernel on the remaining links is the product convolution with factors \(e^{\beta W_e\cdot V_e}\), averaged over gauge transformations of the upper slice and sandwiched by the two positive multiplication operators carrying the spatial half-weights. This follows by integrating the links in the transfer direction. Its trace power at the period gives the Wilson partition function by joining the half-weights. Each convolution factor is positive semidefinite by the tensor expansion of the exponential of a dot product. On constants it acts by \(z_0\). Therefore removing a single face, which replaces its factor by the projection onto constants, gives a step operator dominated by \(1/z_0\) times the original in positive operator order. Indeed the product convolution commutes with the common gauge projection even with a removed factor, by left and right invariance on each link, and the sandwich preserves the order. Pairing with the positive power of the remaining identical steps in the trace proves the claim. The kernels are bounded on compact spaces and products of at least two steps are trace class. Since \(z_0\ge c e^\beta b^{-3/2}\) by integrating a cap of radius \(b^{-1/2}\), the probability that \(h_p\le1/2\) is \(\le C e^{-c\beta}\). If \(t_i<\beta\), the sum of the six incident readings is \(B_i\cdot X_i/\beta<1\), so at least one of them is \(\le1/2\). This proves the first estimate.

For the second, leave free just the opposite parallel link in one incident face per tested link. Each occurs in exactly one of that link's six staples, by the periods. The spacing keeps the two private links independent conditionally and out of the other staple sum. The map of each to its oriented unit staple is an isometry. Its conditional density relative to Haar is at most \(C b^{3/2}\) by the same cap lower bound at conditional parameter \(\le6\beta\). A Euclidean ball of radius \(z/\beta\) intersects the unit three-sphere in a set of Haar mass \(\le C(z/\beta)^3\), by the chord metric and the cap area formula. This gives both small-ball bounds, including the uniformity in \(\beta\).

#### 47.2 The optimal single-section approximation

**PROVED.** Given the exterior the selected links are all independent for these lists. Let \(\widehat B_i=B_i/t_i\). The null case has probability zero by (198). Within the span on link \(i\) consider
\[
 Y_i=\tfrac13\operatorname{tr}({\rm Ad}(\widehat B_i)^t{\rm Ad}(X_i))
           =(4(\widehat B_i\cdot X_i)^2-1)/3 .
\]
The equality follows by quaternion multiplication. The space of real linear combinations of adjoint entries is the entire space of trace-free quadratics: the three diagonal entries span the three independent trace-free combinations of coordinate squares, while sums and differences of opposite off-diagonal entries give the six mixed monomials. Averaging over the rotations fixing \(\widehat B_i\) projects that span to the line of \(Y_i\). This averaging preserves the law and the target constant. Consequently the best approximation to one in the list span is a combination of these \(Y_i\). Write \(\mu(t),v(t)\) for the conditional mean and variance of \(Y_i\) at \(t_i=t\). Define \(I(t)=\mu(t)^2/v(t)\) and
\[
          D_j'=\sum_{i\in C_j} I(t_i),\qquad
          a_j=\frac{D_j'}{1+D_j'} .
\]
The projection of 1 on the list is
\(\sum_{i\in C_j}(\mu(t_i)/v(t_i))Y_i/(1+D_j')\). Indeed its pairing with each \(Y_i\) is \(\mu(t_i)\) by conditional independence. Its conditional mean and squared norm are both \(a_j\).

The bounds needed are
\[
             I(t)\ge c\begin{cases}t^4&0<t\le1,\\ t^2&t\ge1.\end{cases}
 \tag{199}
\]
At zero Haar mean of \(Y\) vanishes. In the expansion of its weighted mean numerator, odd powers of \(h=\widehat B\cdot X\) integrate to zero. Every positive even power gives a positive multiple of \(\operatorname{Cov}_{\rm Haar}(h^2,h^{2l})>0\) by comparing two independent heights. The term of degree two suffices up to one. Above one the mean is bounded below by its value at one, since in the \(|h|\) law the log derivative of the weight \(\cosh(t|h|)\) is increasing in \(|h|\). The variance is bounded by a constant and for \(t\ge1\) by \(C/t^2\), since \(s=t(1-h)\) has bounded second moment by its density in §45. This proves (199).

For \(K_j=1\), (198)–(199) give \(\mathbb E\log(1+1/D_j')\le C/b^2\). Indeed on \(t\ge\beta\) use the direct bound, and elsewhere the log is at most \(C(1+|\log\min(t,1)|)\), with bounded second moment by the small-ball bound. Use Cauchy–Schwarz with the exponential probability. For \(K_j\ge2\), distinct \(i,l\) in one list satisfy
\[
                 \mathbb E\,(I(t_i)+I(t_l))^{-1}\le C/b^2 .
\]
When either parameter is at least \(\beta\) this follows directly. On the remaining event use Hölder with exponent \(5/4\). The \(5/4\) moment of the inverse is bounded because at \(\max(t_i,t_l)<1\) the inverse is at most \(C\max(t_i,t_l)^{-4}\), and the joint probability below \(z\le1\) is \(O(z^6)\). This leaves an exponential gain from (198). Average over all unordered pairs and use convexity of the reciprocal, since their mean sum is \(2D_j'/K_j\). We obtain
\[
                   \mathbb E[-\log a_j]\le C/(K_j b^2).
\]
No independence of the different staple magnitudes was assumed.

By the conditional tensor product, \(\Pi 1\) is the product of the list projections, its squared norm is \(\mathbb E\prod_j a_j\), and \(\Pi G=G\,\Pi 1\) for exterior \(G\). These projections are measurable by the formulas and conditional minimization proves optimality in the full space. Gauge invariance follows from the common end rotations of the staple and the link, or by uniqueness of projection. Jensen on the sum of logarithms proves the lower half of (196), and (192) applied to \(\Pi1\) proves the upper half. Conditional squared error is \(1-\prod_j a_j\) for 1. This proves (197).

**What this tests.** The lower bound is for the projection of a scalar. It gives no lower bound on a massless Wilson two-point function. The products of local scalar contractions used here are admissible in (189) but need not carry a single unscreened color from one end of a path to the other. A width gain for more restricted color tensors remains possible.


### 48. The approximation can be made inside one spatial slice

**PROVED.** For each of \(m\) distinct heights in direction 1 of one slice, lay out \(2K_j\) candidate links in direction 1, at transverse periodic max distances at least six within that height. Pair them arbitrarily at each height. For some choice of one member of each pair to form the actual lists, there is a real neutral function \(Z\) on **just that spatial slice** in (189) such that, for \(\beta\ge1\),
\[
           \boxed{\quad
           \|Z-1\|^2\le C\Lambda,\qquad
           \|(Z-1)G\|^2\le C\Lambda\|G\|_\infty^2 .
           \quad}                                                 \tag{200}
\]
The same \(Z\) works for every bounded \(G\). For \(G\) exterior to the chosen links, \(ZG\) still obeys (189). All constants are volume independent. The useful direction is \(\Lambda\) small. For large \(\Lambda\) the first inequality alone would be trivial. The choice of lists can depend on the law but does not depend on the realization or \(G\). The proof uses cancellation between a measurement on the list and a normalization measured on the other members of the pairs. It requires neither a mixing assumption nor a replacement of the time neighbors by independent variables.

#### 48.1 A simultaneous energy estimate

**PROVED.** For any set \(\mathcal P\) of distinct plaquettes containing direction 1 and every fixed positive integer \(q\),
\[
   \mathbb E\prod_{p\in\mathcal P}(1-h_p)^q
                       \le (C_q/b^q)^{|\mathcal P|} .             \tag{201}
\]
In §47.1 remove all faces of the set, using direction 1 as transfer. At each step \(l\) the resulting positive operator \(T_l\) satisfies \(0\le T_l\le z_0^{-n_l} T\), where \(n_l\) is the number removed there and \(T\) is the unmodified step. For tensor factors this follows by successively replacing one convolution by the constant projection. The order implies the corresponding inequality on each ordered eigenvalue by the variational principle. For period \(s\) the absolute trace of the product is bounded by \(\prod_l(\operatorname{tr} T_l^s)^{1/s}\). To recall the trace inequality, in finite dimension the products of the top \(r\) singular values of a product are bounded by the products of the individual top-\(r\) products by taking the \(r\)-th exterior power. Taking logs gives decreasing sequences with ordered initial sums. Their sums of \((x-a)_+\) have the same order by maximizing over initial segments. Integrate against \(e^a da\) to compare sums of exponentials and then use scalar Hölder, with zeros by continuity. Approximation by finite rank operators works here by Hilbert–Schmidt convergence, using two such factors for trace norm and operator norm for the rest. This proves
\(\mathbb E\prod_{p\in\mathcal P} e^{\beta(1-h_p)}
 \le (C b^{3/2})^{|\mathcal P|}\).
That crude bound alone would lose a power of \(b\). Instead reduce each selected coupling to **\(\beta/2\)**. We verify the necessary comparison explicitly next.

For a quaternion convolution \(K_t\) with kernel \(e^{t X\cdot Y}\) on the unit sphere, \(K_t/z(t)\) is increasing in positive operator order for \(t\ge0\), where \(z(t)=\int e^{th}dX\). To see this, take the integral against a homogeneous harmonic polynomial \(P_d(Y)\) of degree \(d\). Under a standard four-dimensional Gaussian, completing the square gives
\(\mathbb E[e^{v\cdot Y}P_d(Y)]=e^{|v|^2/2}P_d(v)\), since Gaussian averaging contracts pairs of derivatives and the Laplacian of \(P_d\) vanishes. Here \(Y\) in this Gaussian identity is the full Gaussian vector. Separate its uniform direction and radius. Comparing terms of degree \(d+2k\) in \(v\) and using the radial moment \(2^{d+k}(d+k+1)!\), by the radial integral, gives eigenvalue
\[
       L_d(t)=\sum_{k\ge0}
              \frac{(t/2)^{d+2k}}{k!(d+k+1)!}.
\]
All other powers give zero. The harmonics are complete since ordinary polynomials are dense and decompose into harmonics times powers of squared radius, by subtracting traces. In particular \(L_0=z(t)\). For \(\nu\) a positive integer put \(J_\nu(t)=\sum_{k\ge0}(t/2)^{\nu+2k}/[k!(\nu+k)!]\). The ratio \(J_{\nu+1}/J_\nu\) is increasing. Indeed the integral of \(e^{th}\) against the probability on \([-1,1]\) proportional to \((1-h^2)^{\nu-1/2}\) equals \(\nu!(2/t)^\nu J_\nu(t)\) by termwise integration. For example the even moments follow from the recursion \(m_{2k}/m_{2k-2}=(2k-1)/(2k+2\nu)\) by parts. Its logarithmic derivative is the ratio by the series, and its second logarithmic derivative is a variance. Thus \(L_d/L_0=J_{d+1}/J_1\) is increasing by multiplying the consecutive ratios. Continuity handles zero.

Repeat the trace argument with factor \(z(\beta/2)/z(\beta)\) for each changed face. The height density, or the substitution of §45.1, bounds \(z(t)\) above and below by absolute multiples of \(e^t(1+t)^{-3/2}\). It follows that
\[
   \mathbb E\prod_{p\in\mathcal P} e^{(\beta/2)(1-h_p)}
                                     \le C^{|\mathcal P|}.
\]
Use \(x^q\le C_q e^{x/2}\) for \(x\ge0\) to prove (201). This proof only needs a common axis on the selected plaquettes.

#### 48.2 A spatial observation of the staple

At each candidate \(i\), let \(S_i\) be the sum of its **four spatial** unit staples without the \(\beta\) factor. Use the observable
\[
     X_i'=\mathbf1_{\{|S_i|\ge3\}}
                    \frac{4(\widehat S_i\cdot X_i)^2-1}{3} ,
 \tag{202}
\]
with zero understood when the indicator vanishes. Only this paragraph and the following proof use \(X_i'\). It is a scalar in the adjoint span with coefficients on spatial noncandidate links. Indeed the other parallel edges of these four faces are at the same height and one transverse step away. Denote the event \(|S_i|\ge3\) by \(A_i\).

**PROVED.** Given the complement \(\mathcal E\) of **all candidates** in the four-dimensional field, the \(X_i'\) are independent, bounded by one in modulus, and
\[
        \mathbb E[X_i'\mid\mathcal E]\ge c\,1_{A_i}.
\]
On \(A_i\) the other two staples have sum of norm at most 2. Consequently \(t_i\ge\beta\) and the angle between \(S_i\) and \(B_i\) has sine at most \(2/3\), by the distance to the line along \(B_i\). The axial average of a trace-free quadratic at parameter \(t_i\) is its value on \(\widehat B_i\) times \(\mu(t_i)\). This follows by averaging the orthogonal coordinates at fixed height as in (191). Apply (199)'s mean proof and \(4(1-4/9)-1>0\). This proves the lower bound.

Also, pointwise,
\[
               0\le1-X_i'\le C\sum_{p\text{ spatial at }i}(1-h_p).
 \tag{203}
\]
The sum on the right without \(C\) is \(4-S_i\cdot X_i\), at least one outside \(A_i\). On \(A_i\) use \(1-u^2\le2(1-u)\) and \(|S_i|\le4\). Different candidates use disjoint lists of faces. Thus (201) gives for any distinct candidates
\[
       \mathbb E\prod_{i\in J}(1-X_i')^q
                            \le (C_q/b^q)^{|J|} .                \tag{204}
\]
Indeed bound each power of the four-term sum by \(4^{q-1}\) times the sum of powers.

There is an absolute \(\eta>0\) such that the probability of fewer than \(2\eta K_j\) good indicators \(A_i\) in a list of candidates is at most \(C/(K_j b^2)\). For sufficiently large \(\beta\), failure entails at least \(K_j\) bad indicators. Apply (204) with \(q=2\) to those failures and count subsets by \(4^{K_j}\), giving \((4C_2/b^2)^{K_j}\), adequate after fixing a large threshold. In the remaining compact coupling interval, condition on all links except the four opposite parallel links of the four spatial staples for each candidate at this height. The spacing gives no shared face between any two of these free links, including within a four-tuple: their distinct displacements are signed unit axes with pairwise distance two in lattice steps. The other sides of each staple are fixed. Conditional densities are uniformly bounded below relative to Haar on the compact interval. Each four-tuple has a fixed positive chance \(p\) that all its staples lie in one prescribed small cap and hence that \(A_i\) holds. The trials are conditionally independent. The probability of fewer than \(2\eta K_j\) successes is at most \(e^{2\eta K_j}(1-p(1-e^{-1}))^{2K_j}\) by applying Markov's inequality to the exponential of minus the count. Choose \(\eta\) sufficiently small for exponential decay. This proves the probability estimate over the full range.

#### 48.3 Choosing the spatial ratio

Choose exactly one of each pair by independent fair coins. Let \(a,d\) be the averages of \(X_i'\) over the chosen and unchosen members, respectively, at one height. If the good indicator count there is too small as just defined put \(Z_j=0\). Otherwise put
\[
                  Z_j=\frac{a}{\max(d,\delta)},\qquad
                  Z=\prod_j Z_j ,
\]
where \(\delta>0\) is an absolute constant so small that
\(\mathbb E[(a+d)/2\mid\mathcal E]\ge 3\delta\) whenever the count passes. The flag and the denominator are independent of the chosen variables **as functions**. Thus for each fixed coin choice \(Z\) is gauge invariant and lies in (189). Only spatial links enter it.

For a passing height set \(u=(a+d)/2,\ v=(a-d)/2\). With the field fixed \(u\) is fixed and \(v\) is symmetric in the coins, with second moment at most \(C K_j^{-2}\sum_i(1-X_i')^2\), by expanding independent pair differences. On \(u\ge2\delta\) and \(|v|\le\delta\),
\[
                 Z_j=1+2v/u+O_\delta(v^2),\qquad
                 Z_j^2=1+4v/u+O_\delta(v^2).
\]
The complementary \(|v|>\delta\) costs at most \(C_\delta\) times the second moment since the ratios are bounded. By symmetry the linear contributions vanish on the truncated event. Conditional on \(\mathcal E\), the probability of \(u<2\delta\) is at most \(C_\delta K_j^{-2}\sum_i\mathbb E[(1-X_i')^2\mid\mathcal E]\), by the conditional mean, independence and the variance estimate about 1. Thus for \(r=1,2\) the conditional moments over candidates and coins obey
\[
      |\mathbb E[Z_j^r\mid\mathcal E]-1|\le D_j,\qquad
      D_j=C K_j^{-2}\sum_{i\text{ at }j}
                           \mathbb E[(1-X_i')^2\mid\mathcal E] .
\]
On the event of all heights passing, conditional products therefore differ from one by at most \(\prod_j(1+D_j)-1\). The expectation of this last expression is at most \(e^{C\Lambda}-1\) by expanding over distinct heights, using conditional independence to join the factors back before applying (204). When any height fails, \(Z=0\), at squared error one with probability at most \(C\Lambda\) by the union bound. Hence the joint mean squared error is \(\le C\Lambda+3(e^{C\Lambda}-1)\). For \(\Lambda\le1\), select a coin choice of at most average squared error. For \(\Lambda>1\) one may use \(Z=0\). This proves (200).

**Implication for (190).** The loss in (190) is uniform over very general dressings. The approximation just proved works with those dressings in the physical slice itself. For example for fixed \(\beta\), \(m=N,\ K_j\asymp N^2\) one can use lists in that slice with squared error \(O(1/N)\) for any bounded exterior scalar of unit supremum. For any bounded family of such scalars with variances bounded away from zero, centering and normalizing changes their vectors by \(O(N^{-1/2})\), uniformly for all subsequent contractions, including every return tail and every positive time transfer power in a vacuum limit if the same norm estimate holds there. For the periodic finite-box covariance no vacuum limit is needed. This is an evasion by scalar factors, not a demonstration of cheap color transport along a single path.


### 49. A loss inside each return, with the input left entirely free

**PROVED.** Now impose **no list condition on the marks**. Here (189) is measured on the solution at an intermediate visit. Its norm cost for a single full return is at most \(C/\Lambda^2\). Even if many ordinary returns intervene, there is an exponential cost per measured visit down to a density exponentially small in \(\Lambda\), in the precise signed expansion below. For the control in §46 **every** return can make the measured visit. This result does not require a thin path in either input.

Use \(\beta\ge1\) and the splits of §44. Denote the two diagonal blocks of \(D\) by \(D_X,D_Y\) and the off-diagonal block of \(S_*\) from \(X\) to \(Y\) by \(T\). Set \(R=T^*T\). For a family of lists as in §45, let \(\mathcal C\) consist of one-forms supported in \(Y\), all of whose frame coefficients obey (189), in the form domain of \(D_Y\). Define
\[
   P=\operatorname{proj}_{D_Y^{1/2}\mathcal C},\qquad
             B_1=T^*P T,\quad B_0=T^*(1-P)T .
 \tag{205}
\]
The space is closed in the form norm, since (189) is a closed conditional subspace in the second norm and the form norm controls that norm. The conditional projection exists measurably by finite Gram matrices, using a fixed independent polynomial basis and the positive density. \(D_Y^{-1/2}P D_Y^{-1/2}\) is exactly the variational inverse on the specified space, since testing against every admissible row is ordinary orthogonal projection after applying \(D_Y^{1/2}\). Thus adding the two parts back gives the original intervening inverse. Both terms are positive; their sum \(R\) includes the original signed mixed Hessians. There is no replacement of a coupling.

There are absolute \(A,C,c>0\) such that for
\(\Lambda\ge A(1+\log b)\),
\[
 \boxed{\quad
       0\le B_1\le {C\over\Lambda^2}(1-R)+e^{-c\Lambda} I,
       \qquad B_0+B_1=R\le I .
       \quad}                                                    \tag{206}
\]
The term \(1-R\) matters. A single-return norm bound alone would only control a polynomially small visit density.

#### 49.1 The angle in the energy of the inverse

Extend \(P\) by zero on \(X\). With \(P_\tau\) as in §44,
\[
                \|P P_\tau\|\le C b^2 e^{C/\tau-c\Lambda}.
 \tag{207}
\]
To prove this use \(J_0=D^{-1/2}\) restricted to \(P_\tau\), with \(\|J_0\|\le C\sqrt b\). The same equations as (185) give
\(H J_0=-K J_0(S_*^{-1}-1)\) and \(D J_0=-K J_0 S_*^{-1}\). As in the first weighted estimate there, (183) bounds \(\|M^{1/2}W J_0\|^2\) by \(Cb/\tau\) times \(\|WJ_0\|^2\). Absorb above \(A' b/\tau\) to get \(\|W J_0\|\le C\sqrt b e^{C/\tau}\) for **every** color choice. It follows that \(\|W D J_0\|\le C b^{3/2} e^{C/\tau}\). For \(a\in\mathcal C\), \(\|D^{1/2}a\|=1\), the vector-valued (192) gives a single choice of colors with
\(\|W^{-1}a\|\le C\sqrt b\,e^{-c\Lambda}\). Indeed apply the averaged bound to every coefficient, then sum before choosing colors. For a unit \(z\in P_\tau\), pair
\[
       \langle D^{1/2}a,z\rangle
           =\langle W^{-1}a, W D J_0 z\rangle .
\]
This proves (207) in the required norm, even for arbitrarily rapid dependence of the exterior coefficients. A second-norm angle between unweighted functions would not imply it.

Put \(\tau=A_1/\Lambda\) with a sufficiently large absolute \(A_1\), increasing \(A\) as necessary so \(\tau\le1/2\). Then (207) costs \(e^{-c'\Lambda}\). The spectral split at \(\tau\) gives \(\|PT\|\le \tau+e^{-c'\Lambda}\). On \(1_{\{R\ge1/4\}}\) the stronger bound \(e^{-c'\Lambda}\) holds because \(S_*^2\) has \(X\) block \(R\), and \(S_*\) preserves the spectral projection of its square. On the rest \(1-R\ge3/4\). Split an arbitrary input into these two orthogonal pieces before applying \(PT\), and use the squared sum bound twice the sum of squares. This proves (206).

#### 49.2 An exponential price per visit after ordinary turns

For centered unit readings on \(X\) set \(s_F=D_X^{-1/2}dF\), extending by density. Eliminating \(Y\) from the two block equations gives
\[
       \operatorname{Cov}(F,G)
             =\langle s_F,(1-R)^{-1}s_G\rangle,\qquad
               \|s_F\|,\|s_G\|\le1 .
\]
The norm bound follows by taking \(F=G\). The power \(R^l\) uses exactly \(2l\) crossings by the off-diagonal rule. At each of the \(l\) visits one may use different deterministic lists with (188) at least \(\Lambda\), with no restriction on overlaps between visits. Let \(a_{l,j}\) be the coefficient of \(z^j\) in
\[
       \left\langle s_F,\prod_{r=1}^l
         (B_{0,r}+z B_{1,r})\,s_G\right\rangle .
\]
An empty product gives the zero-return term. Each coefficient sums all positions of exactly \(j\) measured visits, with signs before absolute value. Evaluating at one restores the entire count.

Take \(z_0=c_1\Lambda^2\ge2\) for a small absolute \(c_1\), again increasing the threshold on \(\Lambda\). By (206),
\[
       B_{0,r}+z_0 B_{1,r}
         \le R+\tfrac12(1-R)+z_0 e^{-c\Lambda}I .
\]
For complex \(|z|=z_0\), the norm is bounded by the real-radius norm, by pairing the two stacked square roots with the phase on one summand. Hence
\[
 |a_{l,j}|\le z_0^{-j}\exp(l z_0 e^{-c\Lambda}).
\]
For \(\rho=e^{-c\Lambda/2}\), by increasing the threshold, \(z_0 e^{-c\Lambda}\le\tfrac12\rho\log z_0\). In particular
\[
 \boxed{\quad
   j\ge \rho l\quad\Longrightarrow\quad
     |a_{l,j}|\le (C/\Lambda)^j,\qquad
   \sum_{l\ge k}\ \sum_{j\ge \gamma l}|a_{l,j}|
       \le {2\,z_0^{-\gamma k/2}\over 1-z_0^{-\gamma/2}}
                 \quad(\rho\le\gamma\le1,\ k\ge1).
   \quad}                                                       \tag{208}
\]
Use \(z_0\ge4\) for the geometric factor two. At each fixed \(\beta\), including one, one can choose fixed finite lists fitting all sufficiently large boxes. The loss in (208) is uniform in the box and the time separation. It holds in the presence of arbitrarily many other turns subject to the stated density. For one prescribed set of \(j\) positions with all other returns unrestricted, the bound is even \((C/\Lambda^2)^j\) by the single norm in (206). The estimate for exponentially small density uses (207) as well. There is no assertion of a probability distribution on ordered visits.

**PROVED, free control on the same internal measurement.** Use the split of §46 and lists consisting of direction-1 links. The measurement on each intervening velocity is membership in the span of the color transport entries on one crossing of each section with arbitrary exterior coefficients. In the one- and three-color Gaussian models these entries are those of the identity, so this is the space of coefficients independent of the listed potentials. The entire free linear sector in §46 consists of coefficients on polarizations 2 and 3 only. It is invariant under the block solves and mixed steps, and every \(Y\) solve belongs to the measured subspace. Consequently \(B_0\) kills the contributing inputs and \(a_{l,j}=0\) for \(j\ne l\) on these marks. With fixed lists, all of §46's positive long-distance tail is in the part charged by (208). The free test can use any normalized smooth two-window path average in (194), including windows that have no relation to the chosen intermediate sections. The Wilson bound applies to *all* inputs of the specified supporting group. This comparison uses the transport operation of the respective theories. The two conditional polynomial subspaces on the two different probability spaces have not been identified with each other.


### 50. Two parallel links restore the same price with arbitrary surroundings

**PROVED.** The cost \(1/b^2\) per isolated adjoint crossing can also be attained **conditionally**, using just one extra link. This will give a lower visit frequency in the same expansion as (208), without a hypothesis about the unrestricted norm. Conditioning on all but one link alone could leave a vanishing staple. The second link is important.

Leave free two opposite parallel links of a face, rotating or inverting coordinates so their conditional density is proportional to
\[
       \exp\{\beta(X\cdot V_0 + u\cdot X + v\cdot V_0)\},
       \qquad |u|,|v|\le5.                                    \tag{209}
\]
The two links occur together in just that face. For fixed exterior the top and bottom changes of frame giving the displayed dot product are isometries. Let \(E_{\rm pair}\) be conditional integration of this pair. For the original \(X\) link write \(B_i/\beta\) for the full staple, which in these coordinates is \(V_0+u\).

**Uniform probability of a substantial staple.** With \(\varepsilon=1/100\),
\[
            \Pr(|V_0+u|\le\varepsilon\mid{\rm exterior})
                            \le C b^3 e^{-c\beta}.                \tag{210}
\]
The optimal exponent divided by \(\beta\) for fixed \(V_0\) is
\(f(V_0)=|V_0+u|+v\cdot V_0\). Choose a unit vector \(w\) perpendicular to \(V_0,u,v\) in four dimensions. For \(r=1/10\), replacing \(V_0\) by \(\sqrt{1-r^2}V_0+rw\) increases \(f\) by at least \(r-\varepsilon-5r^2=1/25\) on the bad event. The norm term is at least \(r\) by its component along \(w\). The exponent before multiplying by \(\beta\) is uniformly Lipschitz on the product. Two caps of radius \(c/b\) about any maximizing pair provide mass \(\ge c b^{-6}\) with exponent loss bounded by a constant. This first gives \(C b^6 e^{-\beta/25}\), implying (210) by reducing \(c\). This argument is uniform over all the other faces, which need no probability estimate. In particular \(t_i\ge c\beta\) except on this exponentially small event.

**A normalized insertion.** Take a smooth cutoff \(\chi\in[0,1]\) zero below \(\varepsilon/2\) and one above \(\varepsilon\), and set
\[
         U_i=\chi(|B_i|/\beta)Y_i,\qquad
         Z_i=\frac{U_i}{E_{\rm pair}U_i}
 \quad (Y_i\text{ from §47.2}).
\]
Then \(Z_i\) belongs to the adjoint span on the selected link \(i\), with coefficients on the other links, and is a gauge-invariant scalar. In particular the denominator is independent of *both* free links. Uniformly at \(\beta\ge1\),
\[
       E_{\rm pair} Z_i=1,\qquad
       E_{\rm pair} |Z_i-1|^2\le C/b^2,\qquad
            |Z_i|+|\partial Z_i|\le C .                          \tag{211}
\]
Indeed \(E_i U_i=\chi\mu(t_i)\ge0\) and on the good event at large \(\beta\) this is bounded below by a positive constant by §47.2. On the remaining compact interval uniform lower density of the pair on the two spheres gives a uniform chance that \(|V_0+u|\ge1/2\): use the hemisphere having nonnegative dot product with \(u\). The positive continuous mean on that interval of heights is bounded below. Thus \(E_{\rm pair}U_i\ge c\). On the good event \(E_i|1-Y_i|^2\le C/b^2\) by the height estimate of (199), with a larger constant for \(\varepsilon\beta<1\). On the bad event use (210). These two inequalities give the variance bound before and after normalization. Derivatives of \(U_i\) are bounded by the cutoff. Differentiating its pair mean in the exterior gives a derivative of the integrand and a covariance with a bounded-incidence score of modulus \(C\beta\). The conditional standard deviation just proved is \(C/b\), so the covariance costs a constant. Each derivative is in a fixed neighborhood. This proves the last bound including the normalization.

**A polynomial conditional Poincaré bound.** For later use the law (209) has
\[
    E_{\rm pair}|h-E_{\rm pair}h|^2
           \le C b^C E_{\rm pair}(|\partial_X h|^2+
                                      |\partial_{V_0}h|^2).
 \tag{212}
\]
Here is an elementary proof to avoid an exponential price in \(\beta\). The marginal density of \(V_0\) is, up to normalization, within factors \(C b^{3/2}\) in either direction of \(e^{\beta f}\) by the bounds on \(z(t)\) of §48.1. All upper level sets of \(f\) are path connected. In fact on projection onto a two-plane containing \(u,v\), the function becomes
\(\sqrt{1+|u|^2+2u\cdot z}+v\cdot z\) on the closed disk. It is concave. A line segment in its upper level set lifts to the three-sphere by filling the remaining two coordinates with \(\sqrt{1-|z|^2}\) times a fixed unit vector. At each endpoint the fiber is a circle or a singleton, so the prescribed endpoints can be joined to this lift within their fibers. Also \(f\) is 6-Lipschitz on the sphere by its original expression.

For detail, take a maximal separated net with spacing \(r_0=c_0/b\) on the sphere and include a maximizer as the first point. It has at most \(C r_0^{-3}\) points by disjoint caps. Use balls of radius \(2r_0\) and their Haar means. Within radius \(10r_0\) of a center the density relative to Haar is comparable to its center value within \(C b^C\). On such balls the Haar variance integral is bounded by \(C r_0^2\) times the gradient square integral: use normal coordinates with bounded metric and Jacobian, integrate the squared difference on line segments in the Euclidean ball, and for the segment parameter up to \(1/2\) change the first endpoint to the interpolated point with inverse Jacobian at most 8, exchanging endpoints for the other half. This proves the needed local inequality including the factor of ball volume for normalized means.

From each net center follow a path in its upper level set to the maximizer. Sampling the path in increments at most \(r_0\) and rounding to the net gives a chain with steps at most \(3r_0\); erase loops so its length is at most the net size. Every chain density is bounded below by the starting center density divided by \(C b^C\). The squared difference of successive ball means is at most \(C r_0^{-3}r_0^2\) times the Haar gradient integral on a ball of radius \(10r_0\) containing both, by the local inequality about the larger ball mean. Multiply by the original ball probability, which is at most \(C b^C r_0^3\) times the original center density. Thus the cost of each difference is bounded by \(C b^C\) times the full marginal gradient energy. Telescoping with Cauchy–Schwarz and summing over all starting balls adds only powers of \(b\). The within-ball differences have the same bound. This proves the marginal Poincaré estimate by comparison to the one common mean at the maximizer's ball.

Finally condition first on \(V_0\). The conditional variance on \(X\) is bounded by (181); the derivative of the \(X\) mean in \(V_0\) is the average of the derivative plus a covariance of cost at most \(C\beta\) times the conditional standard deviation. Apply the marginal estimate and variance decomposition. This proves (212).


### 51. What the full sum has to pay if it avoids those same visits

For each list choose the separated positions of §47 and as companion to each link choose its parallel neighbor displaced one step in direction 2. Call a collection of all these pairs for the \(m\) lists a placement. They have disjoint links and no face in common between distinct pairs. Each placement can use a different time slice. Let
\(L_0=\sum_j 1/K_j=b^2\Lambda\). Take \(J\) deterministic placements with pair-link sets disjoint across placements. They can share exterior links, and arbitrary interactions between placements are allowed. In (205) take the same split, varying only these placements. Write \(B_{1,r}\) for the measured return at placement \(r\).

**PROVED.** There is an absolute \(C_*>1\) such that, with
\[
              H_0=C_* b^{C_*}e^{C_*\Lambda},\qquad
                     J=\lceil H_0\rceil ,
\]
one has
\[
 \boxed{\qquad {1\over J}\sum_{r=1}^J B_{1,r}\ \ge\
                     H_0^{-1}I-(1-R).
                   \qquad}                                      \tag{213}
\]
One may increase \(C_*\). The assertion holds for larger numbers of disjoint placements too. It does not say that any one placement achieves the lower bound on every input. The box must fit the indicated placements. At fixed finite lists and fixed coupling the size requirement is fixed, independent of the length of the return expansion. The upper estimate (206) and lower estimate (213) concern the **same energy projection**. The exponent in \(\Lambda\) is bounded above and below in order, without identifying either exponential constant.

#### 51.1 Making admissible tests

For placement \(r\) let \(E_r\) condition on its exterior, integrating the selected links and their companions. Conditional on that exterior, pairs have the independent laws (209). Define
\[
                 Z_r=\prod_j\left({1\over K_j}
                           \sum_{i\in C_j} Z_i\right)
\]
using the pair insertions of (211). Thus \(Z_r\) satisfies (189) since even the coefficients of each \(Z_i\) involve no other selected link. The following are **pointwise conditional** bounds:
\[
 E_r Z_r=1,\qquad E_r Z_r^2\le e^{C\Lambda},\qquad
              E_r |\partial Z_r|^2\le C L_0 e^{C\Lambda}.
 \tag{214}
\]
Indeed each independent list average has variance \(\le C/(b^2 K_j)\). For a derivative hitting the \(i\)-term in its list, the factor is \(1/K_j\) times a bounded derivative, times the product of the other list averages. Only boundedly many \(i\)'s can occur at one derivative index. Square using that incidence bound before using the conditional second moments on the remaining lists. Summing costs \(\sum_i K_{j(i)}^{-2}=L_0\). In particular the same construction gives \(E_r|Z_r-1|^2\le e^{C\Lambda}-1\) without an exceptional exterior. These tests may use links on adjacent slices, as is permitted inside the inverse.

For an array \(y\) of coefficients in the frame, the product laws and (212) give
\[
 \begin{split}
 \|y-E_r y\|^2
   &\le C b^C\sum_{i\text{ in pairs of }r}\|\partial_i y\|^2,\\
 \|\partial E_r y\|^2 &\le C b^C\|\partial y\|^2 .
 \end{split}                                                     \tag{215}
\]
For the first bound decompose into the orthogonal subsets of centered pair coordinates. Summing their individual missed squared norms counts each nonempty subset at least once. For the second, derivatives on integrated links vanish. An exterior derivative gives its conditional average on \(y\) plus covariances with scores from a bounded number of pairs. For each such pair subtract from \(y\) its mean in that pair, use conditional Cauchy–Schwarz with the \(C\beta\) bound on the score, then use (212). Each pair is touched by only a bounded number of exterior variables. This proves (215) without multiplying by the number of pairs.

#### 51.2 Testing the actual right side

Take any unit input \(w\) in the \(X\) space. Put
\[
       x=D_X^{-1/2}w,\quad y=D_Y^{-1/2}T w,\qquad
       g=D_Y y=-K_{YX}x .
\]
Then \(\langle g,y\rangle=\|Tw\|^2\), and
\[
          \|x\|+\|y\|+\|g\|+
             \|\partial x\|+\|\partial y\|+\|\partial g\|
                                                  \le C b^C .
 \tag{216}
\]
The diagonal energies of \(x,y\) are at most one, so (1) and (5) give the bounds on them. Differentiate the bounded-incidence mixed matrix for \(g\); both its multiplier and the derivative array on its local arguments have norms at most \(C\beta\) by bounded incidence. This proves (216). There is no regularity hypothesis on the input. All estimates can first be taken on smooth data and extended in the indicated norms.

Use \(a_r=Z_r E_r y\). It is a valid \(Y\)-test in the measured subspace. By (214)–(216), the product rule, and the upper form bound from (1),
\[
        \|a_r\|+\|D_Y^{1/2}a_r\|\le H_1,\qquad
                         H_1=C b^C e^{C\Lambda}.                \tag{217}
\]
For example \(\|Z_r\,\partial E_r y\|^2\le e^{C\Lambda}\|\partial E_r y\|^2\), since the differentiated conditional mean is an exterior function. The factor \(1+L_0\) in the squared bound is absorbed by \(C b^C e^{C\Lambda}\). No derivative of \(w\) is taken here.

Since \(E_r a_r=E_r y\),
\[
     |\langle g,a_r-y\rangle|
        =|\langle g-E_r g,a_r-y\rangle|
        \le C H_1 \|g-E_r g\| ,
\]
enlarging \(H_1\) as needed. By the **disjointness across placements** and (215)–(216), the average of the right side is at most \(H_2/\sqrt J\) with \(H_2=C b^C e^{C\Lambda}\). On the other hand
\[
        |\langle g,a_r\rangle|
        =|\langle P_r T w,D_Y^{1/2}a_r\rangle|
        \le H_1\sqrt{\langle w,B_{1,r} w\rangle}.
\]
Thus
\[
      \langle w,Rw\rangle
        \le H_2/\sqrt J+
               H_1\sqrt{J^{-1}\sum_r\langle w,B_{1,r}w\rangle}.
 \tag{218}
\]
Take \(H_0\ge\max(16H_2^2,16H_1^2,2)\) by the absolute choice in (213). When \(\langle w,Rw\rangle\ge1/2\) the average is at least \(1/(16H_1^2)\); otherwise the right side of (213) is nonpositive on \(w\). This proves (213). In particular this does not extract a lower bound on a long correlation from a variational upper estimate.

### 52. A two-sided frequency bound on one signed expansion

**PROVED.** Cycle through the \(J\) placements of (213) in fixed order, starting afresh after each cycle. Use exactly the coefficients \(a_{l,j}\) of §49.2. No choices need be redrawn or averaged in this expansion. For some absolute \(C_2\) take
\[
                p=(C_2 b^{C_2})^{-1} e^{-C_2\Lambda}.
\]
Then
\[
  |a_{l,j}|\le C e^{-p l}\quad (0\le j\le p l),\qquad
  \sum_{l\ge k}\ \sum_{j\le p l}|a_{l,j}|
                         \le C p^{-2} e^{-p k/2}.
 \tag{219}
\]
Use also (208) when \(\Lambda\ge A(1+\log b)\). Consequently for \(k\) large the part of the **full covariance** at \(l\ge k\) outside
\[
                    p l < j < e^{-c\Lambda/2} l                 \tag{220}
\]
has exponentially small absolute grouped sum in \(k\), for fixed parameters. The two constants in the exponents need not agree. For fixed \(\beta\) this determines the order of the log of the necessary fraction as \(-\Theta_\beta(\Lambda)\) when \(\Lambda\) increases and the placements fit. This is a statement of necessity for a surviving signed amplitude. We do not assert that such an amplitude is nonzero. At unit coupling one can use widths and heights growing with the box, for instance width one and \(m\) a sufficiently small constant times the log of the time period. Using different time slices supplies the required \(J\) placements. The powers of \(b\) in the lower bound are explicit in type, not optimized.

**Proof.** For \(|z|=1/2\), write \(C_r=B_{0,r}+z B_{1,r}\). For any input \(v\),
\[
 \begin{split}
 d_r(v)&=\|v\|^2-\|C_r v\|^2
       \ge\langle v,(1-R+\tfrac34 B_{1,r})v\rangle,\\
                 \|v-C_r v\|^2&\le 8 d_r(v) .
 \end{split}                                                     \tag{221}
\]
Indeed stack the two square roots into a contraction, multiply the second component by \(z\), then apply the adjoint contraction. For the second bound use \(v-C_r v=(1-R)v+(1-z)B_{1,r}v\), the squared norms of positive contractions bounded by their forms, and \(|1-z|\le3/2\).

Track a unit \(v_0\) through one cycle in order of application, writing \(v_r=C_r v_{r-1}\) after numbering in that order. Put \(D_*=\sum_r d_r(v_{r-1})=1-\|v_J\|^2\). Then \(\|v_{r-1}-v_0\|^2\le8J D_*\) by Cauchy–Schwarz. For \(A_r=1-R+\tfrac34 B_{1,r}\), we have \(0\le A_r\le1\). By (213) its sum is at least \(3J/(4H_0)\) times the identity. Compare the norms of \(A_r^{1/2}\) on the two inputs. This gives
\[
        {3J\over4 H_0}\le\sum_r\langle v_0,A_r v_0\rangle
                          \le 2D_*+16J^2D_* .
\]
In particular the operator norm for one cycle is at most \(e^{-c/(H_0 J)}\). This proof permits reverse order and any cyclic shift, including where the product is read from the right. In \(l\) positions there are \(\lfloor l/J\rfloor\) full blocks and the rest are contractions. The bound on the circle is \(C e^{-c l/(H_0 J^2)}\). Cauchy's formula costs \(2^j\); take \(C_2\) large enough to absorb it for \(j\le p l\), using \(J=\lceil H_0\rceil\). Sum over at most \(l+1\) counts per length, keeping half the rate for the tail. This proves (219).

**A second check on the time ordering.** If instead one averages the placements independently at every position, the one-step operator on the half-radius circle is bounded by the norm at \(1/2\), at most \(1-1/(2H_0)\) by (213). This gives a better exponent in that different expansion. It cannot justify (219) for a prescribed cycle. The drift estimate in (221) is what allows the deterministic schedule.

**Meaning for the neutral signal.** No truncation acts on ordinary solves other than the complementary projection paired with the measured one, and both are always added back. The upper price forces repeated transmission to avoid excessive use of adjoint transport through the sections. The lower price forces some such use despite the freedom of the remaining rows. The same measured spaces also contain local products that approximate scalars as in (214). A visit to the space need not transmit color between the ends of a path. The construction therefore gives no reason that the frequency interval (220) itself should cost anything.


### 53. Separating what vanishes on averaging from what can leave a scalar

**PROVED.** One can say more about the unpaid interval (220). Almost all of the necessary visits, in the counted sense below, can be forced into the part on which conditional integration is injective. Visits to the kernel of that integration can be made an arbitrarily small fraction, still charging exceptional counts exponentially in return length, for a deterministic cycle of sufficiently many placements. The two counts are kept simultaneously. This separates two different contributions of the *same* velocity on the same section.

For placement \(r\), let \(E_r^0\) average the **selected links alone**, with their companions and all other variables fixed. Set
\[
 \mathcal C_r^0=\{a\in\mathcal C_r:E_r^0 a=0\},\qquad
 P_r^0=\operatorname{proj}_{D_Y^{1/2}\mathcal C_r^0},\qquad
 Q_r=T^*P_r^0 T,\qquad A_r=T^*(P_r-P_r^0)T .
 \tag{222}
\]
Here the letter \(A_r\) is local to §§53–54. These are positive operators and \(B_{0,r}+A_r+Q_r=R\). In the form domain the kernel is closed. The orthogonal complement inside \(\mathcal C_r\), in the \(D_Y\) metric, consists exactly of the least-energy representatives of attainable conditional means. Indeed every other representative differs by a vector in the kernel and orthogonality minimizes the squared energy. Thus (222) is a split of the variational inverse according to the *actual conditional mean in the field*. It does not identify the least-energy representative with a constant.

The following estimate holds over any number of placements with disjoint selected links:
\[
                            \sum_r Q_r\le C b^C I .              \tag{223}
\]
To prove it, use \(g=D_Y y\) from (216) on a common unit input \(w\). The squared norm of \(P_r^0 T w\) is the supremum of \(|\langle g,a\rangle|^2\) over \(a\in\mathcal C_r^0\) of energy at most one. This is at most \(C b\|g-E_r^0 g\|^2\) by (5). The selected links are conditionally independent by the spacing in §51. The latter squared norm is bounded by \(C\sum_{i\text{ selected at }r}\|\partial_i g\|^2\) by (181) and the product decomposition. Sum **after taking the individual suprema** and use (216). This proof gives (223) for an entire common input, but repeated factors act on changing inputs; a separate argument for this issue is needed.

**Joint statement.** Fix parameters as in (206), increasing the threshold by an absolute factor so \(\|A_r+Q_r\|\le1/2\). There is an integer
\[
                 M_0=\lceil C b^C e^{C\Lambda}\rceil
\]
and \(p_0=c b^{-C} e^{-C\Lambda}\) independent of the number of placements \(J\). For every \(J\ge M_0\) that fits, cycle through \(J\) disjoint placements. For
\[
 d_{l,a,q}=[z^a u^q]\left\langle s_F,
      \prod_{r=1}^l(B_{0,r}+z A_r+u Q_r)s_G\right\rangle ,
\]
there are positive constants \(C',c'\) depending only on \(b,\Lambda,J\) such that
\[
 \boxed{\quad
 \sum_{l\ge k}\;\sum_{\substack{a,q\ge0,\ a+q\le l\\
            a\le p_0 l\ \mathrm{or}\ a+q\ge e^{-c\Lambda/2}l\
                         \mathrm{or}\ q\ge C b^C l/J}}
      |d_{l,a,q}|\le C'e^{-c' k}.
 \quad}                                                         \tag{224}
\]
The constant in the upper frequency can be adjusted by reducing \(c\). The lower constant \(p_0\) and \(M_0\) are chosen below. No projection is made on the source or receiving mark besides the group support already used in §49. In particular take \(J\) so large that \(C b^C/J\le\epsilon p_0\) for any prescribed \(\epsilon>0\). Outside the exceptional sum, \(q/a\le\epsilon\) at all positive lengths. The cost for enforcing this small ratio deteriorates as \(\epsilon\) decreases. The statement concerns grouped amplitudes, not positive frequencies of individual paths.

#### 53.1 Controlling phases and changes of input

On one step write \(B=B_{0,r},\,A=A_r,\,Q=Q_r\), \(V_0 v=(B^{1/2}v,A^{1/2}v,Q^{1/2}v)\). This is a contraction. For \(F_0=\operatorname{diag}(1,z,u)V_0 v\) let \(v'=V_0^*F_0\) and
\[
 L_*=\langle v,(1-R)v\rangle+\|(1-V_0V_0^*)^{1/2}F_0\|^2 .
\]
The following relations are exact or uniform for arbitrary complex \(z,u\):
\[
 \begin{split}
 \|v'\|^2&=\|v\|^2-L_*+(|z|^2-1)\langle v,Av\rangle
                              +(|u|^2-1)\langle v,Qv\rangle ,\\
                     \|v'-v\|^2&\le C_0 L_* .
 \end{split}                                                     \tag{225}
\]
For the second, \(e=F_0-V_0 v\) has zero first component. Thus \(\|V_0^*e\|^2\le\|A+Q\|\|e\|^2\le\|e\|^2/2\). Also \(\|(1-V_0V_0^*)^{1/2} V_0 v\|^2=\langle v,(R-R^2)v\rangle\le\langle v,(1-R)v\rangle\). Apply the triangle inequality to \((1-V_0V_0^*)^{1/2}e\) and use \(v'-v=V_0^*e-(1-R)v\). For example \(C_0=12\) suffices. In particular the summation over the second label does not have to be performed before estimating the first.

#### 53.2 The three tails

For \(a+q\) large, use \(|z|=|u|=z_0\) and the three stacked square roots in the proof of (208). The same cost holds for each coefficient at fixed \(a,q\) since the majorant at the common radius depends only on \(A+Q=B_1\).

For \(a\) small use \(|z|=1/2,\ |u|=1\). Every block of \(M_0\) consecutive placements is disjoint, in either application order. By (218) and (223), taking \(M_0\) large enough of the indicated form,
\[
       M_0^{-1}\sum_{\rm block} (1-R+\tfrac34 A_r)
                                      \ \ge\ c H_0^{-1} I .
\]
Indeed (213) applies to the block, and the norm of the subtracted average is at most \(Cb^C/M_0\), made less than \(1/(2H_0)\). Now the squared loss in (225) dominates the step form on this line and controls the motion by (225). The argument of (221) with \(M_0\) steps bounds the norm by \(e^{-c/(H_0 M_0)}\) per block, irrespective of \(J\ge M_0\). Cauchy's formula eats \(2^a\), so choose \(p_0\le c'/(H_0 M_0^2)\) of the stated form. This gives an exponential upper bound in \(l\) for the stated small counts.

For \(q\) large use \(|z|=1,\ |u|=1+\epsilon_0\), with \(\epsilon_0=c_0/J^2\) and \(c_0>0\) a small absolute constant. Track a whole block of \(J\) steps on a unit input \(v_0\), writing \(L_{\rm tot}\) for the sum of the nonnegative \(L_*\)'s. Since \(\|Q_r\|\le1\), (223) and the motion bound in (225) imply
\[
       \sum_{r=1}^J\langle v_{r-1},Q_r v_{r-1}\rangle
             \le 2 C b^C+2 C_0 J^2 L_{\rm tot}.
\]
Indeed replace \(v_{r-1}\) by \(v_0+(v_{r-1}-v_0)\) and bound the squared displacement by \(C_0 J L_{\rm tot}\). Summing the exact norm identity in (225) now gives
\[
              \|v_J\|^2\le1-\tfrac12 L_{\rm tot}
                                        + C\epsilon_0 b^C
\]
by \(6C_0 J^2\epsilon_0\le1/2\). Hence the product norm for \(l\) steps is at most
\(C\exp(C\epsilon_0 b^C l/J)\), since a remaining partial block costs at most \((1+\epsilon_0)^J\). Cauchy's formula costs a factor \((1+\epsilon_0)^{-q}\), yielding exponential decay in \(l\) for \(q\ge C' b^C l/J\) with \(C'\) sufficiently large. Finally there are at most \((l+1)^2\) coefficient pairs. Summing the three bounds proves (224).

**Scope.** This works by controlling genuine variations of the response across the placements. If instead one simply required a leg on each section syntactically, (200) would permit an exterior scalar in arbitrarily good disguise. The distinction in (224) is defined by conditional integration on the given law. A representative with nonzero conditional mean may still encode spatial transport in that mean. A small fraction \(q/a\) gives no bound on the lifetime of such transport.


### 54. Charging the actual time evolution after an arbitrary delay

**PROVED.** There is a version on the physical transfer itself. In particular its cost on the measured part survives normalization by an arbitrarily delayed pair of the **original** reading. It uses one fixed spatial region. There is no scan across different time placements within a single field-space inverse. A step in this statement is two lattice time units. It is a different expansion from §§49–53.

Take an arbitrary finite periodic spatial box with periods at least eight, and infinite time in the vacuum state of the ordinary isotropic SU(2) Wilson transfer at \(\beta\ge1\). Work on gauge-invariant functions of a slice with its vacuum probability, and write \(T_0\) for the corresponding positive Markov time step. Place the paired candidates of §48 once in this spatial geometry. For each choice \(\xi\) of one in each pair, let \(\Pi_\xi\) be projection onto the entire scalar space (189) on this **slice** in its own probability. Exterior coefficients use only the rest of the slice. The conditional Gram matrices exist by the continuous strictly positive vacuum density and fixed finite-dimensional polynomial bases. The projection commutes with gauge transformations by invariance of the space and law. Set
\[
     \overline\Pi=\mathbb E_\xi\Pi_\xi,\quad
      R_0=T_0^2,\qquad D_1=T_0\overline\Pi T_0,\qquad D_0=R_0-D_1 .
\]
The average is over the finite list of choices with independent fair coins. It defines a fixed positive operator. No change is made to the vacuum state or to the dynamics. For \(L_0=\sum_j1/K_j\), \(\Lambda=L_0/b^2\), and \(n_0=10\sum_j K_j\), the estimate with the conditional comparison cost included is
\[
 \boxed{\qquad
     c e^{-C_\beta L_0} I-C e^{C\beta n_0}(1-R_0)
             \ \le\ D_1\ \le\ e^{-c\Lambda} I,\qquad
                  0\le D_1\le R_0 .
       \qquad}                                                  \tag{226}
\]
The lower exponential constant here is only asserted at fixed coupling. The upper bound holds separately for each choice of candidates. In contrast with (213), even if there is room for only one set of candidates, this bounds the action on every near-unit physical mode.

#### 54.1 Transfer and conditioning

Here are the required transfer facts. With normalized spatial Haar reference, put
\(a(W)=\exp((\beta/2)\sum_{p\ {\rm spatial}} h_p(W))\).
The symmetric kernel
\[
    \mathcal T(W,V)=a(W)a(V)\int
                  \exp\Big(\beta\sum_e W_e\cdot(gV)_e\Big)\,dg
\]
uses one group variable at each site, with \((gV)_{xy}=g_x V_{xy}g_y^{-1}\). The ordered plaquette product gives precisely this dot product by taking the real part. Integration of the time links gives the displayed kernel, so its cyclic product gives the periodic integral. The middle operation is the product convolution followed by the commuting gauge projection. Its strict positivity as a quadratic form on the invariant subspace follows from the strictly positive coefficients of the tensor powers of each dot product: a null vector would be orthogonal to every polynomial in all matrix coordinates, which are dense. The full operator is compact with strictly positive continuous kernel. A top real eigenvector can be taken nonnegative by the absolute-value inequality in its Rayleigh quotient. It must be strictly positive everywhere by the kernel equation. A second orthogonal top eigenvector would change sign, contradicting strict improvement under absolute value. Write \(\psi\) for the positive unit eigenvector and \(\lambda\) for its eigenvalue. The slice law is \(\psi^2 dW\), and \(T_0 F=\mathcal T(\psi F)/(\lambda\psi)\). It is a positive self-adjoint Markov contraction and injective on the invariant subspace. The joint law is the stationary Markov chain on slices with the intervening time links restored conditionally by the same group integral. It is the infinite-time periodic limit since \((\mathcal T/\lambda)^n\) tends to the ground projection in trace norm by the square summability of eigenvalues. In particular the full local Wilson conditionals hold, by canceling all factors outside the touching faces or passing the continuous conditional integral identity to the limit.

For any \(f\) in a chosen spatial subspace (189), (192) bounds the squared norm of its conditional expectation given the full complement of its sections by \(e^{-c\Lambda}\|f\|^2\). One can also see this directly from the list angle bound preceding (192), with all exterior links held fixed. That complement includes the next time slice. Thus \(\|T_0 f\|^2\le e^{-c\Lambda}\|f\|^2\), proving the upper bound on \(D_1\) by adjunction.

#### 54.2 A uniform lower test, including unknown time neighbors

For each candidate link use a spatial block containing that link and its four opposite parallel neighbors in its spatial plaquettes. Let \(\mathcal E_0\) be the full exterior of the union of these blocks, including all off-slice variables. Distinct blocks have no common face by spacing and the heights. Given \(\mathcal E_0\) they are independent. Use \(X_i'\) in (202). At fixed \(\beta\) its conditional mean given \(\mathcal E_0\) is at least some \(d_\beta>0\) for **every** exterior. Indeed the full conditional on a block is bounded below by \(e^{-C\beta}\) relative to Haar on its five links, since only boundedly many faces touch the block. Thus the four spatial staples have probability at least \(c e^{-C\beta}\) of pointing into the same small cap, by varying the four parallel neighbors. Given those neighbors the mean of \(X_i'\) is nonnegative and is at least an absolute constant on this event by §48.2. This proves the assertion without any alignment assumption on temporal staples.

For one height let \(a,d\) again denote the averages of \(X_i'\) over selected and unselected members. If \(K_j\) is above a fixed threshold depending on \(\beta\), use \(Z_j=a/\max(d,d_\beta/4)\), with **no flag**. Under the joint law of the coins and the conditional field, given \(\mathcal E_0\),
\[
       \mathbb E Z_j\ge1-C_\beta/K_j,\qquad
       \mathbb E Z_j^2\le1+C_\beta/K_j .
\]
To verify these estimates, the mean of \(u=(a+d)/2\) is at least \(d_\beta\), and its variance is at most \(1/(2K_j)\) by the independent blocks. Hence \(u<d_\beta/2\) costs \(C_\beta/K_j\). At fixed field the symmetric \(v=(a-d)/2\) has second moment at most \(1/K_j\). On the remaining event the expansions and truncated symmetry in §48.3 give the two bounds, including the cost when \(|v|>d_\beta/4\). Choose the threshold so the first lower bound is at least \(1/2\). For smaller \(K_j\) take simply \(Z_j=a\), which has conditional mean at least \(d_\beta\) and modulus at most one. With enlarged constants this yields for the product \(Z_\xi=\prod_j Z_j\),
\[
 \mathbb E_{\xi,\mathrm{field}}[Z_\xi\mid\mathcal E_0]
           \ge e^{-C_\beta L_0},\qquad
 \mathbb E_{\xi,\mathrm{field}}[Z_\xi^2\mid\mathcal E_0]
           \le e^{C_\beta L_0}.
 \tag{227}
\]
Here the conditional products use blocks from different heights and different coins. For each choice separately, \(Z_\xi\) is a function only of spatial links and belongs to the selected span. Its coefficients involve the unselected members and transverse links. They do not depend on the selected variables.

Let \(P_0\) condition on the **spatial** exterior of all these blocks in the slice law. For any \(G=P_0 G\), the test \(G Z_\xi\) is admissible in \(\Pi_\xi\). From (227),
\[
 e^{-C_\beta L_0}\|G\|^2
 \le\mathbb E_\xi\langle G,G Z_\xi\rangle
 \le\langle G,\overline\Pi G\rangle^{1/2}
                                 e^{C_\beta L_0/2}\|G\|.
 \tag{228}
\]
There is no supremum norm of \(G\). For a general invariant slice input \(F\), the distance to \(P_0\) is not controlled by taking a conditioned expectation on a *larger* exterior in the wrong direction. The following argument handles that issue.

**FAILED shortcut.** A small \(\|F(\text{slice }0)-F(\text{slice }1)\|\) controls the error on the full spacetime exterior, but does not immediately control \(\|F-P_0 F\|\). The coefficients of (189) cannot use the off-slice variables. A comparison between the two conditional problems is required.


#### 54.3 Paying the finite comparison and changing the observation spacing

**PROVED.** The cost in the corrected (226) can be paid in the coefficient of \(1-R_0\) or in the physical time between measurements. Given \(\mathcal E_0\), the joint law of the \(n_0\) spatial block links has density between \(e^{-C\beta n_0}\) and \(e^{C\beta n_0}\) relative to their Haar product, by bounded oscillation of the touching faces. The same holds given only their spatial exterior by mixing. Thus taking the minimum over centering constants in each conditional space, for any spatial \(h\),
\[
 \|(1-P_0)h\|^2
   \le e^{C\beta n_0}\mathbb E\operatorname{Var}(h\mid\mathcal E_0)
   \le e^{C\beta n_0}\langle h,(1-T_0^2)h\rangle .                \tag{229}
\]
For the first inequality compare both conditional variances to the same Haar variance at fixed spatial exterior, then integrate. The second uses the presence of the entire next slice in \(\mathcal E_0\). This is where a comparison uniform over arbitrary list sizes was lost. In particular bounded oscillation of one link does not justify replacing the exponential by a universal constant.

Let \(s\ge1\) be integral, \(R_s=T_0^{2s}\), and \(D_{1,s}=T_0^s\overline\Pi T_0^s\), \(D_{0,s}=R_s-D_{1,s}\). Here \(R_s\) at \(s=1\) denotes the \(R_0\) of (226). From (228) on \(G=P_0h\), the triangle inequality for \(\overline\Pi^{1/2}\) and \((x+y)^2\le2x^2+2y^2\), one has
\[
    \langle h,\overline\Pi h\rangle
        \ge \tfrac12 e^{-C_\beta L_0}\|h\|^2-2\|(1-P_0)h\|^2 .
\]
Use \(h=T_0^s F\) and \(x^s(1-x)\le(1-x^s)/s\) for \(0\le x\le1\) by summing the geometric progression. With \(M=e^{C\beta n_0}\) this proves
\[
    p_* I-(p_*+2M/s)(1-R_s)\le D_{1,s}\le e^{-c\Lambda}I,
             \qquad p_*=\tfrac12 e^{-C_\beta L_0}.
 \tag{230}
\]
This gives (226) with its stated cost. For \(s\ge M\) the coefficient on the deficit is at most three. The spacing can be very large but is fixed independently of the box for fixed \(\beta\) and sections. No estimate on the physical scaling of this spacing is intended.

#### 54.4 Counts with the original delayed normalization

**PROVED.** For any nonzero real centered invariant slice reading \(F\) and integer \(d\ge0\) put \(F_d=T_0^d F/\|T_0^d F\|\). Strict positivity of the transfer on the invariant space makes this well defined. At every \(l\),
\[
 \begin{split}
   h_{l,j}&=[z^j]\langle F_d,(D_{0,s}+zD_{1,s})^l F_d\rangle,\\
   \sum_j h_{l,j}
     &=\frac{\langle F,T_0^{2d+2sl}F\rangle}
              {\langle F,T_0^{2d}F\rangle}.
 \end{split}                                                     \tag{231}
\]
This identity uses the full physical pair, including the original exterior intervals of length \(d\) before and after the observations. The expansion may run through the vacuum internally since the individual pieces need not fix centered functions. Their sum restores the centered correlation. No positivity of the individual coefficients is assumed.

Write \(\delta=e^{-c\Lambda}\), \(\eta=\min(1/2,1/(2p_*+4M/s))\). At radius \(1-\eta\) the real operator is \(R_s-\eta D_{1,s}\), positive and bounded by \(1-\eta p_*\) from (230). At radius 2 it is bounded by \(1+\delta\). The stacked square roots give the same norm bounds on the respective circles. Thus
\[
 \begin{array}{ll}
 |h_{l,j}|\le e^{-\eta p_* l/2} & (j\le p_*l/4),\\
 |h_{l,j}|\le e^{\delta l}\,2^{-j} & (\text{every }j),\\
 |h_{l,l}|\le \delta^l.&
 \end{array}                                                     \tag{232}
\]
Use \(-\log(1-\eta)\le2\eta\). For \(j\ge4\delta l\) the second bound costs at most \(e^{-c'j}\). The high-count bound works for fixed individual coin choices even if they vary between visits. It applies in particular at **unit time on either side of each observation** (\(s=1\)), with no exponential block cost. These are losses on the same subparts of the delayed physical pair for all \(d\), even if its denominator is very small. There is no upper estimate below one here on the entire ratio (231) for large \(l\) uniformly in \(d\).

**PROVED, free check after delay.** In the free law of §46 take the time period to infinity at fixed spatial box and keep the nonzero spatial frequencies. They form a stationary Gaussian Markov process: the time column is \(e^{-u|j|}/(2\beta\sinh u)\) by the same difference equation and has the Gaussian one-step regression \(e^{-u}\). Zero spatial modes can be omitted because the readings are curls and these modes decouple. The free measured space contains every function of the two transverse polarizations 2 and 3 alone for direction-1 lists. The entire evolution of (194) stays in that space. Hence only \(j=l\) contributes in (231). For \(2d+2sl\le C_3 N\) its value stays above a positive constant depending only on \(C_3\) and the windows. Indeed use the fixed nonzero Fourier modes for the two diagonal entries in §46 at the later delay, and its upper bounds at the earlier one, with the new infinite-time column. This works for one and three colors with precisely the same arbitrary choice of lists. For example \(s=1,\ d=l=N\) gives a fixed positive delayed fraction on the free laws and a Wilson bound \(e^{-c\Lambda N}\) on that part. Keeping the part in which **all** observations register has a price per physical step, even with fixed sections as \(N\) grows. Neither the width of a smearing window nor the earlier normalization enters this last upper bound.


### 55. A price per visit even with unrestricted gaps in physical time

**PROVED.** On the physical transfer the part with zero conditional mean has a stronger bound than (224). The geometric price holds down to **one visit in an arbitrarily long interval**. There is also a summable bound with reciprocal time weight. The same pointwise result holds if the measurement settings are changed deterministically from one observation to the next. Constants in this estimate depend on the number of links erased. They do not depend on the delay or the box.

For one choice \(\xi\), in the *spatial slice law* let \(\Pi_\xi^0\) be projection onto (189) intersected with the kernel of expectation given the rest of the slice outside the selected links. It is a closed subspace. The difference \(\Pi_\xi-\Pi_\xi^0\) is projection onto the span with exterior coefficients of the single scalar \(Z_\xi^*=\Pi_\xi1\). Indeed on each exterior fiber the mean functional on the finite span is represented by that projection of 1. The complement of its kernel is precisely its line, taken to be zero where the functional vanishes. Take the closed span for possibly unbounded coefficients. This is a conditional mean with **all time neighbors integrated out**.

Work on the centered invariant space and compress all intermediate multipliers there by \(P_c=1-1\otimes1\). This can also be done in (231)–(232) without changing the inequalities or the sum at \(z=1\): compression preserves the operator bounds and \(T_0\) preserves centered functions. It removes any need for a vacuum contribution in the measured processes. With a common spacing \(s\), define
\[
 \begin{split}
 B &=P_c T_0^s\,\mathbb E_\xi\Pi_\xi^0\,T_0^s P_c ,\\
 A &=P_c T_0^s\,\mathbb E_\xi(\Pi_\xi-\Pi_\xi^0)\,T_0^s P_c ,\\
 O &=R_s-A-B,\qquad U=O+A .
 \end{split}
\]
One may also take a fixed choice throughout in place of the average. The three summands are positive. For \(n=\sum_j K_j\) and an absolute \(C\) put \(H_*=e^{C\beta n}/s\). We have
\[
                    \boxed{ B\le H_* (1-R_s) . }                \tag{233}
\]
To see this, the squared projection onto the kernel is at most the mean conditional variance on the \(n\) selected links alone. Apply the comparison of (229) on just these links, with \(h=T_0^s F\), and the geometric progression bound after (229). This proves (233) without the factor ten in the number of links used in the lower test. More generally the proof works if one requires zero conditional mean on just \(n'\) designated links, with \(n'\) in the exponential. The case of one local subtraction has a constant independent of the size of the section.

Let \(r=1+1/(2H_*)\). For any centered unit inputs \(h,g\), including the normalized delayed vectors of §54.4,
\[
 \begin{split}
 \left|[z^a u^q]\langle h,(O+zA+u B)^l g\rangle\right|&\le r^{-q},\\
 \left|[u^q]\langle h,(U+u B)^l g\rangle\right|&\le r^{-q}.
 \end{split}                                                     \tag{234}
\]
Indeed \(R_s+(r-1)B\le1-\tfrac12(1-R_s)\le1\). Apply the stacked square roots on the two circles of radii \(1,r\). The same proof allows a different choice at every visit with the same bound on \(n\). The second line sums the other counts first. In contrast with (208), no frequency floor occurs. For \(s\ge e^{C\beta n}\) the base in the bound is at most \(2/3\). At \(s=1\) the price is still strict at fixed coupling and fixed sections.

**Sum on every time scale.** With fixed operators in (234), for each \(q\ge1\)
\[
   \boxed{\quad
       \sum_{l\ge1}\frac1l
           \left|[u^q]\langle h,(U+u B)^l g\rangle\right|
                 \le C r\sqrt{H_*}\ r^{-q} .
       \quad}                                                    \tag{235}
\]
In particular the sum of absolute amplitudes per dyadic time interval divided by its length is summable over all such intervals. To prove this put \(V_u=U+uB\), \(|u|=r\). Stacking the square roots of \(U,rB\), whose sum of operators \(U+rB\) is at most one, gives \(V_u^*V_u\le U+rB\). Thus
\[
 \sum_{j\ge0}\|B^{1/2} V_u^j g\|^2\le2H_*,
       \qquad
 \sum_{i\ge0}\|B^{1/2}U^i h\|^2\le1.
\]
For the first telescope the squared norm drop, using \(1-U-rB\ge(1-R_s)/2\ge B/(2H_*)\). For the second use \(1-U^2\ge1-U\ge B\). In
\(V_u^l-U^l=\sum_{i+j=l-1} U^i uB V_u^j\)
pair these two arrays and divide by \(l\). The matrix \(1/(i+j+1)\), \(i,j\ge0\), is bounded on square-summable sequences. Indeed with weights \(w_i=(i+1)^{-1/2}\), summing against \(w_j\) over \(j\le i\) and \(j>i\) gives at most \(C w_i\) by comparison with the integrals of \(x^{-1/2}\) and \(x^{-3/2}\), respectively. Weighted Cauchy–Schwarz in the double sum gives the assertion by symmetry. The resulting bound is \(C r\sqrt{H_*}\) uniformly on the circle. Apply the coefficient integral there and sum, first with any finite cutoff, to obtain (235). The reciprocal weight is part of the assertion.

**Summing ordinary intervals before counting.** There is also an unweighted statement in susceptibility units. At fixed spatial volume, \(R_s\) has norm below one on centered functions by compactness and simplicity of the top eigenvalue. From (233)
\[
   (1-U)^{-1/2} B (1-U)^{-1/2}
                         \le \frac{H_*}{1+H_*} I .               \tag{236}
\]
Indeed \(1-U=1-R_s+B\). Summing the ordinary intervals on both sides of every \(B\) gives the coefficient of \(u^q\) in \((1-U-uB)^{-1}\). For any centered \(h\) its diagonal pairing is nonnegative and at most
\[
       \left(\frac{H_*}{1+H_*}\right)^q
                    \langle h,(1-R_s)^{-1}h\rangle .
\]
This follows by expanding with the two outside factors \((1-U)^{-1/2}\), and \(1-U\ge1-R_s\). It gives a price independent of the size of the susceptibility. It does not bound that size.

**Where the comparison is strict.** The free measurements in §54.4 register at every step, in the scalar part of this last decomposition. The zero-mean part by itself is absent there. The distinction from light and three colors comes from the bound on **all** measured visits in (208), (232), including the scalar part. The gain in (233)–(236) is of another kind: the frequency floor is removed for a defined component of the interacting law. Applying (233) to the whole measured space would ignore the representative of its mean.


### 56. Inside the frequency interval the physical counts must follow the exterior field

**PROVED.** There is a quantitative constraint on the surviving part itself. On a given slice and placement \(\xi\), let \(E_\xi\) condition on the spatial complement of the selected links. Define the spatial scalar
\[
      \alpha_\xi=E_\xi(\Pi_\xi1)
                =E_\xi|\Pi_\xi1|^2,\qquad
               0\le\alpha_\xi\le\delta=e^{-c\Lambda}.
 \tag{237}
\]
This is the squared norm of the projection of the unit constant on the conditional span. It can vary with the exterior. The upper bound holds almost surely: for an element of that span first condition on the full spacetime exterior and use (192), then condition back on the spatial exterior with Cauchy–Schwarz. Equivalently test the resulting inequality on \(\Pi_\xi1\). The equality follows by conditional orthogonality. Since the projection acts on fibers, it commutes with multiplication by any bounded function of this exterior.

In the full delayed transfer expansion, in addition to counting measured visits, record the sum of the \(\alpha_\xi\)'s at *all* observations. The following makes this a discrete measurement with an error at most one in the sum. For a total of \(l\ge1\) observations, let \(m_\xi=\lfloor l\alpha_\xi\rfloor\). Define the polynomial step
\[
  \mathcal W(z,u)=P_c T_0^s\,\mathbb E_\xi
       \left[u^{m_\xi}\big(I-\Pi_\xi+z\Pi_\xi\big)\right]T_0^s P_c .
\]
The exponent is a multiplication operator, i.e. sum the powers of \(u\) times the projections on the level sets of \(m_\xi\), including power zero. One may omit both \(P_c\)'s throughout. Take
\[
        b_{l,j,v}=[z^j u^v]\langle h,\mathcal W(z,u)^l g\rangle
\]
on any two centered unit vectors, in particular those of (231). With or without averaging, one may change the placements at every step. Setting \(u=1\) restores the actual measured expansion, and setting both variables to one restores the original delayed pair. No conditional mean has been substituted for any propagation step. The quantity \(v/l\) measures the sum of the local squared projection norms with the stated rounding convention. Absolute values are taken after grouping by both integers.

With \(H_*=e^{C\beta n}/s\) as in §55, set \(D=|j-v/l|\). Then
\[
  \boxed{\qquad
     |b_{l,j,v}|\le C\exp\!\left[-{c\over1+H_*}
                   \min\!\left(D,\frac{D^2}{\delta l}\right)\right].
        \qquad}                                                 \tag{238}
\]
There are at most \((l+1)(l^2+1)\) pairs of integers. Thus any fixed nonzero discrepancy in *fraction* costs exponentially in the number of observations. For example at fixed parameters and any \(0<\epsilon<1/2\) the sum over \(D\ge l^{1/2+\epsilon}\) is at most \(C_\epsilon l^3\exp(-c' l^{2\epsilon})\). The reference in this result is on the same field and under the same product of transfers. It is not a constant probability obtained by averaging the disorder once. This distinction matters when a spectral response can select its own exterior.

**Proof.** Use radii \(|z|=e^t,\ |u|=e^{-t/l}\) for real \(|t|\le c/(1+H_*)\). The coefficients of a single step are positive operators because of the commutation in (237), followed by averaging and congruences. Hence the bound at positive real radii controls the whole two-torus of phases by the stacked square-root argument. We prove a norm bound
\[
        \|\mathcal W(e^t,e^{-t/l})\|
                  \le\exp\{|t|/l+C(1+H_*)\delta t^2\}.
 \tag{239}
\]
Fix one placement and a unit input \(f\), put \(h_0=T_0^s P_c f\) (or \(T_0^s f\) without compression), and \(d=1-\|h_0\|^2\). Decompose \(h_0=a+w\), \(a=E_\xi h_0\). Then \(\|w\|^2\le H_* d\) by the comparison on the \(n\) links used for (233). On the real radii the rounding costs at most \(e^{|t|/l}\) in operator order by commutation. Suppress the subscript \(\xi\) and use
\[
           K=e^{-t\alpha}\big(I+(e^t-1)\Pi\big).
\]
For the \(a,a\) entry the multiplier after conditioning is
\(e^{-t\alpha}(1+(e^t-1)\alpha)\le 1+C\delta t^2\).
Indeed it equals one with zero derivative at zero and its second derivative is bounded by \(C\alpha\) for \(|t|\le1\), by writing it as \((1-\alpha)e^{-t\alpha}+\alpha e^{t(1-\alpha)}\). The \(w,w\) entry costs at most \((1+C|t|)\|w\|^2\). In the cross entry the identity term is exactly zero since \(a\) and the weight are exterior. Also \(\|\Pi a\|^2=\mathbb E[\alpha|a|^2]\le\delta\|a\|^2\). Consequently
\[
 \langle h_0,K h_0\rangle\le
       1-d+C\delta t^2+C |t|H_* d+
                                  C |t|\sqrt{\delta H_*d}.
\]
Absorb the third error by using at most \(d/2\) and a multiple of \(\delta H_* t^2\); the bound on \(|t|\) absorbs the preceding term. Restoring rounding proves (239), including the average over choices.

Cauchy's coefficient inequality for the product now has exponent at most
\[
       |t|+C(1+H_*)\delta l\,t^2-t(j-v/l).
\]
Choose the sign of \(j-v/l\), and magnitude a small absolute multiple of
\((1+H_*)^{-1}\min(1,D/(\delta l))\). This proves (238). One can add the kernel label of §55 with unit complex modulus in this calculation: its projection and the representative projection both commute with \(m_\xi\), so the same real-radius bound holds. Conversely in (234) one can mark \(m_\xi\) on a unit circle. Thus the exceptional counts of the two results can be charged in a single expansion, at a polynomial cost in \(l\) when one sums over labels.

**The unpaid case.** At \(j\) within the indicated width about \(v/l\), and with no kernel visits, the norm estimate on the centered multiplier has zero linear term. At the zero tilt the operator is the whole \(R_s\). The two-sided frequency bound and (238) allow precisely that return to persist. The computation supplies no strict contraction there. This also explains why subtracting the scalar projection as if it were lost would misread the physical measurement.


### 57. Current decision and a calculation left open

**PROVED, scope of the gain.** The full return on a fixed neutral SU(2) mark is not being charged uniformly here. A price is proved on a specified internal component at every sufficiently large volume and, at fixed sections, at arbitrarily large return counts. It includes a full free long-range signal for either number of free colors. For (194), even without measuring that internal component, the full tail is suppressed as the number of sufficiently narrow sections increases. A separate loss holds on a delimited part of the physical time transfer after arbitrary delay. The two expansions are different. No identification of their clocks or of their label counts is used.

**FAILED.** The first unproved bound for an unrestricted charge in §56 is on the sum in which the measured channel uses the line of \(\Pi_\xi1\), the count follows the realized \(\alpha_\xi\), and the remaining observations go through the full complementary space. The square-root estimate in (239) makes this concrete. When the conditional changes are small, the error \(C|t|\sqrt{\delta H_* d}\) can be absorbed, but the diagonal term on the conditional mean starts at one. At the allowed count the optimization uses \(t=0\). Equation (200) gives actual scalar approximations on wide sections. It is not legitimate to charge their mean as a fresh independent fluctuation. Conversely the examples approximating a constant have no evidence of a small positive physical energy. This is a limitation of these calculations, not an exclusion of other approaches.

**GUESS for the next calculation.** On the slice put \(Z_\xi^*=\Pi_\xi1\) as in §55. Separate the scalar **fluctuation** \(Z_\xi^*-\alpha_\xi\) from the exterior part \(\alpha_\xi\). Its conditional squared norm is exactly \(\alpha_\xi(1-\alpha_\xi)\) by (237). For two adjacent parallel sections, expose their common transverse links in the middle, holding the other spatial links fixed. Compute the conditional Gram matrix of the two fluctuations in the spatial marginal, including the two half-space weights of §54.1. In particular one can test how much the second exterior mean changes when the first section is redrawn at fixed scalar response. A step that would improve the present result is a bound on the part of the second prediction carried by the first fluctuation after that redraw, in units of the two conditional standard deviations, with a strict factor at \(\beta=1\) independent of the box. This would test dependence inside (238). Conditional independence given **all** off-slice links does not imply it. Neither this estimate nor its sufficiency for a gap is claimed. This gives a concrete next calculation, so I leave the checkpoint open.

### Sources for §§42–57 and verification status

**Evidence.** Written proofs by the author. No independent review, Lean execution, simulation, numerical optimization, or computer-assisted enumeration for these sections. [Sections.lean](work/Sections.lean) is an **unrun draft**, covering scalar algebra for the square completion, inverse normalization, conditional projection and paired ratios, the two-link maximum, the motion and cycle bounds, spacing, ordinary-interval absorption and the last quadratic bound. It does not prove analytic inequalities on fields or operators in Lean. No kernel receipt is claimed. The previous three drafts and their earlier checks are described below. The only new files or edits of this continuation are this note and that draft.

**CITED, direct reading outside the supplied job.** Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6), p. 6, §4 in full and the opening of §5 through the comment on the finite-volume gap. Used for the continuum objective and its distinction from clustering and lattice estimates. No mathematical result about the Wilson law was imported. The opening prompt imagines Michael Aizenman. It is my wording, with no claim of quotation or endorsement.

**Local sources read for this continuation.** The incoming note has the digest in §42. I used its §§2–4, 7 and 7.2, 12.4, 16.1 and the open questions in §§15, 24 and 41. I read the relevant ranges, including the normalization and the missing-direction proof. I did not review the entire preceding manuscript. In particular no estimate from its high-harmonic analysis is required here. The new proof uses (1), (4)–(5) as proved in the earlier part of this file. The other local sources have the authorship given in the supplied snapshot.

* Research session 2756, [Chains of tools on the Wilson field](drafts/push/2756.md), §§13.88–89, (279)–(286), on signed counting and the two spectral ends. The identities used here are rederived in §44. I also consulted the [full note](drafts/push/2756-full.md), the construction around (164) and §13.63, (205)–(207), on separated derivative slots. These bounds are not premises. The digests agree with the earlier inventory below.
* Research session 2753, [What survives integration over the links?](drafts/push/2753.md), §8 step 1, (21), and §12, the trace inequality paragraph, for the single-face transfer comparison and product bound. I derived the needed operator comparisons, normalized spherical multipliers and trace estimates in §§47–48. I also consulted §29, (136)–(137), and §29.5 on angular restrictions for orientation. Digest prefix `d988ef98e825c008`.
* Research session 2757, [Estimates of one day, joined on one signal](drafts/push/2757.md), opening summary, §§83–85 around (197)–(202), §§90–92 around (212a)–(215) on a delayed normalization, path averaging and the remaining signed measure. The new two-window comparison and price calculations do not import its bounds. Digest prefix `01df671948072c7e`.
* Research session 2754, [Slow neutral signals on the Wilson field](drafts/push/2754.md), opening summary on positive delays. Local contributors, [parallel-session index](drafts/push/README.md), items 82, 86, 95, 99–101, 107 and 109, and local lead, [research record](record/FINISH.md#L73), first strong-coupling entry and the trial notes following it, for orientation only. Claims of other sessions and the accounts of outside strong-coupling work are known through the record only. I used no outside result via those summaries.
* Standard tools used include spectral calculus, the variational principle, Haar invariance, conditional orthogonal projections, compact elliptic regularity, Gaussian moments and Cauchy's coefficient formula. The specific transfer, conditional-law and weighted inequalities used in the new work are given in the text. The following source notes belong to the preceding sessions.



### Evidence and sources

**Continuation, §§25–41.** These are author arguments, not checked by another model. I used the preceding file identified in §25, especially the metric, commutator, harmonic and resolvent calculations in §§2–5, 7–8, 11.2, 12.4, 16–18, 20–21 and 23–24. I read the relevant passages. I have not independently certified the other sections or the earlier strong-coupling endpoints. The new corner factors, the two weighted descents, the adjacent-band transport, order estimates and exterior continuation were derived here. [corners.py](work/corners.py) applies literal polynomial multiplication and differentiation to all 204 triples with both degrees from 0 through 7 and all allowed contraction indices. Its [log](work/corners.log) records the 1,296 vectors, the mixed-vertex, determinant, endpoint and dimension checks, all passed. This finite check is separate from the general proofs. [Corners.lean](work/Corners.lean) is an **unrun** draft on the scalar identities of §§26, 31, 33 and 35–40. It gives no kernel certificate of any part of this work. No spectral numerics or simulations were used.

**Direct reading for this continuation.** Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6), §4 and opening of §5 on p. 6, for the statement, physical spectrum and role of clustering. No theorem on Wilson fields was taken from that paper. The prompt at the top is imagined, with no quotation, consultation or endorsement. I used no other outside paper in this continuation.

**Local record, direct reading for ideas or comparison.** Research session 2756, [Chains of tools on the Wilson field](drafts/push/2756.md), §§13.88–89, especially (279)–(286), for the signed crossing convention, rederived in §29. Its [full file](drafts/push/2756-full.md), §§13.11–12 around (85)–(86), 13.23–26, 13.31 and 13.47–48 through (171), for the comparison with distant mixed tests and the issue of exterior dependence. I did not import those estimates. I consulted the local lead's [Yardstick](record/FINISH.md#L73), first strong-coupling entry, and [parallel-session index](drafts/push/README.md), item 86, for orientation. The numerical endpoint in that record and the confinement result described there are known here through the record only, and neither is a premise. I searched local headings and the [tool index](_math-tools/INDEX.md) for other approaches. No result was imported from a tool card. The following earlier inventories are retained for their respective sections.

**Continuation, §§16–24.** The incoming proof file was read in full. Its digest is in §16. The supplied 2756 excerpt and full-file hashes agree with the values below. On resumption I read 2756 §§13.88–89 for the crossing convention, §§2.1–2.3 and 4.1 for cell propagation, §4.2 for a different one-link measurement, §§13.48–49 (through (174)) for the gauge and conditional-law comparison, and §5.1 for comparison with a heat-kernel tilt. I read 2754 §§12–14 for its SO(3) conditional gap approach. I used no numerical bound from those sections. The single-height completion (63), the conditional moment calculation, the polynomial norm, the count and spacing estimates and the local weighted inverse here were derived on the page. I also consulted the supplied brief, the yardstick in the research record and the local index for orientation. No additional outside paper was used in this continuation.

[Conditional.lean](work/Conditional.lean) is a **new, unrun draft** for scalar algebra in (63), (65), (67), the monomial and step bounds in §17, absorption in (75) and (87), and scalar comparisons in (90), (96), (102), (107). It proves no operator or analytic result as a Lean artifact. No kernel checks are reported for it. The spacing and cutoff proofs use analytic estimates, with no numerical fitting, enumeration or simulation. The continuation did not rerun prior calculations. The following inventory of previous work is preserved for the provenance of §§1–15.

**Evidence.** The proofs are author arguments. There has been no separate proof review, no continuum verification and no Monte Carlo. [counts.py](work/counts.py) uses actual face membership on four sample tori and a displacement enumeration, and evaluates the constants of §12 as rational numbers. Its [log](work/counts.log) records the late collision maxima \(5,5,4,4\) out of 125, terminal counts \(1,5,30,720\), drift \(269/250\), derivative majorant \(9207/5000\) and the margin \(547/8000\) after rounding the derivative majorant up to \(37/20\). The finite tori give examples. The coordinate argument in §12 covers all periods. [ranks.py](work/ranks.py) sums by stopping depth for the six ranges in (57), with the positive rational excesses over \(1/100\) in [ranks.log](work/ranks.log). Both scripts completed. Floating-point exploration of ranks was used only to choose bounds. [Turns.lean](work/Turns.lean) is a draft for the displacement count, rational comparisons, square completion and elementary energy implications, including the six substitutions in (57). **It has not been run or kernel-checked.** It does not formalize the analytic or lattice arguments.

**Outside sources directly consulted in the earlier work.** Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6), §4, p. 6, final paragraphs on the Hamiltonian spectrum and the problem statement, and §5, first paragraphs on clustering and finite-volume approximations. Used to specify the end goal. No mass estimate was imported. The earlier prompt imagined Thomas Spencer and the continuation imagines David Brydges. Neither is a quotation, consultation or endorsement.

**Record consulted directly.** The local references below are the supplied snapshot. I used the following passages for ideas, definitions or comparison. They supply no verified theorem on which the new estimates depend.

* OpenAI, [Wilson Yang–Mills comparators](_releases/OpenAI-YM-20261104/README.md), “What the comparators verify”, lines 1–15. Read the description of scope, including what is left open. I did not check the comparator proofs.
* Research session 2756, [A neutral estimate for the Wilson field](drafts/push/2756-full.md), §§2–3, especially (3)–(11), for the link commutators, frame estimates and testing an error by one divergence. §4.1 for filling cells from two sides. §4.2 for the own-row question. §§8.1–8.2 and 10.1 for ordered and grouped expansions. §9.1 for the free transverse square. The author excerpt [Chains of tools on the Wilson field](drafts/push/2756.md), §§13.79–90, especially (266), (276)–(288), motivated checking competing paths, the sign grouping, the two input rows, and the exterior problem. The calculations used here were derived in the text. The supplied excerpt and full file have SHA-256 digests <code>f006da867b5bb0ab4754c0c6e3dc5f5aff3c6512aaa2e77ba5078ecf641eee65</code> and <code>0b7dc21fb1d8cab4efb5f4cb509ea4458d438941b48ee0006d185c523cdf49eb</code>.
* Research session 2754, [Slow neutral response in the Wilson measure](drafts/push/2754-full.md), §§1–2, §4 around (9), §§12–14 around (37)–(48), for the different SO(3) normalization, representation approach and comparison of strong-coupling targets. Its finite estimates are not used here.
* Local contributors, [Found by the parallel sessions](drafts/push/README.md), items 89, 91, 99, 103 for orientation. The account of row 2755 used here is the index summary only. Local lead, [research record](record/FINISH.md#L73), “Yardstick” and the immediately following strong-coupling trial notes, for context on SU(2). No endpoint in that record was moved or certified here.
* For comparison of terminology only, the parallel session [One undifferenced stress pair on a lattice diagonal](drafts/push/diagonal-pair.md#L267), “The far wall has a shift”, uses a different construction with wall variables. I searched the local [tool index](_math-tools/INDEX.md) for curvature and related ideas. I used no theorem from the tool cards.

**Known only through the record.** The earlier rows' accounts of strong-coupling work, including the SU(2) cluster-expansion history, and the details of the release beyond its description were not independently checked. I used no outside paper through those summaries as a premise. Ordinary mathematical tools used above include Hilbert space spectral calculus, compact elliptic regularity, the maximum principle, Haar integration, Fourier series and finite-dimensional matrix norm duality. The specific identities, bounds and normalization choices needed for the attack are given in place.

