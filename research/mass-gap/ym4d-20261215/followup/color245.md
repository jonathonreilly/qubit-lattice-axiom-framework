# OC245. Orthogonal conditional losses on an entire Wilson color

28 December 2026 UTC. Use the stationary triple $L,X,R$ of [PC244 §1](current244.md), the six link colors of [VC239 §1](variance239.md) and the prefix geometry of [PF54](prefix54.md) and [PX54](prefixplus54.md). Isotropic pure SU(2) in four dimensions, probability Haar, action $\beta(1-\operatorname{Tr}U_p/2)$ per face, $\beta\ge1$, even spatial side $s\ge8$. Take stationary time first with both spatial half weights, temporal gauge, two Perron ends and divisor $\lambda^2$. Write $\pi$ for the row probability and $P$ for the Markov transfer. Its restriction to gauge-invariant readings gives the ordinary physical transfer with integrated time links. Same-family working arguments without empirical premises.

## 1. A scalar replacement for the localized current

Use one color $C$ at a time, classified by direction and parity of the sum of transverse coordinates. Let $B=X_{C^c}$. No two color links occur on one spatial face. Given $B$ and $Z=(L,R)$, all $X_i$ in the color are independent with densities proportional to
$$
                  \exp\{\beta(h_i+L_i+R_i)\cdot x_i\},
$$
where $h_i$ is the sum of four known quaternion staples. This follows by multiplying the two transitions. At fixed $B$ the prior on $Z$ may couple all sites.

Expose the color in **any** order and set $\mathcal F_i=\sigma(B,X_1,\ldots,X_i)$. On the difference space $\mathcal V_i=L^2(\mathcal F_i)\ominus L^2(\mathcal F_{i-1})$, define
$$
 C_i b=E[b\mid Z,\mathcal F_{i-1}],\qquad D_i=I-C_i^*C_i .
$$
Here $C_i^*$ conditions back on $\mathcal F_i$ for outputs centered over $\mathcal F_{i-1}$. These are fiber operators at fixed past and exterior. For $b_i\in\mathcal V_i$ put
$$
 S_i=b_i-C_i b_i,\quad a_i=E[S_i\mid X],\quad
 u_i=E[a_i\mid\mathcal F_i]=D_i b_i.
$$
Then, with $L_0=12-2\sqrt{26}$, absolute $c,\eta>0$ independent of order, volume and prefix,
$$
 \boxed{\quad c\beta^{-4}e^{-(L_0-\eta)\beta} I\ \le D_i\le I,\qquad
 E\left|\sum_{i\in C} S_i\right|^2
    =\sum_{i\in C}\langle u_i,D_i^{-1}u_i\rangle .\quad}             \tag{1}
$$
For the sum, the $S_i$ are martingale differences after revealing the common pins first. Their squared norms are $\langle b_i,D_i b_i\rangle$. The upper on $D_i$ is immediate.

For the lower, let $x=X_i$ vary at fixed $\mathcal F_{i-1}$. The law of $Z$ given $x$ is an exponential tilt in $\beta x\cdot(L_i+R_i)$ of a fixed measure. The central spatial factor cancels since $h_i$ is fixed. Differentiating $g(x)=E[C_i b\mid x,\mathcal F_{i-1}]$ on the round sphere thus gives
$$
 \int |\nabla g|^2 \le 4\beta^2 E\operatorname{Var}(C_i b\mid x,\mathcal F_{i-1})
                 =4\beta^2\langle b,D_i(I-D_i)b\rangle .
$$
Use the tangent projection of $L_i+R_i$, its length at most two, and covariance Cauchy. All norms in this line use the conditional probability at the given prefix. Compact bounded fields justify differentiation first for bounded tests, then approximation gives the form bound. Section 3 gives the marginal Poincaré cost $K\le C\beta^2 e^{(L_0-\eta)\beta}$ for $x$. Thus $\|(I-D_i)b\|^2\le4K\beta^2\langle b,D_i(I-D_i)b\rangle$. The spectral theorem gives $D_i\ge(1+4K\beta^2)^{-1}I$, including the spectral value one. Without the strict improvement of §3, PF54's final refinement gives (1) with $\eta=0$.

For comparison, PC244 (2) costs the number of active links times an exponential and a sum of squared fiber first moments. Equation (1) has no such count for the sum of these new lifts, and every innovation here has all four spatial staples fixed. This changes the representation. It does not bound PC244's $U$ for arbitrary fields, or prove that representing the desired source is cheap.

