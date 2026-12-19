# BC86. A noisy separating plane with bounded total squared heat time

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working argument at 27cd68e208. Independent verification open. No framework inputs.

Fix a translation-invariant infinite Wilson Gibbs law in four dimensions, SU(2), probability Haar, plaquette exponent $\beta$ times the real half trace at fixed $0<\beta<\infty$. Use the two properties of this law asserted in [two-slab][two] (708), (733). The reflected halves $A,C$ excluding the tangential plane $X$ are iid given that entire plane. For either half, conditioning on $X$ and that half off increasing finite sets tends in $L^2$ to conditioning just on $X$. These inputs are from a draft. The proof below needs no rate in either property.

Let $B_j^+,B_j^-$ be the whole half-spaces starting at times $j,-j$ and pointing outward, $j\ge1$. On **any** nonempty finite set $D$ of $n$ spatial links in $X$ run independent unit three-sphere heat of common duration $t$, keeping the remaining plane exact. Call the resulting entire plane $Y$. Write
$$
             I_D(t,j)= I(B_j^+;B_j^-\mid Y).
$$
For every fixed $H<\infty$,
$$
 \boxed{\displaystyle
       I_D(t,j)=o(n t^2)
       \quad\text{as }j\to\infty,\quad t\downarrow0,\quad n t^2\le H.} \tag{1}
$$
The little-oh is uniform in the finite set. This includes $t=c/\sqrt n$ for any fixed $c>0$, with $n,j$ going to infinity arbitrarily slowly relative to one another. Compare the $O(n t^2)$ estimate from [NS75](noise75.md), using conditional independence before noise. The exterior here is given, unlike the finite-record experiment of [PL75](plane75.md).

## 1. Vanishing squared covariance at a clean cut

Use common invariant orthonormal frames. Write $a_i$ for the gradient on link $i$ of half the plane log action plus the first forward step interaction. Use $c_i$ for the reflected reading. These vectors are bounded and local. Put $m_i=E(a_i\mid X)$ and, on finite lists, set
$$
 \Sigma=\operatorname{Cov}(a\mid X),\qquad
 R_j=\operatorname{Cov}(E[a\mid X,B_j^+]\mid X).
$$
With block indices for the links,
$$
 \sum_k E\|\Sigma_{ik}\|_{\rm HS}^2<\infty,\qquad
 \lim_{j\to\infty}\sup_D
      \frac{E\operatorname{tr}(R_{j,D}^2)}{|D|}=0.                  \tag{2}
$$
Here and below the square follows restriction to $D$.

Indeed let $p$ be the conditional density of $X_D$ given every other original link. Put $S=\Delta_D p/p$. Its link summands are bounded by $C_\beta$, have zero conditional mean given all other links and use only incident plaquettes. Thus $E S^2\le C_\beta n$. Removing the two projections onto $(X,A)$ and $(X,C)$ and adding back the projection onto $X$ is an orthogonal projection by conditional independence. As in [VA67](variance67.md) it takes $S$ to
$$
                 2\sum_{i\in D}(a_i-m_i)\cdot(c_i-m_i).
$$
Its squared norm is $4E\operatorname{tr}(\Sigma_D^2)$. Apply this bound on increasing cubes, divide by the number of bases and first retain only fixed displacements. Stationarity and monotone convergence give the first assertion of (2), for each orientation.

For later use take **any** reading $G$ of the first half and its reflected counterpart $G'$ in the other, with $X$ always available. Put $R=\operatorname{Cov}(E[a\mid X,G]\mid X)$. We have $0\preceq R_D\preceq\Sigma_D$ and hence
$$
                 E\operatorname{tr} R_D^2
                     \le E\operatorname{tr}(R_D\Sigma_D).           \tag{3}
$$
The sum on the right restricted to distances $>b$ costs at most $C_\beta n$ times the square root of the maximal row tail in the first assertion of (2), by Cauchy and the bound on the full square. At distance $\le b$ the cost is at most $C_{\beta,b}\sum_{i\in D} E\operatorname{tr} R_{ii}$, by positivity of $R$ and bounded entries of $\Sigma$. For $B_j^+$ the diagonal means go to zero by (733) and stationarity. This proves (2). The trace comparison avoids assuming entrywise domination off the diagonal.

In fact at each fixed $D,j$,
$$
               I_D(t,j)=2t^2 E\operatorname{tr} R_{j,D}^2
                                      +O_{\beta,n}(t^3).           \tag{4}
