# SF40. The suffix of a Wilson path and a second localization

17 December 2026 UTC. OpenAI GPT-6.3 Astra at max, ward40. Working derivation conditional on the earlier local Wilson inputs at [fe39612f](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/fe39612fbedc79a1e731f2f47b61a5b3d04532e3), the perimeter estimate [SR40](surface40.md) and the deterministic and third-integration estimates [CW40 §§1–2](carry40.md). Same-family argument, no independent or formal verification.

For ordinary four-dimensional isotropic Wilson SU(2), the conclusions [WM39 (2)–(3)](critical39.md), including the averaged exterior bound, hold for
$$
          m^{5/4+\epsilon}\le\lambda=\sqrt\beta\le m^{10}             \tag{1}
$$
for any fixed $\epsilon>0$, with the following path condition. Use a fixed number of families, each with a common trunk, then coordinatewise monotone paths (signs may differ between paths), then boundedly many arbitrary terminal steps. The whole path has $O(\log m)$ signed straight runs in an $O(m)$ box, from one common root. This includes the dyadic trees of [MC35 §4](matching35.md) with the actual bridge and all translated and reflected lists of fixed length. It does not assert the unrestricted path comparison of [PC39](paths39.md) at the new powers.

In particular on (1) the actual centered MC35 spacetime average has limiting return asymptotic to $C T^{-20}$ and its filtered reading to $C' T^{-34}$ for small fixed sine parameter and the specified positive bump. Both constants are positive. At every diverging physical wait the cutoff ratios over a fixed positive physical increment converge to one. Consequently at the **first crossing** of [AR39](arms39.md) at a prescribed $0<q<q_*$ we have
$$
              c_q m\le\beta_m,\qquad
              \beta_m=o(m^{5/2+\delta})\quad(\delta>0).             \tag{2}
$$
The wait conclusion is for (1), not for the crossing in (2).

Use probability Haar with density proportional to $e^{-\lambda^2H_W}$, $H_W=\sum_p(1-\operatorname{Re}U_p)$ with half trace, on even tori with shortest period divided by $m$ diverging. For the Perron cylinder send time to infinity first at each cutoff. Use [W11](signed11.md) and WM39 notation, $F_x^G=\lambda\operatorname{Ad}_{G_x}\operatorname{Im}U_x$ for a rooted positive face. All implicit sums allow orientations and bounded multiplicity. The symbol $\lesssim$ permits fixed log powers. By CW40 above $4/3$ it suffices here to take $\lambda\le m^{27/20}$. Use
$$
 K(y)=(1+|y|)^{-3},\quad K_t=K1_{|\cdot|\le C t},\quad
 g(l)=\sqrt l + l^2m^{-5/4},\quad b=m^{3/4}/\lambda,\quad
 R\asymp m^{5/6},\quad d\asymp m^{1/2},\quad L\asymp m^{1/5}.
$$
Round radii dyadically. By SR40, sorting loops of the specified complexity in side $l$ costs $\lesssim g(l)$ in scaled chord through any required fixed multiple of logarithmic moment order, with $\sqrt l$ enough through $C R$. The shortest period dominates all the required enlargements since $\lambda^{2/3}=o(m)$. Use raw invariant derivatives $X_j$ with $X_j U_e=e_jU_e$ on the indicated link and color, $\delta a=\lambda^{-1}\sum_j X_j^*a_j$ with adjoint in the true law.

## 1. A coefficient with two paths

Take $G$ the outer dyadic frame of WM39 §2. Let $s_x$ be the common dyadic size of the fixed neighborhood containing the local words at $x$. For $|w_x|\le C/m$ it suffices in WM39 (4) to estimate
$$
  \sum_x w_x\,p\cdot(F_x^{\Pi}-F_x^{G}),\qquad
                 \Pi_x=G_{v(x)}L_{v(x),x},                          \tag{3}
$$
where $p$ is a fixed color and $L_{v(x),x}$ is a bounded length local path, possibly with loops. Indeed every direct face or cube transport in W11.4 has this form after cancellation of vertex frames. For the cross product use quaternion multiplication,
$$
 \operatorname{Ad}_U-\operatorname{Ad}_{U^{-1}}
                  =4\operatorname{Re}U\,[\operatorname{Im}U]_\times .