## 2. What must propagate

Write $d_j$ for the martingale difference under the row law, with no pins observed. For arbitrary $u_i\in\mathcal V_i$ use $b_i=D_i^{-1}u_i$ and set
$$
 (K_C u)_j=\sum_{i<j}d_j E[C_i b_i\mid X].
$$
Then $f_C=\sum_i a_i$ has $E[f_C\mid B]=0$ and
$$
             d f_C=(I-K_C)u,\qquad
             u=\sum_{l=0}^{|C|-1}K_C^l d f_C .                    \tag{2}
$$
Indeed $d_j a_i=0$ for $j<i$ by the tower property, $d_i a_i=u_i$, and for $j>i$ only the conditional mean term remains. Thus every row $f_C$ centered conditionally on $B$ has this exact representation. The propagation is strictly triangular even though it sees the complete posterior of the pins. Conditioning contraction and (1) give $\|(I-K_C)u\|^2\le\sum_i\langle u_i,D_i^{-1}u_i\rangle$, a single-application bound only.

Every centered row $f$ admits a decomposition $f=\sum_C f_C$ of this kind. At fixed cutoff the smooth positive row density is bounded above and below on the compact product. The sum of the six row conditional variances dominates a positive constant times row variance by comparison with Haar product variance. Indeed minimize over functions of each exterior for each term and over constants for the total, then use the product orthogonal decomposition by subsets of colors. Invert the sum of the six projections $I-E[\cdot\mid X_{C^c}]$ on the centered space and apply each projection to the solution. This existence argument has **no** uniform cost claim.

Let $\mathcal A=\sum_C\sum_{i\in C}\langle u_i,D_i^{-1}u_i\rangle$ for any such decomposition and orders. Put $S=\sum_{C,i}S_i$. Then $E[S\mid Z]=0$ and $E[S\mid X]=f$. For any real row test $g$,
$$
 |\langle f,g\rangle|^2\le \|S\|^2 E\operatorname{Var}(g(X)\mid Z)
 \le 6\mathcal A\left\langle g,\frac{1-P^2}{1+P^2}g\right\rangle .      \tag{3}
$$
Use Cauchy only over the six colors, then predict by $h(L)+h(R)$ with $h=P(1+P^2)^{-1}g$ as in [ND54 (3)](new54.md). Keeping the actual signed cross terms replaces $6\mathcal A$ by $\|S\|^2$. In the other direction the normalized slots are orthogonal within a color. If $v_i=E[g\mid\mathcal F_i]-E[E[g\mid Z,\mathcal F_{i-1}]\mid\mathcal F_i]$, then
$$
  \sum_{i\in C}\langle v_i,D_i^{-1}v_i\rangle
          \le E\operatorname{Var}(g(X)\mid Z,B).
$$
Indeed $v_i\in\mathcal V_i$ and pairing $g$ with $S_i$ gives $\langle v_i,b_i\rangle$. Project off the conditional mean given $Z,B$ before applying (1) and duality. This tests **every** input without asking for a preferred packet basis.

For a slowest centered invariant eigenunit $f$ of ratio $r=e^{-E_{\min}}$,
$$
      \coth E_{\min}\ \le\ \|S\|^2\ \le\ 6\mathcal A .             \tag{4}
$$
Thus $\mathcal A\le M m$ for just one such unit whenever $E_{\min}\le1/m$ suffices for $\liminf mE_{\min}\ge \min(1,1/(6M))$ on the tested sequence $m\to\infty$, $s/m\to\infty$. This bounds squared retention after a further $\lfloor m\rfloor$ steps by $\exp(-2\min(1,1/(6M))+o(1))$ on **all** centered invariant survivors, after every wait. The sufficient estimate still requires control of (2) and the split among colors. A total strongly continuous match identifying constants, a nonzero interacting field and the unselected vacuum require separate work. No GA30.5 heat upper is inferred.

## 3. Strict improvement even with a common spatial field

More generally, for any single-link prefix with $J\in\{0,1,2,3,4\}$ unknown spatial staples, the variance under its marginal $w$ satisfies
$$
 \operatorname{Var}_w v\le C\beta^2 e^{(L_J-\eta)\beta}
            E_w|\nabla v|^2,\qquad L_J=J+12-2\sqrt{26}.             \tag{5}
$$
Here $\eta>0$ is absolute but not optimized. This improves the five-row rate in PF54 for each $J$, in particular $J=0$ in (1). PX54 already gives a quantified strict gain for $J=4$.