$$
Write $h$ for the full likelihood after heating relative to the original law, identifying the displayed plane with the original coordinate $X$ in density formulas. Thus $h=H_t p/p$, where $H_t$ acts on $D$. The likelihood on any retained list is its clean conditional projection. By conditional independence, conditional information equals the divergence on $(X,B_j^+,B_j^-)$ minus the two divergences on one-side lists with $X$, plus that on $X$. Each divergence here compares heated and clean observations. At fixed $n$, $h=1+tS+O_{\beta,n}(t^2)$ uniformly by the bounded Wilson derivatives and density ratios. The quadratic terms of the four divergences leave half the squared norm of the doubly centered score projected on the joint list. This is (4). Its remainder alone is insufficient for (1).

## 2. Enlarge the readings before expanding the log

Tile the spatial bases by cubes of integer side $l\ge8$ with a common shift. In each half hide from its reading all links with bases in the interiors of those cubes, away from a two-base rim, at absolute temporal distances through $l$ from the plane. More precisely use the lower time endpoint in the reflected forward coordinates and hide levels $0,\ldots,l-1$, omitting $X$ throughout. Reveal all other half links as $G,G'$. For $j>l$ these readings include both required remote lists. Write $P$ for the unheated law and
$$
             h_G=E_P(h\mid X,G,G'),\qquad
             \mathcal C f=f-E_P(f\mid X,G)-E_P(f\mid X,G')
                                  +E_P(f\mid X)
$$
on this list. We will use
$$
 \log h_G=t S_G+\tfrac12 t^2 T_G+O_{\beta,l}(n t^3),\qquad
 S_G=E_P(S\mid X,G,G').                                           \tag{5}
$$
The coefficients are sums of bounded local functions of the retained links. Locality and bounds here can depend arbitrarily on $l$.

To verify (5), condition on $G,G'$ and $X_{D^c}$. The log density $u$ on $X_D$ is a sum of finite-range terms up to an additive constant. Indeed in each half different hidden blocks share no face. Only the finitely many blocks touching interactions with $D$ need be integrated. The Gibbs rule applied to those blocks together with $D$ gives this assertion even for the infinite law. Each block supplies a log integral over finitely many links with fixed boundary. Its derivatives of each fixed positive order are bounded by constants depending only on $\beta,l$ and the order, by compactness and strict positivity. The same is true of the remaining faces. Each active link meets boundedly many such terms for fixed $l$. Consequently
$$
 S_G=\Delta_D u+|\nabla_D u|^2,\qquad
 T_G=\Delta_D S_G+2\nabla_D u\cdot\nabla_D S_G.
$$
The first equality also follows by differentiating the marginal likelihood. For the log heat equation $\partial_t v=\Delta_D v+|\nabla_D v|^2$ insert $v=u+t S_G+t^2 T_G/2$. The residual is bounded by $C_{\beta,l}nt^2$ for $0\le t\le1$, since every link derivative of the two sums has bounded local support and bounded size. Adding and subtracting $C'_{\beta,l}nt^3$ gives upper and lower solutions by exponentiation and heat comparison. This proves (5) without a bound on derivatives of a large noisy posterior.

## 3. Two different cancellations

Uniformly in the shape and size of $D$ one can choose a grid shift such that
$$
     \|\mathcal C S_G\|_{L^2(P)}\le e_l\sqrt n,\qquad e_l\longrightarrow0 .
                                                                    \tag{6}
$$
Indeed the squared norm is $4E\operatorname{tr}R_D^2$ for the reading $G$. Average the diagonal means in (3) over grid shifts. The fraction of shifts placing a given link within distance $b+3$ of the spatial walls is at most $C(b+3)/l$ for $l>b+3$. Otherwise $G$ omits the whole forward half ball of radius $b$ there, so the diagonal mean is bounded by the corresponding exterior prediction variance. This tends to zero by (733). Sum over $D$ and choose a shift no worse than the average. Then apply (3), taking the displacement truncation there fixed first and increasing it last. This proves (6). No periodicity of $D$ was used.

At each **fixed** $l$, uniformly over shifts and sets of size $n$,
$$
                   \|\mathcal C T_G\|_{L^2(P)}=o_l(n)
                          \qquad(n\to\infty).                     \tag{7}
$$
In fact the summands of $T_G$ indexed by active links have only finitely many shapes up to spatial translation. The nearby active mask, orientation and grid offset specify each one. For a summand $f_i$, $\mathcal C f_i$ has mean zero given $X$ and is measurable in $X$ and the two **local** half lists supporting $f_i$. This follows by conditional independence when integrating out either half. The conditional projection of this centered variable on $X$ and both halves outside a ball around $i$ tends to zero in second norm as the radius grows. To see it for products of separate half tests, the projections factor given $X$ and one uses (733) twice. Finite sums with bounded plane factors are dense, giving the claim by contraction, as in [two-slab][two] before (824). Stationarity and the finite list of shapes make the convergence uniform. Thus the scalar products of two such centered summands go to zero uniformly as their distance increases, by projecting the first onto a field containing the second. Pairs at bounded distance number only $O_l(n)$ for each fixed distance cutoff. Division of the squared norm by $n^2$ gives (7).

## 4. From log likelihood to conditional information

Write $h_1,h_2,h_0$ for the projections of $h$ on $(X,G),(X,G'),X$, respectively, and set $k=h_1 h_2/h_0$. This is the density, relative to the original joint list, of the heated plane law with the two heated conditional marginals joined independently given the display. Hence
$$
 \begin{split}
 I_D(t,j)&\le I(G;G'\mid Y)=D(h_G P\Vert kP)\\
 &\le E_P[(h_G-k)\log(h_G/k)]\\
 &= E_P[(h_G-k)\mathcal C\log h_G].
 \end{split}                                                       \tag{8}
$$
The inequality adds the reverse divergence. The equality uses both matching one-side marginals. This step removes all one-side and common changes, including their normalizers.

For $z=t\sqrt n\le\sqrt H$, $0<t\le1$,
$$
                     \|h_G-k\|_{L^2(P)}\le C_{\beta,H} z.           \tag{9}
$$
For clarity apply the heat comparison of §2 directly to the full conditional Wilson log, stopping at $u+tS$. It gives $|\log h-tS|\le C_\beta n t^2$. The sum $S$ has log moment at most $C_\beta n\lambda^2$ at every real $\lambda$ by boundedness, conditional centering and coloring the incidence graph as in [NS75](noise75.md). Within one color condition on the rest so the terms are independent. Thus $h,h^{-1}$ have bounded moments of each fixed order in this range, and $\|\log h\|_q\le C_{\beta,H,q} z$ for each fixed $q\ge1$. Use $|h-1|\le(1+h)|\log h|$ and Hölder. Jensen transfers all needed bounds to the projections, including inverse moments. Use $k-1=((h_1-1)h_2+h_2-h_0)/h_0$ and Hölder again to get (9).

Combine (5)–(9) and divide by $z^2$. For $j>l$ the resulting upper is
$$
       C_{\beta,H}\left(e_l+z\,\frac{\|\mathcal C T_G\|_2}{n}
                                      +C_{\beta,l} z t\right).
$$
For fixed $l$ the middle term tends to zero by (7) for growing $n$, and by $z\to0$ on bounded sizes. Take $l\to\infty$ last. This proves (1).

The same proof permits independent hidden Haar replacements of the links, with duration $t$ and probability $1-e^{-t}$, using the following changes.

* The full first derivative has summands $\int a_{i,w}c_{i,w}\,dw-1$, where $a_{i,w}$ is the ratio of the forward half weights replacing $X_i$ by $w$, and likewise for the reflected half. These are bounded at fixed $\beta$. Regard the entries as vectors in $L^2(dw)$, using the inner product instead of the dot. Double centering now has coefficient one in place of two. All trace inequalities follow by finite basis projections and convergence in second norm of the vectors. In (4) the coefficient becomes $1/2$ with this covariance.
* The log equation has right side $\sum_i\int(\exp(v(x^{i\to w})-v(x))-1)\,dw$. Take its value at $u$ as $S_G$, and its derivative at $u$ applied to $S_G$ as $T_G$. A one-link change of each of $u,S_G,T_G$ is bounded at fixed $l$ and uses only a fixed neighborhood. Scalar Taylor expansion inside each integral gives the same residual bound. Exponentiation gives upper and lower solutions of the linear replacement equation. The other steps carry through, including (7) as the displayed coefficients there are still scalar local functions.
* The mask stays hidden. Filling disclosed holes with fresh Haar can degrade the observation, but conditional information between the halves need not be monotone in that observation.

The argument at bounded $n t^2$ uses equivalence of the tilted experiments in (9) with moment constants growing with $H$. It does not bound the quotient by a vanishing quantity in the spatial limit at fixed $t$. Summing (1) over batches would change the available exact plane in every batch after the first.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