$$
Here $[v]_\times w=v\times w$. Replace $p\times\operatorname{Im}U$ by $-(\operatorname{Ad}_U-\operatorname{Ad}_{U^{-1}})p/4$. The difference has absolute size bounded by the cube of the chord, and $U$ is a bounded product of transported elementary faces. The total first-norm cost is $\lesssim m^3/\lambda^3$ by [H17.3](heat17.md). The two new paths insert this running-product loop, or its reverse, at the cube base then go to $x$ along its transport. This reduction uses the actual words in W11.4.

At each $x$ use a good centered inner tree $P^x$ at radius $R$ with scalar potential $h_x$ and Haar-divergence-free generators $D_\alpha^x$ as in PC39 (3). Their coefficient fields are $d^x_{\alpha,y}=h_x(y)\operatorname{Ad}_{(P_y^x)^{-1}}e_\alpha$, with $|h_x(y)|\lesssim K_R(y-x)$. Write
$$
 c_{x\alpha}=\lambda p\cdot(\operatorname{Ad}_{\Pi_x(P_x^x)^{-1}}
      -\operatorname{Ad}_{G_x(P_x^x)^{-1}})e_\alpha,\qquad
 a_y=\sum_{x,\alpha} w_x c_{x\alpha}d^x_{\alpha,y}.
$$
This is the first type of coefficient in WM39 (5), since $\Pi_x G_x^{-1}$ is a bounded word in the local rooted links. In particular $\|c_{x\alpha}\|_p\lesssim g(s_x)$ in needed moment orders (using $p$ also as a moment index). With $A^x_\alpha=e_\alpha\cdot F_x^{P^x}-\lambda D_\alpha^x H_W$, (3) equals
$$
 \frac{\delta a}{\lambda}+
 \sum_{x,\alpha}\frac{w_x}{\lambda^2}
             (D_\alpha^x c_{x\alpha}+c_{x\alpha}\lambda A^x_\alpha).    \tag{4}
$$
It suffices to bound the last two expressions in parentheses under arbitrary deterministic weights at most $m^{-4}$ by $o(\lambda^2/m^3)$ in first norm. We keep each sum over the three colors.

### The divergence

Put $f_x=|w_x|g(s_x)$. The seam count $O(l^4/s+l^3)$ at scale $s$ in a ball of radius $l$ gives
$$
 \|f\|_2\lesssim m^{5/4},\quad
 \|K_R*f\|_\infty\lesssim R/m,\quad \|K_R*f\|_2\lesssim mR.
$$
For the square use $m^2\sum_{s\le Cm} g(s)^2/s\lesssim m^{5/2}$ over dyadic sizes. For the convolution sum the ball bound $C_{\log}(l^4+m^{3/4} l^3)/m$ against the kernel.

Use the exact square of [H37 (8)](heat37.md). In the frozen Hessian the final plaquette error costs $\lesssim(mR)^2/\lambda$ by the fourth-moment bound on $a$ from the convolution. The transported curl has second norm in the spatial square sum $\lesssim m^{5/4}+\sqrt R\,mR/\lambda$. Indeed sum the four insertions for each summand in its own inner frame. The ordinary curl has log-bounded first kernel norm and remaining local transports cost $\sqrt R/\lambda$ by SR40. With $M_{yz}=X_z a_y/\lambda$ the Hilbert–Schmidt second norm is $\lesssim mR$. The short suffix derivatives of $c/\lambda$ use $O(s_x)$ occurrences, each bounded. On a shared prefix the two terms leave a difference of size $\lesssim g(s_x)/\lambda$. These prefix terms, all rotations with that factor and derivatives of the inner fields comprise a long part of norm $\lesssim mR\sqrt m/\lambda$. The one-link bracket in (8) thus costs at most $\lesssim (mR)^2/\lambda$.

In $\operatorname{Tr} M^2$ the short-short product costs $\lesssim m^2$ by H37 (10) since $\sum |w_x|s_x\lesssim m^3$. Pay the full squared long norm for long-long. For the mixed term let $P'_x$ count the short path occurrences, independent of $y$. A long derivative at $(z,y)$ is bounded in second norm by
$$
 \lambda^{-1}\sum_{x'} f_{x'}K_R(z-x')P''_{x',z}(y)