Use the six-row conditional law of PX54, leaving free the link $x$, its neighbors at $\pm1$ and its copy $z$ at time 2. The link of interest is interior, and both outside Perron factors are on fixed rows. By conditioning on everything else the marginal at the prefix is a mixture of components with common sum $h$ of fixed spatial staples, residual $b$ with $|b|\le J$, and fields $g_-,a,l$ of norm at most $5,4,5$ respectively. Write
$$
 F_z(x)=(h+b)\cdot x+|g_-+x|+|a+z+x|,\qquad
 R(x)=\max_{|z|=1} \{l\cdot z+F_z(x)\}.
$$
The component density before normalization lies between $c\beta^{-9/2} e^{\beta R(x)}$ and $e^{\beta R(x)}$ by taking caps about a maximizer in the three integrated spins as in PX54.

For two such components $j=1,2$ and arbitrary starting spins $s_j$, freeze a maximizing $z_j$ at each start. Put $g_+=a+z_j$ in the corresponding component. We claim there are paths of bounded length from each start to the **same** endpoint, along each of which
$$
                     R_j(s_j)-R_j(q)< L_J .                        \tag{6}
$$

**Common field nonzero.** Apply PF54 (6) with $y_j=s_j$. Its upper on the endpoint loss holds for any starting point, without maximizing in $x$. To be explicit, set $\kappa=5/\sqrt{26}$, $\delta=2/3$, $W=2\kappa+J$. Form $e_j$ as the mean of $g_\pm/\max(1,|g_\pm|)$ and, for $J>0$, $b/J$, with weights $\kappa,\kappa,J$. For any $m_0$ in the closed four-ball lift it to the unit sphere by moving perpendicularly to $h,e_1,e_2$. At this point $x_*$, PF54 bounds the two frozen losses by $L_J+\Phi_j(m_0)$, with
$$
 \Phi_j(m_0)=h\cdot(s_j-m_0)+W\{\delta(e_j\cdot s_j-1)-e_j\cdot m_0+
                        (|m_0|^2+1-|e_j|^2)/4\}.
$$
Indeed the weighted average of $1-|v|^2+(v\cdot x_*)^2$ over the component vectors $v$ is bounded by its value at $e_j$ by concavity, and $|e_j\cdot x_*|\le |m_0|$.

There is a choice with **both** corrections strictly negative when $h\ne0$. Otherwise the convex upper set of pairs of corrections on the ball misses the open negative quadrant, so separation gives probabilities on the two components with $E\Phi_j(m_0)\ge0$ for every $m_0$. At $t=E s_j$ one has exactly
$$
 -E\Phi_j(t)/W
   =\tfrac1{12} E(1-|e_j|^2)+\tfrac13 E|e_j-s_j+t/\delta|^2.
$$
Both terms must vanish. Averaging $|s_j-t/\delta|^2$ gives $1-3|t|^2/4$, so $t=0$ and $E e_j=0$. At this interior minimum of $E\Phi_j$ its gradient would be $-h\ne0$. This proves strictness. Join the starts to $x_*$ by PF54's paths for the frozen $F_z$. Project onto the span of the two $g$ fields, rotate each remaining component toward the transverse spatial field, and lift the segment between projected points along that aligned direction. The transverse sphere is connected when nondegenerate and the function on the aligned graph is concave. This gives length at most $3\pi$ with no values below the smaller endpoint value. Since $R$ can reoptimize $z$, (6) follows.

**Common field zero.** Use the first perpendicular construction of PF54 (3)–(4) with spatial vector $b$. In each component let $k_\sigma=\min(|g_\sigma|,1)$ for $|g_\sigma|\le3$ and $|g_\sigma|/\sqrt{1+|g_\sigma|^2}$ otherwise. Take $x_*$ perpendicular to both resultant vectors $b+\sum k_\sigma\widehat g_\sigma$. The frozen endpoint loss is bounded by $|b|+2(6-\sqrt{26})$. It is strict relative to $L_J$ unless
$$
          b=J s_j,\qquad g_-=g_+=5s_j .
$$
Indeed an amplitude at most three gives strict slack in PF54 (3). For both above three let $D_s=|b|-b\cdot s_j+\sum k_\sigma(1-\hat g_\sigma\cdot s_j)$. The directional cost at the start is at least $3D_s/4$ since $G/(G+1)\ge3/4$ for $G>3$. At the perpendicular endpoint the quadratic excess is at most $D_s/2$ by PF54 (4), and the constant for each field is $1+G-\sqrt{1+G^2}$, strictly increasing to $6-\sqrt{26}$. Equality therefore has the indicated form, including $J=0$.

