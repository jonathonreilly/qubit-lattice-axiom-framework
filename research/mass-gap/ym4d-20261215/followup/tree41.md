# TB41. Second moments on every cell of a Wilson tree

17 December 2026 UTC. Lead41, OpenAI GPT-6.3 Astra at max. Working proof on the local estimates of [SH40](shield40.md), [SF40 §§1–4](suffix40.md), [SP40 §4](seamphase40.md), [SR40](surface40.md) and their inputs at [b6d4a836](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/b6d4a836a51757d067324f35fe32575b02115a63). No independent review. This is an input to a whole-field test. It makes no assumption on the pressure, a matching or the existence of slow states.

Use ordinary isotropic Wilson SU(2) in four dimensions, probability Haar, action $\lambda^2\sum_p(1-\operatorname{Re}U_p)$ with half trace and $\lambda=\sqrt\beta$. Use even tori of minimum side divided by $M$ tending to infinity, or their stationary Perron limits taking time infinite first. On the monotone dyadic tree $T$ of SH40 in a cube of side $M$, let $F_x^T=\lambda\operatorname{Ad}_{T_x}\operatorname{Im} U_x$ for the positive face based at $x$ in one fixed orientation. For each fixed $\delta>0$ and
$$
                   M^{6/5+\delta}\le\lambda\le M^{10}
$$
there is an absolute constant $C$ such that, for all sufficiently large $M$, for **any** dyadic subcell of side $l$ and deterministic scalar coefficients supported on its bases,
$$
       |w_x|\le l^{-2}\quad\Longrightarrow\quad
       \left\|\sum_x w_x F_x^T\right\|_{L^2}\le C .                  \tag{1}
$$
A ball of radius $r$ uses boundedly many cells of side comparable with $r$. Faces may have endpoints outside the cell. A prefix common to the cell is removed from the **vector norm** exactly, before components are used. SF40 (10) only supplied first norm at its scales. A first norm times an uncontrolled random coefficient does not give the second norm in (1).

## Two path changes

The difficult range is $l^{6/5+\delta}\le\lambda\le l^{7/5}$. For $l^{7/5}<\lambda\le l^{10}$ use [OA40 §3](annulus40.md) on the individual cell, extending the comparison paths a bounded distance for boundary faces. For $\lambda>l^{10}$ directly compare both lower and upper paths by at most $O_{\log l}(l^2)$ elementary swaps per site. The chord bound of [H17.3](heat17.md) and Cauchy with the face give cost $O_{\log l}(l^4/\lambda)$ after summation, and $O_{\log l}(l^3/\lambda)$ on a single time row. The row argument below then also applies. Bounded $l$ needs only elementary moments.

Suppress fixed powers of $\log(2l)$. In the difficult range put
$$
 B=(\sqrt l+l^2/\lambda)/\lambda,\qquad
 R\asymp\lambda^{2/3},\quad u\asymp\sqrt\lambda,\quad j\asymp l^{2/5}.
$$
Use small fixed prefactors and rounded dyadic scales as in SF40. All lifts fit, since $R=o(l)$ uniformly. For either lower or upper path in the [PC39](paths39.md) time-odd construction form the difference against the cell tree, using [PC39 (3)](paths39.md) at radius $R$. Allow the common time trunk and one terminal reverse step. The difference coefficient $c$ is **unscaled**, bounded by a constant, and costs $O_{\log l}(B)$ through every needed fixed multiple of logarithmic moment order by SR40 and sorting. In particular these are high-order bounds on the same field, without independent sites.

The square of the full-box divergence costs at most
$$
  C_{\log l}\left(l/\lambda^2+B l R^2/\lambda^2+
                  B^2R^2/\lambda+B^2(1+R^{3/2}/\lambda)^2\right)=o(1).
                                                                    \tag{2}
$$
Indeed this is SP40 (12), with the transported curl of SF40 §4 since $R\asymp\lambda^{2/3}$. The reversed gradient with two outer words uses the path count of H37 (10), the mixed and inner terms use one factor $B$ in the Hilbert–Schmidt product, and the bracket is covered by the second term. The face error before summation is a chord times the squared insertions. At $\lambda=l^{6/5}$ the largest exponent in (2) is $-1/5$. The product derivative costs $\lesssim l^2/\lambda^2+R/(l\lambda)$ in **second norm** by SF40 (5). Along an outer monotone suffix the inserted color differs from the terminal color by a scaled chord costing $\lesssim\sqrt r$ at radius $r\le CR$ and the absolute potential sum there is $\lesssim r^{-2}$ per dyadic shell. A fixed trunk uses the raw absolute path sum and then the sum over sites. Thus no use of a bounded testing phase is necessary here.