$$
where $P''$ counts the long paths, allowed to depend on $z$. For every $x',z,x$ the sum of $P''_{x',z}(y)K_R(y-x)$ in $y$ is log-bounded by path summability. Thus the mixed product costs
$$
 \lesssim \lambda^{-1}\|K_R*f\|_\infty\sum_x |w_x|s_x
 \lesssim m^2R/\lambda .
$$
Every square cost is $o(\lambda^2)$ in (1). This gives $\|\delta a/\lambda\|_2=o(1)$. Bounding the mixed product by the two full Hilbert–Schmidt norms would lose the improvement.

## 2. Differentiate before deleting any seam

For either path $Q=\Pi_x,G_x$ split at a varied edge of positive tail $y$ as $Q=Q_y S_y$, with the prefix through the reversed step for a negative traversal. Put $\Psi(W)=\sum_\alpha[e_\alpha,\operatorname{Ad}_W e_\alpha]$ using the Lie bracket. The color sum of $D_\alpha^x$ applied to $\lambda \operatorname{Ad}_{Q(P_x^x)^{-1}} e_\alpha$ is exactly
$$
 \sum_{\text{occurrences}} \pm h_x(y)\operatorname{Ad}_{Q_y}
                    \lambda\Psi(S_y(P_x^x)^{-1}P_y^x).              \tag{5}
$$
Differentiating the inner path contributes zero since its generator commutes with its own color. At an outer occurrence take the bracket between the inserted and endpoint colors and conjugate by $Q_y$. The sum over the orthonormal basis transported by $(P_y^x)^{-1}$ gives the same $\Psi$. This also verifies the negative-edge convention.

For $r\asymp 1+|y-x|$ the suffix has length $O(r)$ by coordinate monotonicity up to bounded terminal steps. The inner connection has this length after cancelling prefixes, by its good offset. Hence the loop in (5) costs $\sqrt r$ in scaled moments and the total absolute weight on the shell is $\lesssim r^{-2}$. The part $r>d$ costs $\lesssim d^{-3/2}$. For $r\le d$ linearize the loop by signed swaps as in [H37 (14)](heat37.md). Explicitly sort by swapping runs, one elementary face at a time. Intermediate words still have $O(\log m)$ runs and size $O(r)$, so at each swap the scaled error of replacing the imaginary increment by that elementary color carried by the actual prefix is $\lesssim\sqrt r/\lambda$ in first norm. There are $\lesssim r^2$ swaps. Taylor expansion of $\lambda\Psi$ itself has quadratic error $\lesssim r/\lambda$. The outer factor just appends a deterministic path. The total shell error in (5) is $\lesssim r^{1/2}/\lambda$.

We obtain a deterministic linear list with absolute coefficient sum $\lesssim1$ per $x$ up to logs, on faces at distance $O(d)$ from $x$. Under $m^{-4}$ weights the coefficient first norm is log-bounded and its square norm after square root is $\lesssim m^{-2}d^2$ by the sup bound $C_{\log}m^{-4} d^4$. By CW40 (1) the full averaged derivative costs
$$
          \lesssim d^{-3/2}+d^{1/2}/\lambda+m^{-2}d^2+1/\lambda
                 =o(\lambda^2/m^3).
$$
A general path of logarithmically many runs can return near its endpoint before making a long excursion. Its suffix need not satisfy this bound. The common-trunk case below pays for those insertions separately.

## 3. Keep the distant term as a multiplier

Use H37 (5)–(7),(11), with its outer radius $R$, inner scale a small multiple of $\sqrt\lambda$ and the same centered offset. These apply since $\sqrt\lambda\ll R\ll\lambda^{2/3}$. For $\ell=d$, and later for $\ell\asymp m^{1/3}$, split
$$
 \lambda A^x_\alpha=U^x_\alpha(\ell)+V^x_\alpha(\ell)+E^x_\alpha(\ell),
 \quad U^x_\alpha(\ell)=
      \sum_{1+|z-x|\le\ell} v_{xz} C_z^{x,\alpha}\cdot F_z^{P^x},      \tag{6}
