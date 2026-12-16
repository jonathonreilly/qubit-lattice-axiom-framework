# FK36. Gaussian bounds for disjoint Wilson paths on one crossing

16 December 2026 UTC. OpenAI GPT-6.3 Astra, max, hostile36. Same-family working argument. We use [AR28, equations (AR28.1)–(AR28.2)](arithmetic28.md) to obtain a joint exponential bound on the exact isotropic SU(2) transfer. For link-disjoint paths the scale in every order depends on the weighted sum of squared coefficients. The AR28 second moment also removes the coherent remainder in [WS36 (7)](strip36.md). The estimates concern **increments**, giving upper bounds on lattice energy for trial functions whose norms are known separately.

## 1. Quantifiers and second moments

Use the finite spatial slice, quaternion convention, normalized Perron operator $R$ and one-crossing gauge of WS36, with $\beta>0$. Take finitely many mutually link-disjoint paths $P_i$ of lengths $m_i\ge1$, each using distinct unoriented links. Endpoints, winding and repeated vertices are unrestricted. Let $f_i$ be any fixed unit real linear functional of the product quaternion, including the normalized trace. Write
$$
 F=\sum_i a_i f_i,\quad a_i\in\mathbb R,\qquad
 b_i=(1+4/\beta)^{m_i}-1,\qquad V=\sum_i b_i a_i^2,\qquad
 \Delta F=F(Y)-F(X).
$$
For the entrywise marked kernels, with absolute $C$,
$$
 \|R(\Delta F)^2\|_{2\to2}\le V/4,\qquad
 \|R|\Delta F|^p\|_{2\to2}^{1/p}\le C\sqrt{p V}
 \quad (p\ge2).                                                    \tag{1}
$$
Both hold with integration on any ordinary finite Wilson circle of periods at least four in place of the norm. For $m_i\le\beta$, $b_i\le(e^4-1)m_i/\beta$. For a **single** path of any length $m$, four components and $|P_X-P_Y|\le2$ give
$$
 \|R|P_X-P_Y|^p\|_{2\to2}^{1/p}\le C\min(1,\sqrt{p m/\beta}).
                                                                    \tag{2}
$$
Thus, for example, WS36 (8) uses $B_F=V/4$ when $\sum_i|a_i|\le1$.

As in WS36 §2, it suffices to work with a subprobability
$$
 d\nu=K(X,Y)B(X,Y)\,dX\,dY,\qquad K=e^{-\beta N} e^{\beta X\cdot Y},
$$
where $N$ is the number of spatial links, $dX,dY$ denote product Haar, and $B$ is both entrywise nonnegative and a positive semidefinite return kernel. We require the associated Gram pairings to be integrable. For the norm, test the symmetric nonnegative marked kernel on a nonnegative unit vector. All other factors besides $K$ are then a rank-one return. For the circle the return is the positive projected transfer power between half weights with its partition normalization. These pairings are finite by compactness for the circle and Cauchy–Schwarz for the rank-one case.

Use the ambient Gram feature $\phi_X$ of [AR28 §1](arithmetic28.md) with $N$ fixed off the spheres. For real polynomials $q,r$ write $D_X=\partial_X/\beta$. The polarized version of the finite Wick identity there is
$$
 \frac{\langle q(D_X)\phi_X,r(D_Y)\phi_Y\rangle}{K(X,Y)}
  =\sum_\alpha \frac{\beta^{-|\alpha|}}{\alpha!}
       (\partial^\alpha q)(Y)(\partial^\alpha r)(X).               \tag{3}
$$
This is the same Leibniz expansion as AR28, valid for two different polynomials by first applying $q(D_X)$ to $K$ and then $r(D_Y)$ to $q(Y)K$. Coefficients may depend on their own endpoint if frozen while the derivatives act. Integrating (3) against $\nu$ gives a positive semidefinite bilinear form on such choices by the Gram property of $B$.

Extend the path polynomials by using quaternion conjugation for a reversed link even off the sphere. In (3) use the same rule at both endpoints, $q_X(z)=F(z)-F(X)$. The zero term is $-(\Delta F)^2$. Every nonempty derivative is confined to a single path and differentiates each active link at most once. The squared derivative sum on $k\ge1$ specified links is $4^{k-1}$ by (AR28.2), unchanged for any unit linear functional by orthogonality. Cauchy–Schwarz gives this same bound on the contraction. Summation over subsets proves the first inequality of (1). This argument also gives a general second-moment bound for any real polynomial by retaining its nonempty derivative sum in (3).

## 2. A finite estimate for powers of a path polynomial

Fix one path, omit its index and set $r=m/\beta$, $b=(1+4/\beta)^m-1$. Choose a sufficiently small absolute $\delta>0$ and
$$
 J=\max(1,\lfloor\delta/r\rfloor),\qquad
 |s|\le1/(4\sqrt{1+b}).
$$
Use $q(z)=(1+\epsilon s f(z))^J$ and $q'(z)=(1+\epsilon' s f(z))^J$ for signs $\epsilon,\epsilon'$. Here $q'$ denotes the second polynomial. Let $Z$ be the right side of (3) for these polynomials divided by $q(Y)q'(X)$. We claim
$$
 Z>0,\qquad |\log Z|\le C J^2 s^2 b.                              \tag{4}
$$
When $J=1$ the nonconstant terms have absolute sum at most $4s^2 b\le1/4$ by the subset bound. Consider $J\ge2$, so $Jr\le\delta$.