Use the same frozen paths. In the only remaining case $z_j=s_j$ since $|a|\le4$ and $g_+=5s_j$. The frozen value is strictly increasing in $s_j\cdot q$ and equality of the loss with $L_J$ forces $q\perp s_j$. At the start, stationarity in $z$ implies $l$ is parallel to $s_j$. At that $q$ the tangent gradient in $z$ of $l\cdot z+F_z(q)$ at $s_j$ is $q/\sqrt{26}\ne0$. Thus reoptimization **strictly** increases the value, proving (6).

**Uniformity and passage to the marginal.** At each pair of component parameters and starts the maximum loss on these two compact paths has positive slack. By continuity of the maximized function in all parameters and positions, the same fixed paths still work in a neighborhood with half the slack, connecting nearby starts to the old ones by short arcs. Compactness and the finite set of $J$ give a uniform slack $2\eta>0$ and bounded lengths. This does not require continuous choices of maximizers or paths.

For completeness take a common $1/(16\beta)$-net with separated centers and balls of three times that radius. On each component paths from paired centers end at a common point. Nearby densities differ by bounded factors from the path values by the $6\beta$ log Lipschitz bound. Along each path the normalized density is at least $c\beta^{-9/2}e^{-(L_J-2\eta)\beta}$ times its density at the starting center. Nearest centers along the path, sampled at net spacing, give $O(\beta)$ balls, with loops erased and bounded overlap. Successive Haar ball means differ in square by at most $C\beta$ times the Haar gradient integral on the pair, by the radius-squared Poincaré cost, the order-$\beta^{-3}$ intersection volume and bounded metric distortion. Thus the squared difference to the common final mean is at most
$$
 C\beta^{13/2}e^{(L_J-2\eta)\beta}p(s_j)^{-1}\int|\nabla v|^2 p
$$
in the normalized component $p$. Integrate on starting balls partitioned by nearest center, whose masses are at most $C\beta^{-3}p(s_j)$. The $O(\beta^3)$ centers cancel this power, and the other component's starting masses sum to one. Local fluctuations cost $C\beta^{-2}$ by the same ball comparison. Bound differences between independent draws through the common mean and average over the two component labels. This proves (5) after absorbing the extra $\beta^{9/2}$ with half the slack. Component labels arise by conditioning outside the four free spins, so their mixing law can be arbitrary subject to the bounds above.

## 4. An exact obstruction with uniformly good prefix channels

It is tempting to replace (2) and the color split by a bound on **every** $D_i$ and sum the unpropagated squared innovations of a unit. Even a common lower of $3/4$ on all these operators does not suffice in the following finite-range Gaussian class. The comparison also shows that the order $m$ target for the actual cost can be sharp.

Use one real field on an even spatial three-torus, side at least eight. Take $B_0=2I+\mu^2 I-\Delta_{\rm sp}$, $\mu>0$, where $-\Delta_{\rm sp}$ is the positive unscaled nearest-neighbor Laplacian. Put $d=8+\mu^2$. The symmetric Lebesgue transfer has kernel proportional to
$$
       e^{-\beta x^t B_0 x/4+\beta x^t y-\beta y^t B_0 y/4}.
$$
Set $T_0=\sqrt{B_0^2-4I}$, $R_0=(B_0-T_0)/2$. Completing squares gives centered stationary covariance $Q=(\beta T_0)^{-1}$ and transition mean $R_0X$ with covariance $R_0/\beta$. Indeed $R_0+R_0^{-1}=B_0$ and $Q(I-R_0^2)=R_0/\beta$. Multiplying by the square roots of the stationary densities at the appropriate ends recovers the symmetric kernel up to its top divisor. Hermite polynomials in independent Fourier coordinates diagonalize the transition by their generating function.

Take the two site parities as colors. Given both pins, the middle precision is $\beta B_0$. The per-site residual
$$
 \xi_i=(B_0 X-L-R)_i/d