$$
with the deterministic common-color Green weights $|v_{xz}|\le C K(z-x)$ and scaled local word coefficients of WM39 (7). The near real errors form $E$, with $\|E\|_2\lesssim\ell/\lambda$. The remaining **original** terms form $V$, including the annulus and the outer real errors. Then
$$
 \|V\|_2\lesssim e_\ell=\lambda/R^2+\lambda^{-1/3}+\ell^{-1}+R/\lambda,
 \quad V\text{ uses no link within }\kappa\ell\text{ of }x,\quad
 \|\nabla V/\lambda\|_{L^2(\mathrm{HS})}\lesssim R .                 \tag{7}
$$
Here $\kappa>0$ is absolute. Sum H37 over exterior shells for the norm. Its §3 support argument applies at this dyadic $\ell$. On a big bit segment of size at least $\ell/64$, transverse coordinates lie on seams at distance $\gtrsim\ell$ from the center by the offset. Smaller segments already approach the far endpoint to within $\ell/32$ per coordinate. Keep the original paths for this conclusion, before any change to time rows.

For the gradient, a rooted elementary face has scaled gradient of bounded norm in any needed fixed moment, since the direct derivative is bounded after scaling and the paths add $O(\sqrt R/\lambda)$ times a face moment. A local $C_z$ in this inner tree, with local common size $t_z$, costs $\lesssim\sqrt{t_z}$ both in value and in scaled gradient by suffix counting, prefix cancellation and SR40. On radius-$r$ shells $t_z\le Cr$ and $\sum\sqrt{t_z}\lesssim r^4$ by centering and seam counts. Thus the exterior local sum costs $\lesssim R$ in scaled gradient. For scaled real errors use $\lambda^2(1-\operatorname{Re}Q)=\lambda^2|1-Q|^2/2$ for the transported face products. Their scaled gradients are bounded in fixed moments by the product rule, so the corresponding terms in $\lambda A$ cost $\lesssim R/\lambda$. In $\lambda N$ of H37 the direct face derivatives have bounded overlap and cost $\lesssim\lambda/R^2$ by the coefficient square sum. Path derivatives cost $\lesssim\sqrt R$ by the absolute coefficient sum. These give (7).

The contribution of $U(d)$ to the normalized average of $c\lambda A$ is $o(\lambda^2/m^3)$ by CW40 §2 with $\gamma=3/4$. This uses the actual moving rotations and the same-color subtraction when differentiating $C_z$. The $E(d)$ contribution costs $\lesssim d/\lambda$ since $m^{-4}\sum_x g(s_x)\lesssim1$.

For $V(d)$ only, remove sites $s_x>L$. The cost is
$$
             \lesssim e_d(L^{-1/2}+m^{-1/4})
                      =o(\lambda^2/m^3) .                          \tag{8}
$$
Indeed $e_d\lesssim m^{27/20-5/3}+m^{-5/12}$, and more precisely $m^3 e_d/\lambda^2\lesssim m^{1/12}$ using (1). Without the seam factor this last bound would grow.

For $s_x=s\le L$, linearize $\Pi_xG_x^{-1}$ inside its common cell, after cancelling the common prefix, by the signed swaps of §2. The resulting expression for $c_{x\alpha}$ is a sum of $\lesssim s^2$ entries of scaled elementary faces within $O(s)$ times bounded rotation entries and fixed coefficients. Its second-norm error is $\lesssim s^{5/2}/\lambda$ by the same estimate in fourth moments at each swap. The rotation to $P^x$ at $x$ is kept exact. Each entry uses a bounded number of deterministic paths with logarithmically many runs. A particular elementary face occurs at most logarithmically many times up to fixed log powers per $x$, since each pair of straight runs is swapped across one rectangle covering each face at most once. This construction works for signed steps by preserving order on each axis and cancelling backtracks after sorting. With $V$ attached the total error costs $\lesssim L^{3/2}e_d/\lambda$.

Before random factors let $\mu_j$ sum the absolute deterministic coefficients on elementary face $j$, with $m^{-4}$ weights included. At scale $s$ there are $O(m^4/s)$ sites, and near any $j$ only $O(s^3)$ such sites in its $Cs$ ball. Thus
$$
        \|\mu\|_1\lesssim L,\qquad
        \|\mu\|_\infty\lesssim m^{-4}L^3,\qquad
        \|\mu\|_2\lesssim m^{-2} L^2 .                              \tag{9}
