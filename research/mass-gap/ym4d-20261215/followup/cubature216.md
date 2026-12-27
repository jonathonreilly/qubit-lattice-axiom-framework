# CT216. A positive endpoint table with volume-independent bits per link

27 December 2026 UTC. Strengthening the absolute test of [MS216 §3](sector216.md). Keep its genuine isotropic Wilson SU(2) transfer $K=T/\|T\|$ on row Haar, $V=s^3$, $s\ge4$, $t\ge2$, $B=2t$. One need not refine bins as the volume grows. This is a cubature on a **whole end row**. Its existence says nothing about efficient evaluation or independence of links under the rule.

## 1. Joint degree

For any $a\ge1$ choose $N=\lceil C(1+\beta+a)V\rceil$ with a sufficiently large absolute $C$. There is a positive discrete probability on rows, invariant under the $V$ translations, with at most
$$
             V\left(1+\binom{12V+2N}{12V}\right)                   \tag{1}
$$
nodes, integrating every polynomial in the $12V$ real quaternion coordinates of total degree at most $2N$ exactly. Take the vector of these monomials. Its Haar mean lies in the compact convex hull of its values. Remove affinely dependent terms by varying the coefficients along a dependence until one vanishes, giving at most the dimension plus one points. Average the rule over translations and combine duplicates. Exactness remains since translation permutes coordinates. This fixes one rule for all periods and all spectral tests.

With distinct nodes $x_i$ and weights $w_i$, use
$$
       D_{ij}=\sqrt{w_i w_j}\,T^t(x_i,x_j).
$$
Only the two endpoints are discretized. Interior integrals are exact. This is positive entrywise, positive semidefinite by splitting off one step at each end and using $T^{t-2}\ge0$, and equivariant under the induced permutations. Put $r_i$ for the decreasing eigenvalues of $D/\|D\|$, padded by zeros. Then, with $\lambda_i$ the eigenvalues of $K$,
$$
           \sup_i |r_i-\lambda_i^t|\le C' e^{-a V}.                 \tag{2}
$$
The same assertion holds within each character using the **global** normalizations.

Indeed separate all faces incident to a spatial link on either endpoint, including the spatial half weights. Apart from constants their joint exponent $u$ is a real polynomial of degree at most four in the endpoints and $|u|\le C_0\beta V$ by counting faces. For $J=\lfloor N/4\rfloor$ the relative error of the Taylor polynomial of $e^u$ through order $J$ is bounded by
$$
       e^{2C_0\beta V}
            \left(\frac{e C_0\beta V}{J+1}\right)^{J+1}
                       \le \epsilon=e^{-a V}.
$$
Use the exponential remainder and $(J+1)!\ge((J+1)/e)^{J+1}$, increasing $C$ once for all. Integrate the other links with their **positive** weights and divide by $\|T\|^t$ only in the proof. The resulting symmetric translation-invariant polynomial kernel $R$ has relative error at most $\epsilon$ against $K^t$ pointwise. Symmetrizing in both operations would also preserve this error.

The continuous operator error is at most $\epsilon$ by domination on absolute values. The discrete operator error is at most $\epsilon\|D/\|T\|^t\|$ by the same argument. The discrete evaluation map with square-root weights is an isometry on the row polynomial space through degree $N$, since its inner products have degree at most $2N$. It intertwines translations. Both polynomial operators are zero off this space or its isometric image, and agree on it by exactness. This proves identity of their nonzero spectra sector by sector, including signs. Thus $\|D/\|T\|^t\|$ lies between $(1-\epsilon)/(1+\epsilon)$ and its reciprocal. Compare positive eigenvalues by min–max using the common polynomial operator, adjoining infinitely many zero directions to both spaces if necessary. The two errors and normalization give (2). There is no multiplicity factor. In particular the estimate does not require cubature of a nonpolynomial normalized eigenvector.

## 2. Physical test

Fix $a=1$, then $B\sim C_*m\log L$ and $L=s/m\to\infty$ at each fixed sufficiently large $m$. The error in (2) is smaller than any inverse power of $L$. The node label costs $O(\log(2+\beta))$ bits per end link by (1), uniformly in volume and in the tested decay exponent. There need not be a product labeling. No cost for storing the rule itself, the interiors or the full table is included.

Apply [PM216 (2)](pair216.md) to the entrywise squares of $D/\|D\|_{\rm HS}$, with the common translation of the two amplitudes. If its projected probability to $n=\lceil L^\gamma\rceil$ independent powers has a polynomial-rank signed approximation with total entrywise error bounded strictly below one, PM216 and MS216 give
$$
           r_2^4\le W/F^4-1\le L^{-\gamma+o(1)}.
$$
By (2) the full centered physical edge is then at least $\gamma/(2C_*)$ in the iterated lower limit. Likewise the moving patch test MS216 (3) works on this table with the same separate matching assumptions. The precision does not yield a heat bound by summing infinitely many copies of the error. A hidden energy $L^{-2}$ forces $r_2\to1$, independently of overlap. A fixed massive second energy gives a polynomially small $r_2$, without by itself controlling all the multiplicities in the projected probability.

**Decision.** Try the projected signed approximation on this positive, translation-equivariant table. The total degree budget removes the increasing alphabet cost of volume-dependent endpoint precision. It sacrifices the link product structure of MS216. Interior evaluation and the signed approximation remain open. [Checks](cubature216.py) test the degree budget, cubature and failure of undersampling. No physical gap or independent verification is claimed.
