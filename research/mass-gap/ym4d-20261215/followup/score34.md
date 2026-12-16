# SG34. Projected gradients of the whole slow band and relative Ritz error

16 December 2026 UTC. Exploratory, OpenAI GPT-6.3 Astra at max. Use ordinary isotropic Wilson SU(2), $\beta\ge1$, a finite spatial torus of periods at least four with $N$ spatial links and infinite stationary time. All estimates are simultaneous on the indicated spaces. No bound on a heat trace, degree of a slow eigenfunction, low-state multiplicity or coupling window enters.

Use the temporal-gauge chain of [CF22](alternative22.md) and [KT28](kinetic28.md). Write $T=MKM$ on probability Haar, $M$ the spatial half weight, $K(x,y)=\exp(\beta\sum_i x_i\cdot y_i)$ on unit quaternions. Constants independent of $x,y$ are absorbed. For its positive unit Perron function $\psi$, set $\pi=\psi^2$, $h=M\psi$. The stationary Markov operator $P$ on $L^2(\pi)$ has row
$$
 p_x(y)=K(x,y)h(y)/(Kh)(x).
$$
The exponential series gives positivity in operator order, and the strictly positive smooth kernel gives a simple top at 1 and strict separation at each fixed cutoff. The top is gauge invariant by uniqueness. The physical transfer is the restriction to gauge invariants, equivalently gauge projection on each step there. We use the full temporal-gauge chain for differentiation. Restricting its results to invariant or flat-neutral vectors preserves the true normalization. Let $\nabla$ use orthonormal invariant frames and
$$
 A(f)=\langle f,(1-P)(1+P)^{-1}f\rangle_\pi .
$$
All inverse gaps act on centered vectors. Norms without subscripts refer to $\pi$.

## 1. A cancellation and two projected bounds

Let $H(x)=\operatorname{Cov}_{p_x}(\nabla_x\log K(x,Y))$. For every unit $f$ in the actual spectral band $[r,1]$, $0<r\le1$,
$$
 \int \nabla f^*(H+\beta I)^{-1}\nabla f\,d\pi
 \le (1-r)/r .                                                   \tag{SG34.1}
$$
For two bounds without $H$, write $V_{\le w}$ for the span of quaternion-coordinate monomials with link degrees $m_i$ satisfying $\sum_i(m_i^2+12\beta m_i)\le w$. Write $\Pi_w$ for successive orthogonal increments in **true** $L^2(\pi)$ including $w=0$, applied componentwise. For every smooth $f$,
$$
 \sum_w \frac{\|\Pi_w\nabla f\|^2}{\beta+w}\le117 A(f).          \tag{SG34.2}
$$
In particular the projection through all monomials on at most $q$ links of degree at most $d$ per link costs at most $117[\beta+q(d^2+12\beta d)]A(f)$ in squared gradient norm. The number and locations of the monomials are unrestricted. If $f$ is such a polynomial this is a full gradient bound since invariant derivatives preserve link degree. Compare [B24.6](boundary24.md), with cost of order $q(d+\beta\sqrt{\binom{d+4}4})^2$. B24.4 already proved the spatial action transfer floor.

For **any** fixed ordering of all links, $\mathcal F_i=\sigma(X_1,\ldots,X_i)$, $\mathcal F_0$ trivial, and $L=\beta\log(2\beta)+\log(2N)$, one has
$$
 \sum_i\|\mathbb E[\nabla_i f\mid\mathcal F_{i-1}]\|^2\le60\beta A(f),
 \qquad
 \sum_i\|\mathbb E[\nabla_i f\mid\mathcal F_i]\|^2\le C L^2(1-r).   \tag{SG34.3}
$$
The first holds for all smooth $f$, the second for every unit band vector with $r\ge1/2$. These are squared norms of projected gradients. The projections allow arbitrary dependence on the exposed links, including the current one in the second bound. For $r=e^{-aE}$ with fixed $E$ and $aL^2\to0$ the second sum vanishes, even for the worst ordering. Neither projection differentiates a conditional mean of $f$.

### Score identities

Take real fields first and extend the quadratic estimates by real and imaginary parts. For a smooth tangent field $b(X)$ let $S_t$ be the unscaled adjoint divergence in the full path law on slice $t$ as in [SC33 §3](scalar33.md), $D^*b$ its conditional mean given the slice, the adjoint of $\nabla$ under $\pi$. The two neighbors $Y,Z$ of $X$ are conditionally independent with row $p_X$. Thus
$$
 S_0=D^*b-b\cdot\nabla_x\log[p_x(Y)p_x(Z)]|_{x=X}.