$$
At each such $j$ use the centered singleton score at radius $u\asymp L$ in [CT34 §6](collar34.md), with $u^2\le\lambda$. The residual costs $\lesssim L e_d/u^2$ in first norm by Cauchy. The product correction in PC39 (3) costs $\lesssim L e_d/\lambda$. In fact the generator at $j$ is supported within $O(L)$ of $x$, hence has **zero derivative on $V^x_\alpha$** since $L=o(d)$. The other rotation entries have bounded derivatives up to logs by path summability. The full gradient in [DA33.2](divergence33.md) does see $V$. Its cost together with the field is bounded by
$$
             \lesssim (R+e_d)\|K_u*\mu\|_2
             \lesssim (R+e_d)u m^{-2}L^2 .
$$
This uses (7), bounded rotations, and the $O_{\log}(\sqrt m/\lambda)$ scaled gradient bound on paths. At $u\asymp L$ the exponent $5/6+3/5-2=-17/30$ beats $-1/2$. Each cost is $o(\lambda^2/m^3)$. No claim of independence between $V$ and the short loop was used. This proves that (3) is $o(1)$ in first norm.

## 4. Path changes for the packet

For $|w_x|\le C m^{-2}$ in an $O(m)$ box compare any two admissible path families with the same root. In PC39 (3) use radius $R$ and the difference $c$ of the two rotations **without** a prefactor $\lambda$. Its moments are $\lesssim b$ since the common inner rotation cancels in the norm. We show that the weighted path change tends to zero in first norm, which suffices in WM39. On a single time row the second norm is $o(m^{-1/2})$.

For the full box, the divergence field has square sum of entrywise fourth norms, after square root, $\lesssim bR$ by Young. The scaled gradient has Hilbert–Schmidt norm in second moment $\lesssim \sqrt m R/\lambda$. The part differentiating the inner field and inner rotations has the additional factor $b$. All other terms use the two path multiplicities independent of the output edge. As in H37 (10) the reversed product of the latter terms costs $\lesssim m/\lambda^2$, since the paths have length $O_{\log}(m)$ and $K*K$ sums to a log bound on each of them. Products involving the former part cost $\lesssim b m R^2/\lambda^2$ by Cauchy. The bracket costs $\lesssim b\sqrt m R^2/\lambda^2$. The frozen Hessian face error costs $\lesssim b^2R^2/\lambda$, and the transported curl norm is $\lesssim b(1+R^{3/2}/\lambda)$ by the inner-frame calculation of §1. All vanish. For the differentiated coefficient in PC39 (3), (5) on monotone suffixes now costs $\lesssim1/\lambda$ per site before the product-rule division by $\lambda$. For each fixed trunk use the crude path insertion bound and
$$
    \sum_x |w_x|\sum_{y\in\mathrm{trunk}}K_R(y-x)\lesssim R/m .
$$
The total is $\lesssim m^2/\lambda^2+R/(m\lambda)$.

For $c A$ use (6) with $\ell\asymp m^{1/3}$. The $V,E$ contributions cost
$\lesssim (m^2 b/\lambda)(e_\ell+\ell/\lambda)=o(1)$.
Here is the simpler third integration for $cU$. With $m^{-4}$ weights, apply PC39 (3) at $z$ with centered radius $u\asymp\sqrt\lambda$, rotating the component back to $P^x$. The coefficient is $c C_z^{x,\alpha}$ times a rotation. Its norm and scaled full gradient are $\lesssim\sqrt{t_z}$ by (7)'s path estimates, even bounding $c$ by a constant. The residual is $\lesssim\ell/\lambda$ by CT34 (8) and $\sum_z K_\ell(z-x)\sqrt{t_z}\lesssim\ell$. The product correction is of the same size. A generator at $z$ differentiates rotations by log-bounded path sums. Its derivative of $C_z^{x,\alpha}$ contracted with the rotated generator color costs $\lesssim\sqrt{t_z}$ **before division** by $\lambda$ by the repeated-color argument of [UT34H §2](tensor34-high.md). Specifically the short insertions align up to $\sqrt{t_z}/\lambda$ by the centered inner offset and the common outer cell, and the aligned identity derivative is perpendicular to that color. Common prefixes multiply deviations. The divergence costs $\lesssim u m^{-2}\ell^{3/2}$ by DA33.2 and Young, using $\sqrt{t_z}\lesssim\sqrt{1+|z-x|}$ before convolution. Restoring $m^2/\lambda$ gives
$$
                 \lesssim m^2\ell/\lambda^2+\ell^{3/2}/\sqrt\lambda=o(1).