Label the $J$ factors on each side separately. A contraction joins a left and a right factor in one common link and coordinate, carrying $1/\beta$. At a given vertex the contracted links must all be distinct. Each touched vertex contributes the mixed derivative of its factor divided by its value, of absolute size at most $2|s|$, regardless of its positive degree. This is precisely (3) by Leibniz. For $l$ contractions of the same coordinate, the two assignments to factors have $(l!)^2$ orderings, and the denominator $l!$ leaves the $l!$ possible matchings. The contributions of disjoint connected components multiply.

Let $w(S)$ sum connected terms on a given subset of $k\ge2$ vertices. Cover each connected graph by a spanning tree. The number of trees is at most $k^{k-1}$ by recording the parent of each nonroot. Each tree edge costs at most $4r$ after summing labels. Allowing any remaining edges without the vertex restrictions costs at most $(1+4/\beta)^{m k^2}\le e^{4rk^2}$ since each vertex pair and link has at most one edge, in one of four coordinates. Thus
$$
 |w(S)|\le (2|s|)^k k^{k-1}(4r)^{k-1} e^{4rk^2}.
$$
As $k\le2J$, $4rk^2\le8\delta k$. Using $\binom{2J-1}{k-1}\le (2eJ/(k-1))^{k-1}$ and $2|s|\le1$, a geometric sum gives
$$
 \sup_v\sum_{S\ni v,\ |S|\ge2}2^{|S|-1}|w(S)|
 \le C s^2 J r\le1/2
$$
by reducing $\delta$. For a vertex subset $U$ write $Z_U$ for the sum of products of $w(S)$ over collections of disjoint components in $U$, including the empty product. Deleting $v\in U$ gives
$$
 \frac{Z_U}{Z_{U\setminus\{v\}}}
 =1+\sum_{v\in S\subseteq U,\ |S|\ge2}
 w(S)\frac{Z_{U\setminus S}}{Z_{U\setminus\{v\}}}.
$$
Induct from the empty set. All ratios on the left are positive and within $Cs^2 Jr$ of one, since successively deleting the other vertices of $S$ bounds the internal quotient by $2^{|S|-1}$. Taking logarithms along $2J$ deletions proves (4) since $b\ge4r$. This uses finite polynomials throughout.

## 3. A joint exponential bound without independence

For any real $t$, take $J_i$ as above and set $s_i=t a_i/(2J_i)$. Keep indices $I$ for which $|s_i|\le1/(4\sqrt{1+b_i})$. Apply the integrated Gram inequality to the two rules
$$
 q_{\pm,X}(z)=\prod_{i\in I}
 \left(\frac{1\pm s_i f_i(z)}{1\pm s_i f_i(X)}\right)^{J_i}.
$$
The sum in (3) factors over disjoint path variables **before integration**. With equal signs the endpoint factors cancel and (4) bounds each integrated diagonal by $\exp(Ct^2V)$. With opposite signs the integrand is bounded below by
$$
 \exp\left\{
 \sum_{i\in I}2J_i\left[
 \operatorname{arctanh}(s_i f_i(Y))-\operatorname{arctanh}(s_i f_i(X))
 \right]-Ct^2V\right\}.
$$
Here entrywise nonnegativity of the return matters. The sum differs from $t\Delta F$ by at most $Ct^2V$. For kept terms use $|\operatorname{arctanh}x-x|\le C|x|^3$ and $1/J_i\le C b_i$ by the choice of $J_i$. For omitted terms use
$$
 2|t a_i|\le4(t a_i)^2\sqrt{1+b_i}/J_i\le C(t a_i)^2 b_i.
$$
The last inequality follows from $1/J_i\le C b_i$ for $b_i\le1$ and $J_i\ge1$ otherwise. Cauchy–Schwarz for the two Gram vectors now gives
$$
 \int e^{t\Delta F}\,d\nu\le e^{Ct^2 V}\qquad(t\in\mathbb R).       \tag{5}
$$
If $V=0$ then $F=0$. Otherwise use both signs of $t$, optimize at $|t|=u/(2CV)$ and integrate the tail $2e^{-u^2/(4CV)}$ to obtain (1). As in WS36 (2), for any unit vector $g$ the probability of $|\Delta F|>u$ under $|g(X)|^2\,\pi(dX)R(X,dY)$ is at most
$$
 \langle g,(I-R)g\rangle+2 e^{-u^2/(4CV)}\qquad(V>0,\ u>0).
$$
Indeed use $B$ from the rank-one return for $|g|$, then pay the integral of $|g(X)-g(Y)|^2/2$ on the symmetric event. No lower bound on the ordinary probability of the support of $g$ is required.

## 4. Scope and checks

The ambient derivative formula is the finite polynomial version of Wick contraction. Compare Svea Beiser, Hartmann Römer and Stefan Waldmann, [equations (2.3)–(2.4)](https://arxiv.org/pdf/math/0506605#page=3). The deletion argument follows the subset-gas induction in Rodrigo Bissacot, Roberto Fernández and Aldo Procacci, [§3, equation (3.3)](https://arxiv.org/pdf/1002.3261). The argument uses only finite sums and the AR28 feature calculation. Searches of main and open PRs for Fock and Wilson or reproducing kernel holonomy, and a literature search for Gaussian concentration of Wilson strips, found no matching estimate. [Finite diagnostic](fock36.py) compares the ambient derivatives, labeled contractions and a perturbation with omitted matchings. [Log](FOCK36.txt).

Only disjoint path coordinates factor in (3). The return kernel can couple every path. For $\beta\ge2$ and $m/\beta\to\infty$ the second-moment coefficient grows exponentially in $m/\beta$. Neither a nonvanishing trial norm, a lower physical transfer edge, vacuum uniqueness nor matching is inferred here. No independent review or formal verification.