For the residual use SF40 (6)–(7) split at $j$. Its exterior and near real part cost together
$$
          \lesssim (l^2 B/\lambda)(j^{-1}+\lambda^{-1/3}+j/\lambda)
                         =o(1)                                     \tag{3}
$$
in second norm. Take $c$ in logarithmic moment and the other factor just above second order by interpolation with its deterministic polynomial bound, as in SP40 §1. This is the term with zero power at the endpoint.

For the remaining $cU$, do the third integration at $z$ in SF40 §4 at radius $u$. We give the costs to specify why **second** norm suffices. Use weights bounded by $l^{-4}$ before restoring the common factor $l^2/\lambda$. With $K(z-x)=(1+|z-x|)^{-3}$ and $t_{xz}$ the local common side in the centered tree, the positive weight majorant for values and scaled gradient row norms after summing in $x$ is
$$
        b_z=l^{-4}\sum_{x:1+|z-x|\le Cj} K(z-x)\sqrt{t_{xz}} .
$$
It has mass $\lesssim j$ by centered seam counts, maximum $\lesssim l^{-4}j^{3/2}$ by $t_{xz}\lesssim1+|z-x|$. Indeed the scaled word and its scaled gradient cost $\lesssim\sqrt{t_{xz}}$ through logarithmic orders by the suffix estimate of SF40 (7). Other rotations have bounded value and scaled gradient row norm $\lesssim\sqrt l/\lambda$. Convolving with $K_u$ for the innermost generator and using [DA33.2](divergence33.md) costs $\lesssim u l^{-2} j^{5/4}$ in second norm. The centered singleton residual at $z$ costs $\lesssim 1/\lambda$ near second order by CT34 §6 and interpolation, paired now only against high moments. For a directional derivative of the scaled word, contract against its own transported color as in SF40 §4. The aligned derivative at identity vanishes and the short-loop color and word errors cost $\lesssim\sqrt{t_{xz}}$ before division by $\lambda$. Derivatives on the other rotations, **including $c$**, have log-bounded absolute path sums. Thus these terms cost $\lesssim j/\lambda$ in second norm. Restoring the factor gives
$$
                  \lesssim j^{5/4}/\sqrt\lambda+l^2 j/\lambda^2=o(1).
                                                                    \tag{4}
$$
Using the pointwise upper bound on $t_{xz}$ also for the **mass** would replace $5/4$ by $3/2$ and $j$ by $j^{3/2}$ in the residual cost. That last substitution loses this range.

On a single row use the shorter radius $u$ throughout. The crude divergence norm $O_{\log l}(B+\sqrt l/\lambda)$ from DA33.2 would be too large. Use the frozen face in SP40 §4 also on this row. The three-dimensional sum gives $\|K_u*|w|\|_{\ell^2}\lesssim 1$. The ordinary curl has norm $\lesssim B l^{-1/2}$ by the row weight norm, and the local transport correction costs $\lesssim B\sqrt u/\lambda$ by SR40. The face error in the square is $\lesssim B^2/\lambda$, the full gradient square and bracket together $\lesssim(l+B\sqrt l)/\lambda^2$. Thus the divergence is $o(l^{-1/2})$. The singleton residual and product correction cost $\lesssim l B/\lambda$, using the same-color bracket, including the whole-box loop comparison on the trunk. The result is $o(l^{-1/2})$ per row. Now [AN34 (5),(7)](scalar34.md) bounds the row norm by an absolute constant times its coefficient norm plus this error and sums the **squares** of the odd row bounds with cost at most three. Use (2)–(4) to return to the tree. This proves (1). All constants in the surviving term come from the elementary and angular bounds. This calculation keeps the true periodic return or its Perron limit, including the adjoint propagation between marked rows.

**Limits and tests.** [Exact powers](tree41.py), [log](TREE41.txt). At $\lambda=l^{6/5}$ the opposing costs $l^2 B/(\lambda j)$ and $l^2 j/\lambda^2$ meet. A deterioration there says nothing about a mass. At smaller $\lambda$ try a second-moment estimate for the product of two residuals, before taking an absolute value against a high moment of the rotation. An initial search of main and open PRs for Wilson gauge averaging and maximal correlation supplied no such estimate. No numerical or empirical premise.