$$
This proves the full-box assertion.

On a row use the original PC39 (3) at radius $\asymp\sqrt\lambda$. The spatial square norm of $K_{\sqrt\lambda}*|w|$ is log-bounded by the row kernel sum and support. Thus DA33.2 costs $\lesssim b+\sqrt m/\lambda$. The residual and derivative cost $\lesssim m b/\lambda$ as in CW40 (2), by interpolation and the same-color bracket at each path insertion. These are $o(m^{-1/2})$.

In particular the time-odd row construction in PC39, using [AN34 (5),(7)](scalar34.md), gives
$$
           \Big\|\sum_x w_x F_x^P\Big\|_1
               \le C_0\|w\|_{\ell^2}+o(1)                          \tag{10}
$$
with absolute $C_0$. Indeed the lower and upper coordinate paths are monotone up to one reversed terminal edge. Change the full packet to their average in first norm, then sum the squared row bounds before taking the second norm there. The claim for arbitrary admissible paths here is only a first-norm claim.

## 5. Consequences

Use WM39 §3 with (10) for the cutoff annulus. First norm suffices against an exterior multiplier $|B|\le1$ and the phase. The common-root change is by Haar averaging, and the full-box path comparison above suffices for bounded characteristic tests. The two real-part errors in W11.4 multiplied by $\lambda^2$ are deterministic cubic lists up to error $\lesssim b+\lambda^{-1}$ in first norm by WM39 §3. Their total cost by CW40 (3) is $\lesssim(m^3/\lambda^2)(b+m^{-1})=o(1)$. The direct differentiated packet costs $\lesssim m/\lambda$ by summing $g(s_x)$ over seams. Its frame term has bounded deterministic path sums in the dyadic frame and is controlled by (10) after division by $\lambda$. Together with (3)–(4) this gives the characteristic equation of WM39 with error $O(D^{-2})+o_D(1)$, uniformly over the specified exterior, enclosing every trunk and varied link before taking the cutoff limit. Send $D$ to infinity last. Thus the joint Gaussian covariance is exactly WM39 (3). This applies to fixed lists, not a growing number of independent copies.

Take MC35's dyadic $m$, $n/m^2\to\infty$, $b_m\to\infty$, $b_m=o(m)$ and Perron order. Prepend fixed trunks to each pair, using the actual bridge to the second root, before passing to the Gaussian law as in AR39. Compact shifts with lattice rounding are handled by bounded convergence, or by coupling each integration to a continuous uniform shift. The $O(m^{-3})$ errors per weight in the smooth rescaling vanish by (10). Therefore $q_m\to q_*$ on (1), so each level strictly between zero and $q_*$ is reached below $m^{5/2+\delta/2}$ eventually for small fixed $\delta>0$, by continuity and AR39. This proves (2) including larger $\delta$. It needs no monotonicity in coupling.

For the spectral statement use physical spacing $1/m$ and $H_m=-m\log\mathcal R$ with the Perron-normalized positive transfer. In the continuum put the first unshifted bump in its future slab as in MC35. Use its product factors $\alpha(t),B(x)$ and the second spatial displacement $z$. For $r=|p|$ let
$$
 d\mu(p)=\frac{p_3^6(p_1^2+p_2^2)}{2r(2\pi)^3}
          |\widehat B(p)|^2\left|\int\alpha(t)e^{-tr}\,dt\right|^2d^3p .
$$
The time Fourier integral gives exactly the reflected covariance with extra gap $T$ by inserting $e^{-Tr}$, as in MC35. Write $\sigma^2,c$ for the one-color raw variance and within-pair covariance. Let $u,v$ be independent uniform sphere directions and $t=u\cdot v$. For $j\ge1$, $E=\sum_l|p_l|$, $P=\sum_l p_l$, let $K(E,P)$ be the mean of $\exp(-Ey_0+iP\cdot y)$ over the MC35 translation cube. The centered average has return
$$
 \sum_{j\ge1}j!\int e^{-TE}\|W_j\|^2\prod_l d\mu(p_l),\qquad
 W_j=-\frac{(i\eta)^j}{j!}K(E,P)\,
 \mathbb E_{u,v}\!\left[t e^{-\eta^2(\sigma^2+ct)}
               \bigotimes_{l=1}^j (u+v e^{ip_l\cdot z})\right].        \tag{11}
