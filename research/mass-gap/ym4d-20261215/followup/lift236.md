# FL236. An invertible comparison for the signed Wilson response

28 December 2026 UTC. Use [SB235](bianchi235.md) and its $h,J,Z,\mathcal A,\mathcal R_m,W,a_m,e_m,\Xi$ on the same isotropic pure SU(2) Wilson law. Take growing four-tori or pinned four-cubes with all incident faces, completing pure pin faces as there. Let $N$ count the vertices and take $\beta\ge1$. The scalars $t,u$ and force $F$ below have local meanings distinct from the update threshold, scalar resolvent and deficit of RG233. Require $N/\log\beta\to\infty$ for the moving test below, in particular at physical sizes with $\beta\asymp\log m$. No upper bound on $N$ is required. Section 3 recovers the entire signed test by a divergence of degree $O(\sqrt\beta\log\beta)$, to arbitrarily high inverse powers of $\beta$.

For $0<\alpha\le1$ define
$$
 t=|h|^2/N,\qquad
 \mathcal A_\alpha=\mathcal A+\alpha(t I-hh^*/N).
$$
The added matrix is positive semidefinite, gauge equivariant, zero at identity links and annihilates $h$. It depends on the whole field. This keeps $\mathcal A_\alpha h=JJ^*h$ exactly. Let $\mathcal R_m^\alpha$ replace only the operator in the signed test.

* For each fixed $p>0$ and all sufficiently large sizes depending on $p$, every vector $z$ in the entire [CF234](field234.md) Hodge band through $\beta$ satisfies
$$
 E\big[\|\mathcal A_\alpha^{-1}\|_{\rm op}^p |z|^2\big]
        \le C_p(\beta/\alpha)^p\|z\|^2.                         \tag{1}
