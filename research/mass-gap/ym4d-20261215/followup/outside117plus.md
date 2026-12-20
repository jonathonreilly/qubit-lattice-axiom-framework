# OR117 supplement. Use the true thermal ratio

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, same-family working continuation of [OR117](outside117.md) and [DC115 §6](cubes115.md) on their restricted three-dimensional row and crossing hypotheses. Independent verification open.

## 8. Absorption in the signed pressure

The replica improvement can be used with the negative term **at the same thermal ratio**. For sufficiently large $\beta$, all sufficiently large even $B$ with $B\varepsilon\le c_0$ for a small absolute constant, and the retained displacements of DC115, one has
$$
 \boxed{\qquad
 \sum_r f(r)\le C\exp(-c' B)+B q^B
 \left[-c\chi(U)+C\chi(Z)+C B V\varepsilon^6\right].
 \qquad}                                                       \tag{11}
$$
Here $q=\Lambda_1/\Lambda_0$ is the actual single-square ratio from SC116. In particular, $\chi(Z)\le c_1\chi(U)+C_1$ with sufficiently small fixed $c_1$ would suffice for an exponential upper at $V\varepsilon^6\le1$, with no separate uniform bound on $\chi(U)$. This relative estimate is open. The statement concerns the restricted crossings only.

To see the required Hessian, put $M=M_P\otimes M_P$, $N(t)=M+t\Gamma_r$ for $0\le t\le1$ in DC115 (18), and $\delta=\|\Gamma_r\|_{\rm HS}$. At each retained displacement this is a segment of positive trace-class operators. By SC116 §2 the top of $M$ is simple, bounded below and uniformly isolated, and the next ratio $q$ stays between two constants strictly inside $(0,1)$. The Hilbert–Schmidt norm of $M$ stays bounded. At $B\delta\le1$ put $\lambda(t)=\|N(t)\|$, let $P(t)$ be the top projection and put $K(t)=N(t)/\lambda(t)-P(t)$. The variational eigenvalue bounds give $\|K(t)\|\le q+C\delta$. A circle with fixed small radius around the initial top gives the Riesz projection throughout the segment. Differentiating its resolvent under the integral bounds the Hilbert–Schmidt norms of $P^{(i)}$ by $C\delta^i$ for $i=1,2$, since a differentiated factor is $\Gamma_r$ between bounded resolvents. The projection and its first two derivatives have bounded rank, also seen by local differentiation of its normalized rank-one vector. Thus $\lambda(t)=\operatorname{Tr}(N(t)P(t))$ has the analogous scalar derivative bounds and $\|K^{(i)}\|_{\rm HS}\le C\delta^i$ for $0\le i\le2$.

For $j=B,2B$ differentiate $\operatorname{Tr}K^j$ once or twice. Bound two factors in Hilbert–Schmidt norm, including all differentiated ones, and the others in operator norm. This gives at order $i=1,2$ at most $C j^i\delta^i(q+C\delta)^{j-2}\le C j^i\delta^i q^j$, since $q$ stays away from zero and $B\delta\le1$. In the defect the top powers cancel exactly, leaving $2\log(1+\operatorname{Tr}K^B)-\log(1+\operatorname{Tr}K^{2B})$. The two log denominators are at least one. Its second derivative is bounded by $C B^2 q^B\delta^2$.

By SC116 (7),(11) there is a fixed large $C_2$ so that for all $d\ge C_2 B$ the smallness $B\delta\le1$ holds after reducing $c_0$. Indeed the bound is $C[d^{-4}\log^{12}(2d)+\varepsilon]$. For the remaining $O(B^3)$ positions use the individual exponential bound of DC115 (2) or the definition $f=0$ and bound the derivative at zero by $C B q^B$ using SC116 §2. Their entire cost is $C\exp(-c'B)$ with a reduced exponent. The linear terms summed over **all** displacements equal $4 B q^B\chi(D,U)$ by DC115 (18). The other terms are now at most $C\exp(-c'B)+C B^2 q^B\chi(J)$. Use $D=Z-\alpha U$ and Cauchy to obtain
$$
 4\chi(D,U)\le-2\alpha\chi(U)+(2/\alpha)\chi(Z).
$$
Insert (1) with the two scalar marks. Since $\alpha$ is bounded above and away from zero, reducing $c_0$ absorbs $C B\varepsilon\chi(U)$, and $C B\varepsilon^2\chi(Z)$ has bounded coefficient. This proves (11). Replacing $q^B$ in only the remainder by an unspecified exponential would invalidate this absorption. At $B\varepsilon$ large this argument no longer controls the relative Hessian. At fixed coupling and unbounded volume the last term remains extensive.

**A second derivation of the Hessian.** In an instantaneous orthonormal eigenbasis including the kernel, label the top $\lambda$ by zero. Write $G_{ik}=(\Gamma_r)_{ik}$ and $h_j(x,y)=\sum_{a=0}^{j-2}x^a y^{j-2-a}$. For $p_j=\operatorname{Tr}N^j$ one has
$$
 (p_j-\lambda^j)''
 =j\sum_{i,k>0}h_j(\lambda_i,\lambda_k)|G_{ik}|^2
  -2j\sum_{k>0}\frac{\lambda_k^{j-1}}{\lambda-\lambda_k}|G_{0k}|^2 .
                                                                    \tag{12}
$$
Indeed, multiplying out the traced power gives $p_j''=j\sum_{i,k}h_j(\lambda_i,\lambda_k)|G_{ik}|^2$. Cyclicity applies to the products with at least two Hilbert–Schmidt factors. The double sum is absolutely convergent. Differentiating the normalized simple eigenvector equation at this point in the phase with orthogonal derivative gives $\lambda'=G_{00}$ and $\lambda''=2\sum_{k>0}|G_{0k}|^2/(\lambda-\lambda_k)$. Subtracting the second derivative of $\lambda^j$ removes the $00$ term and replaces each top-to-rest power sum by $-\lambda_k^{j-1}/(\lambda-\lambda_k)$. No simplicity of any lower eigenvalue is needed. With $r_*=\max_{i>0}\lambda_i/\lambda$, (12) divided by $\lambda^j$ costs at most $Cj^2\delta^2 r_*^{j-2}$. Likewise $|(p_j-\lambda^j)'|/\lambda^j\le C j\delta r_*^{j-2}$ by Cauchy on the remaining diagonal, and $(p_j-\lambda^j)/\lambda^j\le C r_*^{j-2}$ by the Hilbert–Schmidt bound. The product rule for multiplication by $\lambda^{-j}$ again gives the required normalized estimate. This check is by the same author.

[Finite arithmetic](outside117plus.py) compares coefficient multiplication of a matrix polynomial with (12) after top subtraction at a repeated lower eigenvalue. Omitting the top-to-rest correction fails. This tests the algebra, without claiming independent verification of the analytic estimate.

**Range test.** Positivity of the pair kernel alone does not extend the exact-ratio Hessian estimate to arbitrary $B\delta$. For a fair sign $\sigma$, take $\phi_\sigma=(1,\sigma\sqrt q)$ at fixed $0<q<1$ and use two such signs with correlation $r$. The single mean feature matrix is $\operatorname{diag}(1,q)$. The pair mean of the tensor product of their two rank-one features splits into blocks
$$
 \begin{pmatrix}1&rq\\rq&q^2\end{pmatrix},\qquad
 q\begin{pmatrix}1&r\\r&1\end{pmatrix}.
$$
The shift in Hilbert–Schmidt norm is $2qr$. Both squared normalized single eigenfunctions are one, giving zero thermal derivative at the product. For small $r>0$ the top is at most $1+(rq)^2/(1-q^2)$ by the two-by-two formula, and the next is $q(1+r)$. Thus their ratio is at least $q(1+r/2)$. The defect $2\log\operatorname{Tr}R^B-\log\operatorname{Tr}R^{2B}$ for the top-normalized pair matrix is at least $\log\operatorname{Tr}R^B$, and the product defect is at most $4q^B$. At $r=B^{-1/2}$ the difference therefore exceeds every constant multiple of $B^2q^B(2qr)^2$ eventually. This example uses the same two single marginals throughout. It is outside the Wilson conditional specification.
