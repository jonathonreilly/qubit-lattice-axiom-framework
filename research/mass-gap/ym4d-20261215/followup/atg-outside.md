# Tensor powers of wedge probes and the cost of reproducing an index

**Conditional result.** On the vacuum net of [the wedge note](outside.md), a finite matrix constructed from the *complex* vacuum Gram matrix and correlations with the opposite wedge has a tensor-power growth rate. The supremum of these rates over finite probe families at separation \(d\) is exactly \(e^{-md}\), where \(m\) is the energy edge on \(\Omega^\perp\). In particular a uniform exponential rate with any family-dependent subexponential overhead would prove a gap. Exact two-site tensor prices alone cannot give the estimate. The new missing input is a quantitative inequality for the Wilson vacuum, given below as (T).

## What is imported from tensor geometry

The [Euclidean manuscript](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex), introduction and Euclidean prices theorem, studies tensor restriction under local linear maps. A common \(r\)-valued label at two sites at distance \(d\) costs \(d\log_2 r\). In particular every rank-\(r\) matrix has this price at two sites, since local linear maps in both directions identify it with the identity matrix. The [arithmetic manuscript](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex), §2, separates the Euclidean norm error from an entrywise divisible error and obtains a robust rank lower bound by comparing a minor with its divisibility. The powers and repeated-index counting of the Euclidean argument, and the distinction between the two errors, can be used here. Their price and number-field estimates do not directly control spectral norms of the continuum covariance. I use neither a height bound nor integrality of the Wilson data.

## Probe geometry and the tensor rule

Use the notation and hypotheses of [the wedge note](outside.md), including the commutant convention if geometric wedge duality is unavailable. Take a finite real linearly independent family \(\xi_i=A_i\Omega\) of centered, self-adjoint right-wedge vectors. Use a real change of basis so that the real part of their Gram matrix is \(I\). On this family set
\[
 G_{ij}=\langle\xi_i,\xi_j\rangle,\qquad
 D_{ij}=\langle T_d\xi_i,J\xi_j\rangle ,\qquad
 G=I+iS,\quad L=(G\overline G)^{1/2}=(I+S^2)^{1/2}.
\]
The matrix \(S\) is real skew symmetric. The matrix \(G\) is strictly positive since the real standard subspace intersects its imaginary multiple trivially. The real symmetric \(D\) is positive semidefinite by the wedge pairing formula. For ground degeneracy, the translated averages of any self-adjoint bounded-region probe applied to the vacuum give a common vector \(z\) of the real right and left subspaces. It is fixed by both the Tomita operator \(S_M\) and its adjoint, so \(\Delta z=S_M^*S_M z=z\) and \(Jz=z\). Such vectors span the zero sector over the complex numbers after closure by cyclicity. The pairing on this sector is positive and the wedge calculation applies on the positive-energy complement.

In \(n\) independent copies, use products with a centered factor in **every** copy and arbitrary real linear combinations. For a coefficient column \(a\), its squared norm and its correlation with the corresponding modular mirror are
\[
      a^{\mathsf T}\operatorname{Re}(G^{\otimes n})a,
      \qquad a^{\mathsf T}D^{\otimes n}a .
\]
Indeed the complex inner products multiply, and the real part is taken *after* multiplication. The real matrices \((\operatorname{Re}G)^{\otimes n}\) give an incorrect general prescription. Write \(r_n(\mathcal D)\) for the supremum of the second form over the first for this dictionary \(\mathcal D\). By positivity the same supremum results from independent input and mirror coefficient columns of unit norm. Allowing an identity in the other \(n-1\) copies would retain every one-copy test at its original strength and destroy the extensive scaling.

## An exact finite-family exponent

Let \(h\) be the dictionary size. Then
\[
 \boxed{\quad \lim_{n\to\infty}r_n(\mathcal D)^{1/n}
   =\lambda_{\mathcal D}:=\|L^{-1/2}D L^{-1/2}\| .\quad}           \tag{A}
\]
For all \(n\), \(r_n\le\lambda_{\mathcal D}^n\), and for even powers
\[
            r_{2n}\ge (n+1)^{-h}\lambda_{\mathcal D}^{2n}.       \tag{B}
\]

To prove this, put \(K=(\log G-\log\overline G)/2\). The two matrices commute because \(\overline G=2I-G\). Thus \(G=Le^K\), \(\overline K=-K\), and \(K\) is Hermitian. With \(K_{[n]}\) the sum over copies, a real change of variables by \((L^{-1/2})^{\otimes n}\) makes the denominator \(\cosh(K_{[n]})\) and the numerator \(T^{\otimes n}\), for \(T=L^{-1/2}D L^{-1/2}\). The denominator is at least the identity. This proves the upper bound.