$$
Restricting to $\lambda_{\min}(\mathcal A_\alpha)<c\alpha/\beta$ improves the right side by a factor $C_p e^{-c'N}$.
* On the [HH234](horizontal234.md) sequences, take $\alpha\to0$ with $1/\alpha$ at most polynomial in $\beta$, for instance $\alpha=1/\log(2+\beta)$. For every fixed smooth $f$ on $[0,128]$,
$$
 \mathcal R_m^\alpha(f)=-\Xi(f)-f(0)e_m+o_f(1+a_m).
                                                                    \tag{2}
$$
For fixed smooth $\chi$ supported in $[0,1]$ on the positive half-line,
$$
 \mathcal R_m^\alpha\big(\chi(\beta s/(c\alpha))\big)=o(1).       \tag{3}
$$
Here the small absolute $c$ can be taken as in (1). Equation (3) uses the original resolvent. For the projection of its unweighted gradient onto the Hodge band through $\beta$, followed by the deterministic weights, it even holds for arbitrary measurable multipliers of modulus at most one supported there.

Thus for a nonincreasing $\chi$ equal to one through $1/2$ and zero from one on, and any fixed $0<\epsilon<1$, the multiplier
$$
             \chi(s/\epsilon)-\chi(\beta s/(c\alpha))
$$
is eventually supported in $[c\alpha/(2\beta),\epsilon]$ and still gives $-\Xi(\chi_\epsilon)-e_m+o_\epsilon(1+a_m)$. This different auxiliary operator removes the exact kernel in [FK235](kernel235.md) while preserving every fixed smooth limit. There is no claim of a lower spectral bound on the unmodified operator.

## 1. A force bound uniform in the Hodge band

All pointwise norms here sum their indicated components. Put $F=J^*h=\nabla V$ and $u=|F|^2/N$. We have $t\le24$ since each of at most $6N$ faces contributes at most four. Decompose $Y=b h+y$ where $y\perp h$, unless $h=0$ when the lower below is immediate. For $E_Y=\langle Y,\mathcal A_\alpha Y\rangle$,
$$
 E_Y\ge |J^*Y|^2+\alpha t |y|^2,\qquad
 |b|^2|F|^2\le 2|J^*Y|^2+48 |y|^2,\qquad u\le24t.
$$
Multiplying the middle inequality by $t$ gives
$$
 \lambda_{\min}(\mathcal A_\alpha)\ge\alpha u/72.              \tag{4}
$$
The factor $72$ follows by bounding $u |Y|^2$ by $48 |J^*Y|^2+72t |y|^2$.

Choose $L\ge c_*N$ interior target links on a fixed sufficiently spaced grid. Their incident plaquette sets and the links in these sets are disjoint. For each choose one opposite link $j$ in one incident face. Condition on all other links. In left multiplication coordinates the target force is a fixed vector plus the imaginary part of a quaternion obtained by an isometry of the selected link. This follows by starting each face word at the target and traversing that edge positively. The conditional law of this quaternion is a Haar tilt of strength at most $6\beta$. If the force norm is at most $2\eta/\sqrt\beta$, some imaginary coordinate of modulus at most $1/\sqrt3$ lies in its prescribed interval of length $4\eta/\sqrt\beta$. Intersect with $[-1/\sqrt3,1/\sqrt3]$ and use the three polar strips of CF234 (2). The conditional cost with scalar multiplier $w$ is at most
$$
 C\eta\big(E_j |w|^2+\beta^{-1}E_j |d_j w|^2\big),             \tag{5}
$$
with $d_j$ the three ordinary derivatives in an orthonormal frame.

Take a mask per target equal to one through $\eta/\sqrt\beta$ in force norm, decreasing linearly to zero at twice this value. Their sum $S$ satisfies CF234 (3) with $Z$ there replaced by $S$, since each force reads a bounded number of links with uniformly bounded derivative and these supports are disjoint. Thus for every band vector
$$
 E[1_{\{u<c_0/\beta\}}|z|^2]\le C e^{-c'N}\|z\|^2             \tag{6}
$$
for small fixed $c_0>0$. To see the iteration directly, normalize $\|z\|=1$ and let $M(r)$ be the supremum over such vectors of $E e^{rS}|z|^2$. The Hodge localization identity applied to $w=e^{rS/2}z$ bounds $\|\nabla w\|^2$ by $C\beta(1+r^2 L/\eta^2)M(r)$. Indeed the band term uses $\|\mathcal H z\|\le\beta$ with $\mathcal H z$ still in the band, the potential has norm at most $2+24\beta$, and the cutoff cost is bounded by the squared derivative of $S$. Apply (5) to $|w|$ and sum to bound the derivative of each expectation by $C\eta L M(r)$ for $0\le r\le\eta$. Integrate and take the supremum, giving $M(r)\le e^{C\eta L r}$. Choose $\eta$ small and then $c_0<c_*\eta^2/2$. The event forces $S\ge L/2$, proving (6).

For inverse moments we also need the tail arbitrarily close to zero. For every fixed positive integer $k$ and all $L\ge4k$,
$$
 E[1_{\{u<c_* \eta^2/(2\beta)\}}|z|^2]\le C_k\eta^k\|z\|^2,
                      \qquad 0<\eta<1.                          \tag{7}
$$
We give details since (6) alone does not imply this. Trivialize the tangent components globally by invariant orthonormal link frames. Differentiate their scalar coordinates in any one of the three unit frame directions $X_j$ at each of a subset $T$ of at most $k$ selected links, once per link. For $D_T=\prod_{j\in T}X_j$,
$$
 \|D_T z\|+\beta^{-1/2}\|\nabla D_T z\|
              \le C_k\beta^{|T|/2}\|z\|.                        \tag{8}
$$
Here $\nabla$ is the product connection on the resulting vector of components. The band gives (8) at order zero by the Hodge form. In these frames $\nabla_{X_i}=X_i+\Gamma_i$ with constant bounded connection matrices acting only on that factor, and $\nabla_{X_i}X_i=0$. The scalar sum of squares commutes with $X_j$ by invariance of the round Laplacian. In the remaining rough operator terms the commutator differentiates only the same link frame derivatives or the coefficients $\beta X_i V$ of the drift. In $2+\beta B$ it differentiates the local face blocks. Consequently $[X_j,\mathcal H]$ costs at most $C\beta(\|\nabla w\|+\|w\|)$ on a field $w$. It uses only coefficients and first derivatives in the target neighborhood enlarged by a fixed radius. Choose the initial grid so another selected derivative commutes with that commutator.

Induct on $r=|T|$. The norm without $\nabla$ follows from the preceding order and $X_j=\nabla_{X_j}-\Gamma_j$. This bound applies to $\mathcal H z$ as well. Commute $\mathcal H$ through $D_T$. Each commutator costs $C_k\beta^{1+r/2}\|z\|$ by the preceding order on $D_{T\setminus\{j\}} z$. Hence $\|\mathcal H D_Tz\|\le C_k\beta^{1+r/2}\|z\|$. Pair with $D_Tz$ and use the potential bound to finish (8). The finite-volume band is smooth by ellipticity.

Apply (5) successively at $k$ distinct selected links to the scalar components of $z$ and their ordinary derivatives. Other target indicators do not read the differentiated link. The resulting integrals are bounded by (8) since each squared derivative costs a factor $\beta$ compensated in (5). Thus all $k$ tests being small costs $C_k\eta^k\|z\|^2$. The event in (7) has at least half the targets small. A uniform ordered sample of $k$ distinct targets then succeeds with probability at least $4^{-k}$. This proves (7). In particular $F\ne0$ almost surely, also directly by the single-link isometry. Integrating (7) with $k>4p$ gives the $2p$ moment of $(\beta u)^{-1}$ under $|z|^2$. Cauchy with (6) and the deterministic lower (4) prove (1) with $c=c_0/72$.

## 2. Dimension-independent perturbation of the signed test

For smooth $p$ on $[0,128]$, on the full field space,
$$
 \|p(\mathcal A_\alpha)-p(\mathcal A)\|_\#\le C_p\alpha,
 \qquad \|p(\mathcal A_\alpha)\|_\#\le C_p.                       \tag{9}
$$
Here the norm is the maximum row or column sum of $|K_{ij}|+\sup_\ell|X_\ell K_{ij}|$ in product frames, with the derivatives running over individual coordinates. This norm is submultiplicative. The constants need only finitely many derivatives of $p$.

Write $M=\mathcal A/64-I$, $M_0=M+\alpha t I/64$, $M_1=\mathcal A_\alpha/64-I$, all symmetric contractions. Each coordinate derivative has bounded operator norm by incidence and $|h|\le\sqrt{24N}$, $|X_\ell h|\le C$. For Chebyshev polynomials of either kind, the operator norms and first derivatives at all three matrices grow at most polynomially in the degree. This follows from the scalar bounds $1,n+1$ and the differentiated three-term recurrences as in SB235 §2. For $M$ and $M_0$ the same holds in $\#$ by range $O(1+n)$ with polynomially many entries per row or column. The scalar shift may depend on the entire configuration without enlarging matrix support.

Use the recurrence identity for two matrices
$$
 T_n(B)-T_n(C)=U_{n-1}(B)(B-C)+
   2\sum_{j=1}^{n-1} U_{n-1-j}(B)(B-C)T_j(C).
$$
This gives $\alpha$ times a polynomial bound in $\#$ for the difference at $M_0,M$. For $B=M_0,C=M_1$ the middle factor is $\alpha hh^*/(64N)$. Apply the identity first to $h$. The scalars $h^* T_j(M_1) h/N$ and their first derivatives grow polynomially by the operator bounds. The row sums for $M_0$ therefore give polynomial entrywise bounds on $T_n(M_1)h$ and its first derivatives. By symmetry the rank-one product $(M_0-M_1)T_j(M_1)$ now has $\#$ at most $\alpha$ times a polynomial in $j$, since there are $O(N)$ entries per row or column. Substituting into the identity proves the same for the difference. Summation against the rapidly decaying cosine coefficients of $p(64(1+\cos\theta))$ gives (9), by integrating by parts a fixed sufficiently large number of times.

Use (9) with $p(s)=(f(s)-f(0))/s$ in [SB235 (3)](bianchi235.md). Its identity holds for both operators. In the difference, the trace derivative on the matrix or $J^*$ costs $C_f\alpha W$ by the column bounds and $\sum |Z_i|\le C|v|^2$. When it hits $Z$, besides a term of the same type it gives sums of $|v_i||L_{kj}|$ over incident face links $i,k$ and traced coordinate $j$. Cauchy with the absolute matrix entries as weights costs $C_f\alpha\sqrt W\|L\|$ by bounded incidence and (9). Thus
$$
 |\mathcal R_m^\alpha(f)-\mathcal R_m(f)|
                  \le C_f\alpha(1+\sqrt{a_m}).
$$
This proves (2).

For (3), (9) gives a polynomial in $\beta/\alpha$ bounding the entries of the filtered $h$. The filter vanishes off the event in (6). By [CF234 §3](field234.md) the squared mass of $v$ on it is at most $C(e^{-c'N}+m^{-1/2})D$, absorbing the deterministic weights and using $W\asymp D$. This suffices even after multiplying by $\beta$ and the polynomial. For the band projection use (6) alone and the bound $\sqrt{24N}$ for arbitrary bounded filters on $h$.

## 3. A moving polynomial capturing the entire signed term

Take $\alpha=1$ in this section, independently of (2). For any fixed $K>0$ put
$$
 a=c/\beta,\quad x(s)=(2s-128-a)/(128-a),\quad
 n=\lceil C_K\sqrt\beta\log(2+\beta)\rceil,\quad
 r_n(s)=T_n(x(s))/T_n(x(0)),\qquad p_n(s)=(1-r_n(s))/s.
$$
Then with $C_K$ sufficiently large on the original HH234 sequences,
$$
 \frac\beta W E\left|\langle h,r_n(\mathcal A_1)Z\rangle\right|
       =O_K(\beta^{-K}),\qquad
 \mathcal R_m(1)=
 \frac1W E\operatorname{div}\big(J^*p_n(\mathcal A_1)Z\big)
       +O_K(\beta^{-K}).                                         \tag{10}
$$
The degree refers to the matrix polynomial. The divergence includes all derivatives of its field-dependent matrix.

In fact $|T_n(x(0))|\ge e^{c_1 n/\sqrt\beta}/2$ by the hyperbolic cosine formula, and $|r_n|\le1$ on $[0,128]$. Off (6) both $x(\mathcal A_1)$ and $x(\mathcal A+t I)$ are symmetric contractions by (4) and $24t\ge u$. Applying the two-matrix argument in §2 to these two contractions bounds $T_n(x(\mathcal A_1))h$ entrywise by a polynomial in $n$, independently of volume. Dividing gives the required decay there. On (6) expand $r_n$ in the unshifted Chebyshev basis on $[0,128]$. Its at most $n+1$ coefficients have modulus at most two, so the entrywise bound is polynomial also on this event. Its mass under $|v|^2$ absorbs every fixed polynomial as in (3). Use $\sum_i |Z_i|\le C|v|^2$ and then SB235 (3) to prove (10).

The dependence in (10) beyond distance $O(n)$ can be specified explicitly. On applying the polynomial to $Z$, each occurrence of $hh^*/N$ takes an average over the full field. Expansion into words thus uses local applications of $\mathcal A$ and the scalars $h^*\mathcal A^j h/N$ and $h^*\mathcal A^jZ/N$ for $0\le j\le n$, including $t$. No spatial independence or estimate on the differentiated averages is implied. In particular a scalar shift alone would change $\mathcal A h$ and invalidate the divergence identity.

**Decision.** Test the shrinking interval above (3), using (10) with all derivative terms. The weight $e_m$ can still be supplied there. A lower spectral bound on this modified four-dimensional operator does not imply a physical transfer estimate for all waits, an unselected simple vacuum or nonzero total matching. Reused the searches and conventions of SB235 and CF234. The forward identity in Simon Catterall and Anosh Joseph [§2.7, p. 10, (41)–(42)](https://arxiv.org/pdf/1108.1503#page=10) concerns the separate supersymmetric discretization. The exact cancellation used here is SB235 §1. Searches for Wilson Hodge inverse moments and Wilson face Chebyshev on main de138ed5e845d9bce916d6c91d4e20b413fc55f6 and open PRs gave no hits. Targeted searches on Wilson harmonic two-forms, random covariant Laplacian lower bounds and positive matrix updates supplied no external premise. [Finite controls](lift236.py). Same-family working argument only.
