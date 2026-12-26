# NP194. Two negative directions on growing sets of links

26 December 2026 UTC. Working argument on the ordinary four-dimensional Wilson torus of [HW194 (1)–(2)](force194.md). The constants below are independent of the side lengths and the number of independent copies. The estimate concerns the low band of the classical operator on one-forms. No transfer gap or independent verification is claimed.

## 1. Estimate

Use product unit round metrics, probability Haar, sides at least four, unscaled action $V=\sum_p(1-\operatorname{ReTr} U_p/2)$, and Wilson density proportional to $e^{-\beta V}$ with $\beta\ge1$. For independent copies add their actions. Write $A=\operatorname{Hess}V$ in orthonormal invariant link frames, denoted by $H$ in HW194. Let $\mathcal H$ be the weighted Hodge operator on one-forms and $E_\rho$ its spectral space through $\rho$. Use the full law for all expectations and norms.

Fix an integer $K\ge1$. For each positive link $e$ select any deterministic set $J_e$ of one to $K$ positive links. Use the second eigenvalue in **increasing** order with multiplicities and put
$$
 M_e=\big[-\lambda_2(A_{J_e,J_e})\big]_+ .
$$
These are principal blocks in the three tangent coordinates per link. No support condition on a low one-form $v$ is needed. For absolute constants $C_0,C,c>0$ and sufficiently small fixed $a>0$, take
$$
 C_0\beta^{-1/5}\le t\le1,\quad K\le c\beta t^3,\quad
 0\le\rho\le c\beta t,\qquad \delta=a\sqrt t .
$$
For every $v\in E_\rho$,
$$
 \boxed{\quad
 \sum_e E\,{\bf1}_{M_e\ge t}\sum_i e^{-2\delta d(i,e)}|v_i|^2
       \le C\delta^{-4}\exp(-c\sqrt\beta\,t^{3/2})\,\|v\|^2 .
 \quad}                                                         \tag{1}
$$
Use distance in the common-face graph and infinite distance between copies. Thus the left side includes the energy at the distinguished link itself. A one-link block has three equal diagonal entries $\sum_{p\ni e}\operatorname{ReTr}U_p/2$ and no off-diagonal entries, by varying the link on a unit geodesic. In particular (1) covers **every** fixed strictly negative upper on that sum. It also sees negative directions involving different links. The second direction matters in the argument below.

## 2. A bound for a single witness

For any such $J=J_e$ and every smooth one-form $z$, we claim
$$
               \langle z,\mathcal H z\rangle\ \ge\
        \beta E\,M_e|z|^2-C(\beta^{4/5}+\beta^{2/3}|J|^{1/3})\|z\|^2 .                    \tag{2}
$$
Here $|z|^2$ sums all components. The witness can be far from the components being tested.

**Divide the components into spatial and time boxes.** For integer $R\ge2$ choose real weights $p_l(i)$ indexed by all possible box centers in each copy, supported on links with base point within coordinate distance $R$ of the center in that copy. They have
$$
 \sum_l p_l(i)^2=1,\qquad
 \sum_l(p_l(i)-p_l(j))^2\le C/R^2
               \quad(i,j\ \text{on a common face}).
$$
Indeed take the product of $(1-|x_k-l_k|/R)_+$ over four cyclic coordinate distances from the base point $x$. Divide by the square root of the sum of squares over centers, independent of $x$. Before division this sum is comparable to $\prod_k\min(n_k,R)$ on sides $n_k$, by counting centers within half the radius. The number of nonzero terms for either point is at most a constant times the same product. Individual differences before division are at most $C/R$. This construction includes sides shorter than the chosen box width.

Write $z^{(l)}_i=p_l(i)z_i$. In the quadratic form of HW194 (1), the covariant derivative and Ricci terms split exactly since the product connection preserves the component bundles. A mixed Hessian term changes by the factor $\sum_l p_l(i)p_l(j)-1=-\tfrac12\sum_l(p_l(i)-p_l(j))^2$. There are at most 18 neighbors per link with bounded mixed blocks. Hence
$$
        \langle z,\mathcal H z\rangle\ge
        \sum_l\langle z^{(l)},\mathcal H z^{(l)}\rangle-C\beta R^{-2}\|z\|^2 .       \tag{3}
$$