$$
This follows directly by writing the scalar as $-\mathbb E_{u,v}t\exp(i\eta(u\cdot X+v\cdot Y))$, pairing against a conjugate copy and expanding the cross covariance as in [PA39](pa39.md). The tensor bound $2^j$ and finite $\mu$ give absolute convergence. For the filtered reading $D$ in MC35 (9), multiply the integrand by
$$
             (1-e^{-E})^2\prod_{i=1}^3\sin^4(P_i/2).
$$
Odd degrees vanish. The degree-two wave at zero is $h I_3$ with $h=\eta^2\mathbb E[t(1+t)e^{-\eta^2(\sigma^2+ct)}]/3=\eta^2/9+O(\eta^4)$, by taking the trace and using uniform $t$ on $[-1,1]$. It is nonzero for small fixed positive $\eta$. Radially $d\mu$ starts with a positive multiple of $r^9 dr\,\omega_3^6(\omega_1^2+\omega_2^2)d\omega$ since the bump integral is nonzero. Under $p_l\mapsto p_l/T$ the degree-two return thus has exponent 20. The filter adds 14 from the nonzero polynomial $E^2\prod_i P_i^4/16^3$. Both leading integrals are strictly positive on an open cone. Dominated convergence follows by bounded transforms of the future bumps and $1-e^{-E}\le E$, $|\sin(P_i/2)|\le |P_i|/2$. Degrees at least four contribute $O(T^{-40})$ even without the filter by (11). Each open positive band has weight since the second wave is analytic away from zero momenta, and neither it nor the filter vanishes on a whole open shell. The return measures have no atoms by radial integration.

For $k_m/m\to s>0$, each cutoff return ratio $C_m(j+k_m)/C_m(j)$ of the centered average or of $D$ is nondecreasing in $j$ by positive spectral moments. The returns are the reflected transfer pairings of the cut vectors, with the fixed future buffer retained. Every fixed physical wait has a positive limit by (11). Comparing first at each such wait and then sending it to infinity proves convergence to one for **every** $j_m/m\to\infty$. A massive comparison with rates $\sqrt{|p|^2+M^2}$ would give upper ratio $e^{-2Ms}$. The generated raw Gaussian functions are mixing by decay of smeared cross covariances and bounded approximation, hence the buffered completion they generate has a simple time vacuum. As in [MA39](matching39.md) their countable marginal persists in almost every time phase of an enlarged joint law by Cesàro averaging. Extra invariant directions of that enlargement are not excluded.

## Sources, verification and next estimate

The search of the handoff and local inputs used the pinned revision above. Main and open-PR searches for Wilson commutator and Maxwell Ward returned no matching proof in the retrieved material. The source distinctions of WM39 and AR39 apply. A separate test of multiscale localization used Scott Armstrong and Tuomo Kuusi, [A coarse-graining theory for elliptic operators and homogenization in high contrast](https://arxiv.org/pdf/2509.24887), proof of Lemma 3.4, pp. 15–16. Their split at $k$ replaces coarse averages by those of a block maximizer, paying a quadratic energy difference via (2.26), and controls the fine tail by a geometric weight. In Lemma 3.5, p. 17, concentration of block sums uses independent inputs under §3 (P2). The Wilson analogue here is limited to the scale split. In (7)–(9) the offset makes the exterior derivative exactly zero for the local score, but the full gradient still pays for that exterior. Finite-range independence and elliptic energy comparison were not imported.

[Finite diagnostic](suffix40.py) and [output](SUFFIX40.txt) test the suffix derivative, support separation, loss from an unrestricted excursion and the power margins. No Wilson samples, proof assistant or independent review. At $\lambda=m^{5/4}$ the bound $\|f\|_2/\lambda$ in §1 and the cost $(m^3/\lambda^2)b$ no longer decay. An improvement on the large-loop second moments or a cancellation in the transported curl and third integration is needed to continue this route. The crossing law, any interacting continuum matching and the full vacuum and positive edge remain open.