Choose a real unit top eigenvector \(v\) of \(T\). Its spectral distribution for \(K\) is symmetric under sign since conjugation sends \(K\) to \(-K\). On \(v^{\otimes 2n}\), the spectral distribution of the sum is that of \(2n\) independent draws. The first half has at most \((n+1)^h\) possible sums by counting multiplicities. The probability of total zero is the sum of squares of the first-half probabilities, hence at least \((n+1)^{-h}\). Project \(v^{\otimes 2n}\) onto this zero subspace and normalize. The result is real, has denominator one, and squared overlap with \(v^{\otimes 2n}\) at least \((n+1)^{-h}\). Since \(T\ge0\), this gives (B) without assuming \(T\) commutes with \(K\). An odd power can append any one-copy input of positive response, since the quotient multiplies on products of real vectors. If all one-copy responses vanish then \(T=0\). This proves (A).

## The continuum exponent

Let \(R_n(d)=\sup_{\mathcal D} r_n(\mathcal D)\). The finite dictionaries here range over all right-wedge self-adjoint probes, or over a real-dense set and its finite spans. I claim that
\[
              R_n(d)=F(nmd),\qquad
              \sup_{\mathcal D}\lambda_{\mathcal D}=e^{-md}.      \tag{C}
\]
Here \(F\) is the one-dimensional kernel norm in (1) of the wedge note. We use only the span of centered factors, so the spectral edge adds.

To verify the first identity, the product vacuum is cyclic and separating for the tensor-product von Neumann algebra. Its modular objects are \(J^{\otimes n},\Delta^{\otimes n}\) by tensoring Tomita operators on their algebraic graph cores. The real projection to \((\Omega^\perp)^{\otimes n}\) is the restriction of the complex orthogonal projection \((1-|\Omega\rangle\langle\Omega|)^{\otimes n}\), which commutes with those modular data. Its real wedge subspace is precisely the closure of the real span of the indicated centered products. Indeed finite sums of elementary tensors are strongly-star dense on bounded balls after norm closure of the algebraic tensor product. Symmetrize, expand each factor into Hermitian parts, and project each factor off its mean. A finite union of the factor lists fits in a common finite dictionary. In the centered sector the joint translation and boost actions obey the same relations as in the wedge calculation. The generator of translations in time is the sum of the component Hamiltonians with lower edge \(nm\) by the spectral theorem. When the vacuum is simple there is no longitudinal null-ray component, by the same rotation argument as before. Applying the real-subspace computation from (1) there gives \(F(nmd)\). With additional zero vectors the common real vector from the averaging argument can be tensored with itself to yield supremum one. This proves the first identity, including zero gap. These are independent copies of the vacuum representation. No replacement of a single Wilson configuration by independent subregions has been made.

By (4) of the wedge note or directly by fixed-rapidity trials in its (2), \(R_n(d)^{1/n}\to e^{-md}\). For each dictionary (A) bounds its rate by this limit. Conversely \(r_n(\mathcal D)\le\lambda_{\mathcal D}^n\) gives the reverse inequality after taking a supremum over dictionaries and then the limit. No uniformity in the power needed for convergence in (A) is required.

Thus for \(m_0>0\) the following inequality is equivalent to a unique zero-energy vacuum and \(m\ge m_0\) on this net.
\[
 \boxed{\displaystyle
      D\preceq e^{-m_0 d}\sqrt{I+S^2}
      \quad\text{for every finite real-whitened family at one fixed } d>0.}  \tag{T}
\]
Equivalently, every fixed family may satisfy \(r_n(\mathcal D)\le e^{-nm_0d+o_{\mathcal D}(n)}\), with the error allowed to depend on the family. This is a difference from needing a common finite overhead. A separate strictly negative exponential rate for each dictionary does not suffice. For instance in a gapless theory with a simple vacuum, every finite dictionary still has \(\lambda_{\mathcal D}<1\). To see this last assertion, for a column of coefficients let the corresponding vector be \(\xi\) and form \(v=\Delta^{1/4}\xi\). The Gram matrix \(Y\) of the vectors \(\Delta^{1/4}\xi_i\) is real, and
\[
                   \begin{pmatrix}G&Y\\Y&\overline G\end{pmatrix}\succeq0
\]
by taking the joint Gram of \(\xi_i,J\xi_i\). Taking a Schur complement gives \((G^{-1/2}Y G^{-1/2})^2\preceq G^{-1/2}\overline G G^{-1/2}\). Monotonicity of the square root yields \(Y\preceq L\). Also \(D\prec Y\) by strict energy damping of every nonzero centered vector in the single vacuum. This proves the assertion.

For a nested sequence of finite dictionaries with dense real span the \(\lambda_{\mathcal D}\) increase to \(e^{-md}\), since enlarging the span increases the optimum at every power and the finite-span probes approximate the full supremum at each fixed power. Thus \(-d^{-1}\log\lambda_{\mathcal D}\) gives a decreasing sequence of upper bounds on \(m\). A finite reading can falsify a proposed lower bound, while certifying one requires uniformity.

## Using two unrelated families