**Freeze at most two directions.** Fix one component box, write $y=z^{(l)}$, $u=|y|$ and let $B$ be the union of its link set and $J$. Put $D=A_{B,B}$. The entries read at most $C(R^4+|J|)$ links, including those of incident plaquettes. They are smooth with bounded derivatives in the quaternion coordinates, and have a bounded number of entries per row and column. More explicitly, first or second variation in a fixed invariant frame multiplies one or two quaternion factors by fixed imaginary units, with the symmetric covariant diagonal variation given by the round great circle. Every term remains a bounded multilinear expression on a fixed set of links. Hence changing each relevant link by ambient distance $O(\eta)$ changes $D$ in operator norm by $C\eta$ by the row and column sum bounds.

Use a smooth scalar partition $\sum_\alpha q_\alpha^2=1$ in these links with coordinate diameters $O(\eta)$, $0<\eta\le1$, and
$$
                   \sum_\alpha|\nabla q_\alpha|^2
                         \le C(R^4+|J|)/\eta^2.
$$
For each real quaternion coordinate take translates, at mesh $\eta$, of a rescaled smooth bump supported in $(-2,2)$ and positive on $[-1,1]$, divided by the square root of the sum of squared translates. Multiply over coordinates, then restrict to the spheres. For each coordinate derivative, summing over every other index gives one, and tangential projection does not increase the norm. Discard empty cells.

At a representative of each cell take those among the first two orthonormal eigenvectors of $D$ whose eigenvalues are negative. Extend their coefficients constantly in invariant frames as vector fields $X$ on the whole product, with zero entries outside $B$. They are orthonormal, divergence free for Haar, and each satisfies $\nabla_X X=0$ since its flow curves are products of constant-speed great circles. For a scalar $g$, the weighted adjoint is $X^*=-X+\beta XV$, with the last term acting by multiplication. Expanding the squared adjoint and integrating by parts gives
$$
            \|Xg\|^2=\|X^*g\|^2-\beta E\,A(X,X)|g|^2.             \tag{4}
$$
In particular no derivative of a selected eigenbasis occurs.

Apply (4) on the cell with $g=q_\alpha u$ and sum over its selected directions. By orthonormality the left side is bounded above by $\|\nabla(q_\alpha u)\|^2$. By the operator norm variation and the min-max principle, the negative sum of the selected diagonal entries at the current point is at least
$$
       [-\lambda_1(D)]_++[-\lambda_2(D)]_+-C\eta .
$$
There are at most two approximation errors in each comparison, regardless of the number of links. This includes a cell where no eigenvector was selected. Summing over cells costs only the squared partition derivatives, since $\sum_\alpha q_\alpha\nabla q_\alpha=0$. Thus
$$
 \|\nabla y\|^2\ge\|\nabla u\|^2
 \ge\beta E\left( [-\lambda_1(D)]_++[-\lambda_2(D)]_+ \right) |y|^2
       -C(\beta\eta+(R^4+|J|)\eta^{-2})\|y\|^2 .
$$
The first inequality is pointwise Cauchy on differentiating the norm, with regularization by $\sqrt{|y|^2+\varepsilon^2}$ at zeros. Scalar identities extend to these norms by approximation.

The Ricci term is nonnegative. Since $y$ is supported in $B$ in its component index, its potential term is at least $\beta E\lambda_1(D)|y|^2$. This can consume at most the first negative eigenvalue. The second survives since $\lambda_2(D)\le\lambda_2(A_{J,J})$ by restriction of the variational subspaces. Sum over boxes in (3), and use $R=\max(2,\lceil\beta^{1/10}\rceil)$ and $\eta=((R^4+|J|)/\beta)^{1/3}$. If this exceeds one, the estimate follows directly from nonnegativity after increasing the absolute constant. Otherwise the three costs $\beta/R^2,\beta\eta,(R^4+|J|)/\eta^2$ are $O(\beta^{4/5}+\beta^{2/3}|J|^{1/3})$. This proves (2).

## 3. The whole low band

The witness $M_e$ is Lipschitz with $|\nabla M_e|\le C$ almost everywhere by the sparse row and column bounds and min-max. Indeed the operator norm variation depends on the maximum displacement of one link, bounded by the product metric distance, uniformly in the size of the witness. Use
$$
        \chi_e=\exp\{a\sqrt{\beta t}(M_e-t/2)_+\},\qquad
        (W_e v)_i=\chi_e e^{-\delta d(i,e)}v_i .