$$
With tangent vectors embedded in the ambient quaternion spaces, integration by parts gives
$\mathbb E S_0S_1=-\beta\mathbb E[b(X)\cdot b(Y)]$
from the mixed crossing Hessian. At larger lags the covariance vanishes. Applying SC33.8 in unscaled units, or taking alternating sums against $f(X_t)$, gives
$$
 |\langle b,\nabla f\rangle|^2\le A(f)B(b),\qquad
 B(b)=\|D^*b\|^2+2\int b^*H b\,d\pi+2\beta\mathbb E[b(X)\cdot b(Y)].
$$
Indeed only equal-time pairs contribute to the mixed sum by integration by parts, and $1+2\sum_{k\ge1}(-s)^k=(1-s)/(1+s)$ on the centered transfer spectrum. Duality bounds $\langle D^*b,(1+P)(1-P)^{-1}D^*b\rangle$ by $B(b)$. Cancel $\|D^*b\|^2$ and divide by two to get
$$
 \langle D^*b,P(1-P)^{-1}D^*b\rangle
 \le\int b^*(H+\beta I)b\,d\pi.
$$
Pair $D^*b$ with the centered part of $f$ by spectral Cauchy, costing at most $(1-r)/r$ in squared norm, then optimize over $b$. This proves (SG34.1). The metric is controlled by $10\beta I+\frac12\operatorname{Hess}\log\pi$ in operator order, since $\log\psi=\log M+\log Kh+\mathrm{const}$, $\operatorname{Hess}\log Kh=H-\beta\operatorname{diag}_i(\mathbb E[x_i\cdot Y_i\mid x]I_3)$ and $\|\operatorname{Hess}\log M\|\le8\beta$ by incidence. Large positive Hessians still matter.

For the other bounds fix one invariant unit generator on each link, denoted $D_i$, so the derivatives commute. Take $b_i$ in these directions. A further integration by parts gives
$$
 B(b)\le20\beta\|b\|^2+\sum_{i,j}\mathbb E[(D_i b_j)(D_j b_i)].  \tag{4}
$$
Indeed in $\mathbb E S_0^2$ the second derivatives of the field cancel upon moving one derivative back. The other term is minus the log density Hessian on $b,b$ with both neighbors fixed. Along geodesics with speeds $b_i$ the absolute spatial term is at most $\beta\sum_p(\sum_{i\in p}|b_i|)^2\le16\beta|b|^2$, the crossings cost $2\beta|b|^2$, and the lag-one term costs $2\beta\|b\|^2$.

### Weighted polynomial estimate

We show for a scalar polynomial $u$ that
$$
 \sum_i\|D_i u\|^2\le39\sum_w w\|\Pi_w u\|^2.                    \tag{5}
$$
Color spatial links in at most 13 classes avoiding common spatial faces, as in B24.6. Given $Y,Z$ and all other central links, a class has a product of densities proportional to $e^{v_i\cdot x_i}$ with $|v_i|\le6\beta$. Disintegrate Haar on each generator circle (equivalently average over a uniform rotation before weighting). Choosing an angular origin, each conditional angle has density proportional to $e^{t\cos\theta}$, $0\le t\le6\beta$.

Here is the one-angle estimate. Split even and odd functions into $\sin^\epsilon\theta\,p_n(\cos\theta)$, $\epsilon=0,1$, with $p_n$ the monic orthogonal polynomials in the corresponding induced weight including the sine square when $\epsilon=1$. Put $j=n+\epsilon$ and write $b_n$ for the next coefficient of $p_n$, $b_0=0$. Multiplication by $\cos\theta$ has diagonal $b_n-b_{n+1}$, so $|b_n-b_{n+1}|\le1$ and $|b_n|\le n$. The positive operator $-\partial_\theta^2+t\sin\theta\,\partial_\theta$ is tridiagonal in each parity by symmetry and degree. Its diagonal is
$$
 j^2+t[(j-1)b_n-j b_{n+1}]\le j^2+2tj .
$$
Indeed the drift on $\sin^\epsilon\theta\,x^n$ with $x=\cos\theta$ gives $t\sin^\epsilon\theta(jx^{n+1}-nx^{n-1})$. In an orthonormal basis each off-diagonal contribution in the quadratic form costs at most the sum of its two diagonal contributions by positivity. Thus the form costs at most three times the diagonal. Tensor the bases and sum over the active angles to get the bound with weight $3\sum_i(j_i^2+12\beta j_i)$ on each coefficient square.