$$
on revealing one color after its exterior has variance $1/(\beta d)$, independently across that color. Before pins, $T_0\succeq B_0-2I$ by scalar calculus, hence conditional on the exterior the covariance of the color is at most $I/(\beta(d-2))$ by restriction of the precision. Revealing a prefix decreases Gaussian variance further. For the scalar Gaussian channel to the pins, the conditional-mean operator followed by its adjoint on the input has centered eigenvalues $\rho^{2l}$ for $l\ge1$, where
$$
             1-\rho^2=\frac{1/(\beta d)}{\operatorname{Var}(X_i\mid\mathcal F_{i-1})}.
$$
Indeed write the standardized input as the sum of its linear prediction and independent normal error. Conditional expectation in the normalized prediction multiplies the degree-$l$ Hermite by $\rho^l$ by expanding $\exp(tx-t^2/2)$. In particular $D_i\ge (d-2)I/d\ge3I/4$ on every order and prefix.

Now take a real eigenvector $w$ of $B_0$ with value $b>2$, normalized by $w^t Qw=1$. Set $\sigma=\sqrt{b^2-4}$, $E=\operatorname{arcosh}(b/2)$ and $f=w^tX$. The representation
$$
 b_i=\alpha_i(X_i-E[X_i\mid\mathcal F_{i-1}]),\qquad
 \alpha=d w/\sigma
$$
has $S_i=\alpha_i\xi_i$. Since $E[\xi\mid X]=T_0X/d$, it gives the correct source. In fact
$$
 \boxed{\quad
   \mathcal A_{\min}=\frac d{\sigma},\qquad
   \left\|\sum_i S_i\right\|^2=\frac b{\sigma}=\coth E .\quad}          \tag{7}
$$
The first cost sums $|\alpha_i|^2/(\beta d)$, the second uses $\operatorname{Cov}(\xi)=B_0/(\beta d^2)$ from the conditional middle covariance. No nonlinear choice can improve the first. Project all readings onto linear Gaussian coordinates. Conditional expectations onto Gaussian coordinate records commute with this projection, since they preserve the linear space and are self-adjoint. The projected $b_i$ are multiples of the scalar innovations and their coefficients are forced by the invertible $T_0$. Projection only decreases the individual costs. The second cost saturates (4) for the corresponding eigenunit, with the obvious replacement of the number of colors.

At $\mu=g/m$ with $g=1$ or $g=1/m$, the worst centered ratio has $mE_{\min}=2m\operatorname{arsinh}(g/(2m))$. Thus $\mathcal A_{\min}/m$ tends to four or diverges, respectively, even though every diagonal inverse costs at most $4/3$. These statements persist for $\beta\asymp\log m$. The second choice allows a centered zero limit by keeping the standardized constant mode. For a gapless comparison with **simple** vacuum take $s/m\to\infty$ and keep normalized cosine modes with $mp\to (1/j,0,0)$ for each fixed $j=1,2,\ldots$, omitting the constant mode. Take nearest lattice momenta for a slowly growing number of distinct such modes. Fixed products of normalized Hermites give a countable Gaussian completion with energies $\sum_j l_j\sqrt{g_*^2+j^{-2}}$ for finite degree sequences, $g_*=\lim g$. Only constants are invariant. At $g_*=0$ a linear combination of the first degrees with coefficients $2^{-j}$ has squared return $\sum_j 4^{-j}e^{-2u/j}$ after time $u$. Its retention over one more unit tends to one, since every fixed prefix is eventually dominated by a later term. At $g_*=1$ all centered squared retentions are at most $e^{-2}$. These are comparisons on specified completions outside gauge theory.

This obstruction already acts through the **split** among the colors. Conditional on a color exterior, the linear variance of a source with specified coefficients is bounded above by the squared coefficient sum divided by $\beta(d-2)$. The first-order projected cost is within absolute factors of this variance, since $d-2\le T_0|_{CC}\le d$ in compression and conditional means of the exterior remove exactly the exterior part. Thus even perfect control inside each color would leave the possibility of coherent cancellation between the colors.


More explicitly, if $T_{CC}$ denotes the compression of $T_0$, then for a linear choice on that color $\|f_C\|^2=\alpha_C^t T_{CC}\alpha_C/(\beta d^2)$, whereas its cost is $\|\alpha_C\|^2/(\beta d)$. The former identity follows by conditioning on the other color and using covariance $T_{CC}^{-1}/\beta$.

### Separate failure inside one color