To avoid constructing modular mirrors, take separate finite self-adjoint centered dictionaries in the right wedge and the commutant. Whiten their real Gram matrices separately and form \(L_1,L_2\) as above. Let \(C\) be their real rectangular matrix of translated correlations. The optimal quotient for independent collective coefficient columns has exponential base
\[
                         \|L_1^{-1/2} C L_2^{-1/2}\| .
\]
The same conjugations give the upper bound. For the reverse let \(u,v\) be real unit singular vectors at the top singular value \(\sigma>0\) of the displayed matrix. In each copy family its corresponding \(K\) has mean zero on this vector. The sum in the corresponding product vector has variance \(O(n)\). Project \(u^{\otimes n},v^{\otimes n}\) onto \(|K_{[n]}|\le c\sqrt n\) on their respective sides. These projections are real. For fixed sufficiently large \(c\), each vector changes by at most \(1/4\) in norm by Chebyshev. The numerator drops by at most \(\sigma^n/2\), while the product of the weighted norms is at most \(e^{c\sqrt n}\). This proves the rate, including noncommuting matrices. The supremum over all such pairs is again \(e^{-md}\) by (C) and inclusion of mirrors. Under wedge duality one can use bounded-region probes on each side, by density at every fixed tensor power. This form uses ordinary field covariances and commutators without identifying the modular conjugation of any individual field.

## A wire with both errors

This part explains why even strong rank control alone would miss the physical rate. For simplicity suppose a unique vacuum. Fix \(n\ge2\). Take arbitrary finite columns of right and mirror probes in the centered sector. Let \(X,Y\) be their real coefficient-to-vector maps from Euclidean \(\mathbb R^r\) to the normalized real probe spaces, with the physical vacuum norms. Let \(Z\) be the matrix of translated pairings of these columns. Then
\[
                      \|Z\|_{\rm op}\le R_n(d)\|X\|\|Y\|.
\]
Suppose the target index satisfies \(I_r=Z+G_0+E\), with \(G_0\) entrywise in \(2^q\mathbb Z\), \(q\ge1\), and \(\|E\|_F\le\epsilon\sqrt r\), \(0\le\epsilon<1\). Then
\[
             \|X\|\|Y\|\ge(1-\epsilon)/F(nmd).                 \tag{W}
\]
Each diagonal entry of \(I_r-G_0\) has modulus at least one. Hence \(\|Z\|_F\ge(1-\epsilon)\sqrt r\), giving (W). The arithmetic paper's dyadic condition on \(Z\) is unnecessary for this norm bound and would be additional data for its rank theorem.

For every finite \(r\) the infimum of the norm product for the exact identity is \(1/F(nmd)\), independent of \(r\). Here is the multiplicity detail. In the rapidity description for the \(n\) copies, resolve the \(n\) longitudinal masses and the \(n-1\) rapidity differences from the first rapidity. At fixed masses and differences, total energy and momentum have the form \(\mu_* (\cosh y,\sinh y)\), by shifting the first rapidity by a fixed offset. The Jacobian in that remaining variable is one. The common modular boost translates \(y\) and preserves the differences. Therefore the normalized real pairing operator of the wedge proof has a complex extension decomposable over the differences with Lebesgue measure. Every nonzero top spectral band has infinite complex rank, because this base is nonatomic. It has infinite real rank on the conjugation-fixed space because the operator commutes with the conjugation.

Choose \(r\) orthonormal real vectors in a spectral band above \(F(nmd)-\eta>0\). Their pairing matrix has inverse norm at most \(1/(F(nmd)-\eta)\). Approximate by finite centered products, orthonormalize, then multiply the mirror columns by the inverse of their actual pairing matrix. This gives exactly \(I_r\) at norm product arbitrarily close to \(1/F(nmd)\). Scaling the mirror by \(1-\epsilon\) also shows sharpness of (W) when the extracted entries can be real. Exact extraction produces dyadic *entries of the final matrix* even though individual linear maps need not be dyadic or small in height. No statement about a bounded arithmetic circuit is intended.

In particular an index with \(r=2^n\) at distance \(d\) has the same exact two-site price \(nd\) regardless of the gap. In contrast the logarithm of the least physical norm product divided by \(n\) tends to \(md\) for any sequence of finite index sizes, even allowing either error in (W) with fixed \(\epsilon<1\). This is why the normalization is essential.

## Falsification and remaining work

The control [atg-outside.py](atg-outside.py) uses \(G=I+iS\) with \(S_{12}=-S_{21}=3/5\) and \(D=(2/5)I\). The one-copy quotient is \(2/5\), the two-copy quotient is \(1/4\), and the asymptotic base is \(1/2\). Setting the imaginary Gram part to zero keeps the rank and the one-copy quotient but changes the asymptotic base to \(2/5\). These matrices test the finite algebra only. They are not offered as Wightman functions.

For the matched four-dimensional theory the missing step remains a common positive rate in (T), or equivalent control of the cost in (W) against *all* physically normalized extractions. No spectral price supplies this rate from ranks, and no uniform dyadic height hypothesis has been established for the continuum probes. A full net or a sector-detection theorem and its matching to Wilson observables are still needed.