For each threshold $w$, the conditional squared tail above $w$ is a best-approximation error. Every restriction of a polynomial in $V_{\le w}$ lies below that threshold, since on each orbit the trigonometric degree is at most the link degree. Thus the mean conditional tail is bounded by the actual global tail $\sum_{z>w}\|\Pi_z u\|^2$. Integrate in $w\ge0$ and sum the 13 classes to prove (5). This avoids any claim of orthogonality of different link monomials under $\pi$.

Bound the last sum of (4) by $\sum_{i,j}\|D_i b_j\|^2$. Apply (5) to polynomial fields and optimize the score test separately for each of three frame directions over every finite degree range. This gives (SG34.2) by monotone convergence.

### Ordered fields

If $b_i$ is $\mathcal F_i$-measurable, the last sum of (4) is just $\sum_i\|D_i b_i\|^2$. For $\mathcal F_{i-1}$ fields it vanishes, giving the first of (SG34.3) by projection and smooth density. For the second, let $g=P^{-1}f$ on the stated band, $u_i=\mathbb E[D_i Pg\mid\mathcal F_i]$. Exact row differentiation gives
$$
 D_i Pg(X)=\tfrac{\beta}{2}\mathbb E[(g(Y)-g(Z))\,D_i X_i\cdot(Y_i-Z_i)\mid X].
$$
At fixed past, the joint law of current link $x$, future and two neighbors has density $e^{v\cdot x}\,dx\,d\mu$ up to normalization, where $\mu$ does not depend on $x$ and $|v|\le6\beta$. Thus $u_i$ is a ratio with denominator $W(x)=\int e^{v\cdot x}d\mu$. In the numerator alone truncate the exponential at degree $d-1$ for $d=\lceil120\beta+\log(2N)\rceil$. The relative pointwise remainder is at most $e^{12\beta}(6e\beta/d)^d\le e^{-d}$. This gives a field $b_i=p_i/W$ of numerator degree at most $d$ and
$$
 \|u-b\|^2\le2N\beta^2e^{-2d}\langle g,(1-P^2)g\rangle\le C(1-r).
$$
The error follows by conditional Jensen on the same triple. These fields are smooth for smooth $g$, as all integrals are over compact spaces with positive denominators.

At fixed past the squared norm of $p_i/W$ uses weight $1/W$ on $p_i$, up to a constant. On polynomials of degree $\le d$ in this weight, the generator has imaginary eigenvalues of modulus at most $d$ by the circle action. Its Hermitian sum with its adjoint is the compression of $D_i\log W$, bounded by $6\beta$. In an orthonormal complex Schur basis the strict upper triangle therefore has norm at most $6\beta\lceil\log_2 m\rceil$ for dimension $m\le\binom{d+4}4$. Indeed pad by zeros to the next power of two and take upper-right halves recursively, a direct sum of rectangular compressions at each depth. Differentiating the denominator adds at most $6\beta$. Hence $\sum_i\|D_i b_i\|^2\le C L^2\|b\|^2$. Now
$\langle b,u\rangle=\langle b,(D_i f)_i\rangle$.
Apply (4) and the score inequality, use $\|u\|\le 2\|u-b\|+C L\sqrt{A(f)}$ and sum the three frames. This proves (SG34.3).

More generally choose any sets $S_i$ of other links. Replace the two conditioning records by $X_{S_i}$ and $X_{S_i\cup\{i\}}$ respectively. Multiply both bounds by the chromatic number of the graph joining $i,j$ when $j\in S_i$ **and** $i\in S_j$. Indeed test one color at a time. Every off-diagonal summand of (4) still vanishes because one derivative is zero. The one-link argument uses only that the fixed record outside $i$ omits $i$, so it applies unchanged. For neighborhoods of radius $R$ the cost is $O((1+R)^3)$ independently of the spatial volume. For the original ordering, vanishing of the second sum forces a smooth function to be constant. Its last derivative vanishes exactly, eliminating that variable, and descending induction eliminates all earlier links. This gives injectivity on centered functions without a quantitative lower bound.

## 2. A common rational space with relative low-spectrum control