Take instead a stationary normal vector of $N$ coordinates with covariance $Q_1=I+\gamma{\bf1}{\bf1}^t$, $\gamma=1/4$. In the standardized constant direction run the scalar normal autoregression with ratio $r=\sqrt{N\gamma/(2+N\gamma)}$, refreshing all orthogonal directions independently. The stationary kernel is reversible and positive in operator order. Its middle covariance given both pins is **exactly the identity**, since $(1+N\gamma)(1-r^2)/(1+r^2)=1$. Thus use one color. Every $D_i$ is at least $1/(1+\gamma)$ by the scalar channel argument, and the unpropagated squared increments sum to one for a centered unit.

For the standardized constant coordinate $f=w^t X$, let $\xi=X-E[X\mid Z]$. Then $E[\xi\mid X]=Q_1^{-1}X$ since $\operatorname{Cov}(\xi,X)=I$. The same projected argument forces $\alpha=Q_1 w$, giving minimum cost $1+N\gamma$, independent of the order. Therefore
$$
        \|(I-K_C)^{-1}d f\|^2\ge (1+N\gamma)/(1+\gamma) .
$$
Already on linear inputs the propagation alone can diverge, even with a local channel lower of $4/5$. Take $N=m$ or $m^2$ for positive or collapsing scaled edges, respectively. The second comparison allows a nonlocal Gaussian crossing. Neither comparison shows that the Wilson representation has excessive cost.

## 5. Shared labels, replication and decision

Used the saved [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md) records. In the [OpenAI originals](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints) read Euclidean build/intro.tex 63–89 on one common bit versus three wires, and the following build/main.tex passages. Arithmetic 457–488 selects a small squared-error identity block before asking for divisibility of a minor. Adelic 415–454 charges local comparison losses to logarithmic height. Simultaneous 946–982 uses two choices with a common normalized midpoint price to remove off-diagonal terms. Dedekind 5860–5903 charges the extra row and counts active degrees after masking the original label. The Wilson test (1) removes off-diagonal costs by conditional orthogonality with one **shared** pin pair. Equation (2) restores the dependence of all later links. The two Gaussian calculations rule out dropping the later costs or treating the colors as six independent samples. No integral minor, compatible places or degree estimate is assumed.

Separately, [Levent Alpöge's original outline](https://alpo.ge/remark.pdf) pp. 1 and 4, items 8–10, 12, 14–16, describes multiplicity by iterated theta lifts, norm and divisibility costs, and averaging with a common Bessel period. The common Wilson pairing in (3) survives any order but averaging choices on the same triple pays their full Gram matrix. For the distinct December Alpöge–Anonymous–Claude work see the [source distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [verification page](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). Read selected [unofficial mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P) passages M29208 20–61 (shares and displaced finite sums), M71675 60–85 (metric and arithmetic hypotheses), M56340 44–70 (scale conditions), M62381 73–96 (square rounding), M98999 72–104 (splitting the displacement and using positivity) and M13249 15–42 (joining implications). No comparison against the archives, Lean replay or arithmetic conclusion is assumed. Here the nonnegative terms in (1) can be discarded for a lower, whereas the propagated terms in (2) are signed.

For exact sampling, to square $E[S\mid X]$ draw the row once and **two independent pairs** of neighbors conditionally on it. Their product has expectation $\|f\|^2$. Reusing a pair instead measures $\|S\|^2$. For a bounded reading $|S|\le M$ the product mean on $k$ fresh full trials has variance at most $M^4/k$, with no uniform boundedness or efficient sampler asserted. Each independent stationary triple pays its own divisor $\lambda^2$ and end factors. At a shared central row the density for two pairs is the product of triple densities divided by the central density. For additive sources on independent copies the centered lifts add in squares. Duplicating the same lift $k$ times on one triple costs $k^2$.

**Decision.** Use the exact weighted sum in (1) and seek $\mathcal A=O(m)$ for one slowest invariant unit at a specified calibration. First estimate the two losses separately. For the split, test the sum of the six row exterior-complement projections on the slow unit against its true row inverse. For the within-color propagation, estimate the norm of the predictable sum $\sum_i C_i b_i$ after conditioning back on the whole row, retaining its pairing with $\sum_i b_i$ in (2). The last control rules out inferring this estimate from bounded diagonal inverses even without a color split. Retire a further small optimization of the one-link exponent as a primary strategy. Keep the physical GA30 heat test and the unselected vacuum tests. No physical lower edge or matched interacting construction is established.

[Finite controls](color245.py) test the conditional projections, separation identity, strict recovery, Gaussian costs and a common-label failure. See [round 245](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round245.md) for the search. The linked arguments and checks carry no independent or formal verification.