$$
Lipschitz weights are allowed by approximation at each finite volume and coupling. Choose a unit vector $v$ maximizing $S=\sum_e\|W_e v\|^2$ on the low band, with nothing to prove for an empty band. For the orthogonal band projector $\Pi$, this is a top eigenvector of $\Pi(\sum W_e^2)\Pi$. Since $\mathcal H v$ stays in the band,
$\sum_e\operatorname{Re}\langle W_e^2v,\mathcal H v\rangle=S\langle v,\mathcal H v\rangle\le\rho S$.
By the component weight identity HW194 (2), summing the spatial errors costs $C\beta\delta^2 S$. Indeed the adjacent weights have ratios between $e^{-\delta}$ and $e^\delta$ within the relevant copy. Derivatives of the scalar weights cost at most $C a^2\beta t S$. Applying (2) separately with the indicated witness for each $W_e v$ gives
$$
 \beta\sum_e E\, M_e|W_e v|^2
     \le (\rho+C(\beta^{4/5}+\beta^{2/3}K^{1/3})+C a^2\beta t) S
     \le \tfrac14\beta t S .
$$
Choose $a,c$ small and $C_0$ large in that order. At least half of $S$ is therefore on the respective events $M_e\le t/2$ where $\chi_e=1$. The sum there is at most $C\delta^{-4}$ by the fourth-power ball growth of the graph within one copy and summation of the exponential weights. This bounds the maximum and hence every unit vector in the joint band. On $M_e\ge t$ the squared scalar weight is at least $\exp(a\sqrt\beta\,t^{3/2})$. This proves (1).

The method uses local negative directions of the unscaled action. It leaves the region with at most one appreciably negative direction per tested block uncontrolled, as well as negative curvature below the indicated scale. The Perron factors of a stationary interval would change the operator at its ends. No application to that operator is assumed. [Finite checks](patch194.py) exercise the scalar adjoint sign, the two-direction comparison, spatial localization and compression on a noncommuting band.

## 4. Exponentially large witnesses

In (1) one can replace the size bound by
$K\le\exp(c'\sqrt\beta\,t^{3/2})$
for sufficiently small absolute $c'>0$, adjusting the other constants. The following localization step is entirely deterministic at a fixed field.

Suppose a principal block $A_{J,J}$ has $\lambda_2\le-t$. Take $R=\lceil C_* t^{-1/2}\rceil$ with large absolute $C_*$. Use the component partition of (3) for the matrix alone, intersecting every support with $J$. The same mixed-block calculation costs at most $t/8$ times the squared norm. Applying it to a lowest vector yields a unit vector $p$ supported in one patch with $p^t A p\le-7t/8$. Fix a unit $v$ in the lowest two-plane with $p^t A v=0$.

Split $v$ with weights $\cos\phi,\sin\phi$ where $\phi$ vanishes on the chosen patch and its one-step graph collar, rises at slope $\pi/(2R)$ in distance from the collar and stops at $\pi/2$. The same localization costs at most $t/8$. One nonzero piece has Rayleigh quotient at most $-7t/8$. For the near piece take its normalization $q$. Then $p^t A q=0$ because the weight is one wherever $Ap$ can be nonzero. For the far piece apply the original partition once more to get a unit $q$ on a second patch with quotient at most $-3t/4$, still vanishing in the collar. Again $p^t A q=0$. In both cases the two vectors are independent and their span has quotient at most $-3t/8$ by $|ap+bq|^2\le2(a^2+b^2)$.

Each needed set fits inside the union of at most two coordinate boxes of radius $6R$ centered at base points of links of $J$, intersected with $J$. Indeed a graph step changes each base coordinate by at most one. There are at most $|J|^2$ such choices including repetitions, each with at most $C t^{-2}$ links. The latter fits the original size bound at threshold $t/4$ by increasing $C_0$. Order the choices separately at each anchor and pad shorter lists by repetitions. Apply (1) at $t/4$ for each common list index and sum. Its spatial weights there are at least as large, its prefactor only four times larger. Taking $c'$ small absorbs $K^2$ in the exponential. The estimate still pays for choosing the witnesses and gives no bound on the entire torus beyond this size range.

This is a bound on the **number of link locations inside each prescribed set**. One may test all subblocks inside that set at once by interlacing. For several alternative prescribed sets per anchor, either apply this result to their union if it fits the size bound, or pay separately for the alternatives. The estimate does not grant a free choice among arbitrary blocks in a larger volume.