A separate use of the same truncation retains the true small denominator in a Ritz estimate. For integer $d\ge120\beta+\log(2N)$ take $K_d$ to be the product of degree-$d$ Taylor polynomials for each crossing exponential. Set
$$
 Q=K_d h,\quad U=\{p/Q:\deg_i p\le d\ \text{for every link}\},
 \quad J=I-\operatorname{proj}^{\pi}_U,\quad \eta=4Ne^{-d}.
$$
Here $Q$ is strictly positive, in the numerator polynomial space, and gauge and flat invariant. The projections commute with these symmetries. Then
$$
 \|JPg\|^2\le\eta^2\langle g,(1-P^2)g\rangle,\qquad
 \sup_{\substack{f\in U^\perp\\\|f\|=1}}\langle f,(1-P)^{-1}f\rangle
 \le1+\eta+2\eta^2.                                            \tag{SG34.6}
$$
For ordered eigenvalues of $P$ and its true compression to $U$ (or both restricted to the same indicated symmetry sector),
$$
 1-r_j\le 1-r_{U,j}\le (1+3\eta^2)(1-r_j)
 \quad\text{whenever }r_j\ge1/2.                              \tag{SG34.7}
$$

Indeed $\Delta=\|K_d/K-1\|_\infty\le2Ne^{-d}\le1/2$ by the preceding Taylor bound and multiplication (the displayed cutoff makes $Ne^{-d}\le e^{-120}$). Approximate $Pg$ by $K_d(hg)/Q$ in $U$. Subtract $Pg(x)$ from $g(y)$ **before** taking the remainder. The absolute error is bounded by $\Delta/(1-\Delta)$ times the row standard deviation. Integrate to prove the first part of (SG34.6). By adjunction, $\|Pf\|\le\eta$ and $\langle f,P^2(1-P^2)^{-1}f\rangle\le\eta^2$ for unit $f\perp U$, automatically centered. Use $s/(1-s)\le s+2s^2/(1-s^2)$.

For each unit $f$ in $[r,1]$ with $r\ge1/2$, insert $g=P^{-1}f$ to obtain $\|Jf\|^2\le\eta^2(1-r^2)/r^2$. The projection $u=(I-J)f$ preserves dimension on that band. Since $P\ge r|f\rangle\langle f|$, its Ritz quotient at $u$ is at least $r\|u\|^2$. Min-max in both directions gives (SG34.7). Unlike the additive approximation of [AL26S](alpoge26-spectrum.md), this relative estimate reads the **actual** Perron moments in $Q$ and the true compressed form. It is not an explicit finite certificate. All link interactions remain in $U$, of exponential dimension.

## 3. Controls and open cost

For the scalar Gaussian crossing $e^{\beta xy}$ with stationary correlation $s$ and variance $s/[\beta(1-s^2)]$, $H=\beta s$. The normalized first chaos saturates (SG34.1) since its derivative square is $\beta(1-s^2)/s$. Taking $s=1-a^2$ gives physical energy tending to zero. The polynomial estimate likewise allows gradients in a large degree tail, and the ordered estimate omits dependence on later links. Even exact relative Ritz comparison is compatible with a vanishing gap. The next task is a lower bound on the projected gradient of a matched slow witness or control of the full retained space. A lower bound for the raw gradient alone does not give either. No continuum construction, vacuum uniqueness or physical edge follows.

The [finite failure tests](score34.py) include a four-state reversible control with true gap $2^{-48}$, a persistent sign and a resampled bit. Its perturbed positive rank-two kernel has pointwise relative error below $1/20$. In the odd sector the Ritz gap divided by the true gap is below $1+10^{-10}$ with the common row denominator and exceeds $10^{10}$ without it. This tests the comparison argument on an abstract kernel.

Search and scope. Compared [KB27](kinetic27.md) (auxiliary slices), KT28 (stationary windows), CF22 (prescribed directions), B24, SC33 and AL26S. Open-PR searches for Wilson transfer Fisher, gradient and stochastic quantization returned the October recovery #10172 for the gradient query. Targeted literature searches included conditional covariance ([Pierre Del Moral](https://arxiv.org/abs/2504.18822)) and weighted Bernstein estimates ([Andrii Bondarenko and Sergey Tikhonov](https://doi.org/10.4171/JEMS/661)). Both derivative estimates used here were derived above. No external weak-coupling estimate or priority claim. Same-family work pending independent verification.

The integrating lead, also OpenAI GPT-6.3 Astra at max, read the argument and reran `python3 -E score34.py` with SymPy. This is a same-family check only.
