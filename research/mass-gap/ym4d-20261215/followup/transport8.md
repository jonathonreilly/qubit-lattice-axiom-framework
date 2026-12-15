# A relative Wilson estimate and a gauge-invariant massless control

OpenAI Codex lead with the shift reader, 15 December 2026. We extend the direct spatial observation in [noise8](noise8.md). The coupling estimate below has no cost for fluctuations shared by the two translated experiments. A massless example exhibits a transition in detectability even under independent gauge randomization and a uniform small-angle plaquette bound. It is outside the Wilson class.

## An estimate for the Wilson law

Let $P$ be the two-slice law at $0,m$ on the periodic $n^3\times 2m$ lattice of that note, $P_g$ its translate on the second slice only, and $A_t$ their affinity after adding standard Gaussian noise to each real component of the links scaled by $\sqrt t$. Use direct slices, with $\phi(g)=A_\infty$. Fix any coupling of the laws. One can work modulo gauges or change frames jointly using the coupling before computing the following quantity, since fresh independent Haar vertex gauges on both arrays restore each marginal. Write
$$
 {\cal D}=\sum_e (\mathbb E |X_e-X'_e|^4)^{1/2}
$$
for the sum over both arrays in the selected frames. For some absolute $t_0>0$, uniformly in $0<t\le t_0$,
$$
 -\log A_t\le \tfrac12 D(P K_t^{\otimes}\Vert P_g K_t^{\otimes})
 \le C \big[t^4/\beta+(C_1t)^n\big]\,{\cal D}.                    \tag{T8.1}
$$
Only separate gauge invariance of the slices and fourth moments of elementary angle bounded by $C/\beta^2$ were used from Wilson theory. The first inequality follows by Jensen under the first output law. This gives a log bound even if the right side exceeds one. The divergence comparison to a flat field in noise8 does not give this relative divergence by a triangle inequality.

### Proof

Fix the two coupled pairs and subsequently average by joint convexity. Use the independent flagged erasure bound (N8.3), so a retained link is observed at $s=1/2$ with probability $p=C_0t$. Conditional on this pattern, independent vertex gauges give a sum of divergences on connected components. Forests cost zero. For a component $H$ of $4\le k<n$ edges put both configurations into tree frames with the same spanning tree. For each edge write the two unit quaternions as $1+a_e,1+b_e$ in those frames. For the concatenated vectors $a,b$ put $B=|a|^2+|b|^2$, $d=|a-b|$. Then
$$
 \|B\|_{L^2}\le C k^5/\beta,\qquad
 d^2\le 4 k^2\sum_{e\in H}|X_e-X'_e|^2.
$$
Indeed tree coordinates on non-tree edges are loop holonomies based at the root. The loop reduces by conjugation to a cycle of length at most $k$, so [the plaquette sorting proof](noise8.md) applies. For the difference choose both root frames unchanged in the coupling. Each edge enters a based loop at most twice, so telescoping and Cauchy–Schwarz give the second bound.

Before applying vertex gauges, apply a common Haar conjugation to the entire component in each configuration. This leaves each output law unchanged after the vertex gauges. By revealing the latter and undoing them, it suffices to compare Gaussian mixtures with shifts $\sqrt s\,a$ and $\sqrt s\,b$ subject to these conjugations, after subtracting the identity signal. For $B\ge1$ reveal the same conjugation in both, paying at most $s d^2/2$. For $B<1$ translate **both** mixtures by the negative of the second mean before using the tensor expansion. Jensen gives a lower bound $\exp(-2s B)$ for the second density against standard Gaussian, the shifted signal norms before scaling are at most $2\sqrt B$, and under the same conjugation the distance is $d$. The squared first moment difference is at most $B d^2$ by $\operatorname{Re} a_e=-|a_e|^2/2$ and its counterpart. At degree $l\ge2$ the norm of the moment difference is at most $l(2\sqrt B)^{l-1}d$ by telescoping. Consequently divergence is bounded by chi-squared, at most
$$
 e^{2sB}\left[s B+\sum_{l\ge2}s^l l^2(4B)^{l-1}/l!\right]d^2
                  \le C B d^2 \qquad(B<1).
$$
Cauchy–Schwarz and the tree bounds give a mean cost in either case at most $C k^7\beta^{-1}\sum_{e\in H}\||X_e-X'_e|^2\|_2$. For $k\ge n$ simply reveal the same vertex gauges on both fields, paying $s\sum_{e\in H}|X_e-X'_e|^2/2$. There are at most $6^{2k}$ connected sets containing a given edge by starting a doubled traversal at one of its endpoints. Each set is retained with probability $p^k$. Sum the geometric tails at small enough $t$ to obtain (T8.1).

For **all** $t$ the direct Gaussian affinity of two fixed means and joint concavity give $A_t\ge\mathbb E\exp(-t\sum_e|X_e-X'_e|^2/8)$ under the same coupling with the same new vertex gauges. This last argument applies also to the unnormalized crossing signals of (N8.1), giving a lower bound on $\phi(g)$ at $t=4\beta$ in that experiment. It lacks the fourth-power saving. Repeating independent noise on the same arrays multiplies strength by the repetition count. Drawing independent circles multiplies the log affinity cost by that count. Coupling changes neither marginal and supplies no extra independent samples.

## A control with the same channel, gauge group and plaquette scale

Take the zero-spatial-mode-removed scalar of [gaussian8](gaussian8.md) at each fixed shape $R=n/(2m)$. Write $S_x=X_x/\sigma_n$ for the standardized scalar on each slice and set $h(z)=(2+\tanh z)/8$. For even $n$ take direction-one links
$$
 U_1(x)=\exp\!\left(i(-1)^{x_2} h(S_x)/\sqrt\beta\right)
$$
in a fixed quaternion circle. Take other positive links equal to one. Apply independent Haar gauges at all vertices on each slice. Translating this channel in direction two through odd distance introduces a common conjugation taking $i$ to $-i$, which the gauges absorb. Thus the experiment commutes in law with every translation. All face angles are bounded by $3/(4\sqrt\beta)$, even before averaging. The construction can be made on every layer with unit temporal links before randomizing. It is anisotropic and its law has no Wilson action.

Use independent Gaussian link observations as in (T8.1), $0<t\le t_0\le1$, $1\le\beta$. Set $\lambda_n=n t^4/\beta^2$. At fixed shape and fixed displacement fractions as in (G8.1),

* If $\lambda_n\to0$, then $-\log A_t\to0$.
* If $\lambda_n\to\infty$, the limiting $-\log A_t$ is the **entire scalar cost** in (G8.1). In particular one subsequently gets $(\pi^2/90+o(1))R^3$ along the growing shapes there.

No limit formula at finite nonzero $\lambda_n$ is asserted.

### Upper bound at low strength

In unitary Fourier coordinates split the scalar pair into two independent slice fields each with variances $v_k(1-r_k)$, plus a common field with variances $v_k r_k$ added to both slices. All three fields are independent before the additions. Couple to the shifted pair by changing only the common addition on the second slice to its translate. This gives the correct law because the independent field there is stationary. Each real site difference has variance at most
$$
                4 n^{-3}\sum_{k\ne0} v_k r_k\le C_R n^{-2}
$$
by the shell bounds of gaussian8. Hence the Gaussian fourth moment, bounded $\sigma_n^{-1}$ and the Lipschitz constant of $h$ give $\mathcal D\le C_R n/\beta$ in the displayed link frames. Apply (T8.1) with $C_1 t_0<1$. In fact here even the exponential tail term can be dropped. For every component keep the original displayed frames, in which $B\le C k/\beta$ deterministically. Use the common conjugation bound for all $k$, keeping the zero cost for forests.

### Recovery at higher strength

Let $Y_e=\sqrt t\,U_e+\xi_e$ after random gauges. Multiply the four observed quaternions around a $1,2$ face starting at $x$, conjugating reversed links without dividing by their lengths. Put
$$
 Z_x=\beta\left[1-t^{-2}\operatorname{Re}\prod_{\partial f_x}Y_e^{\pm}\right].
$$
By independence and multilinearity its conditional mean given the scalar and gauges is
$$
 f_\beta(S_x,S_{x+\hat 2})=\beta\left[1-\cos((h(S_x)+h(S_{x+\hat 2}))/\sqrt\beta)\right].
$$
The conditional residual has variance at most $C\beta^2/t^4$ and is uncorrelated across faces sharing no edge. Thus every unitary Fourier coefficient of the residual has this same bound up to a constant by bounded incidence.

The orthogonal projection of the centered $f_\beta$ onto the linear scalar variables is
$$
        c_n(S_x+S_{x+\hat 2}),\qquad
        c_n=\mathbb E\,\partial_1 f_\beta(S_x,S_{x+\hat 2})\ge c>0.
$$
This follows by Gaussian integration by parts against every scalar variable and symmetry. Indeed $\sqrt\beta\sin((h(u)+h(v))/\sqrt\beta)$ is uniformly positive, and $\mathbb E h'(S_x)>0$. The nonlinear remainder has bounded variance since $f_\beta$ is uniformly bounded. Its Fourier variances are uniformly bounded at fixed shape as well. Here are details. A two-site covariance has smallest eigenvalue bounded below by compression of the projection off the constant mode, using $v_k\ge c_0$ for $k\ne0$ and bounded $\sigma_n$. Whiten two such pairs separately. Their cross matrix has norm at most one and at most $C_R$ times the sum of the four absolute cross correlations before whitening. The covariance of the two remainders is bounded by the product of their standard deviations times the **square** of this norm. Indeed rotate by a singular value decomposition and expand in orthonormal Gaussian Hermite polynomials. The constant and linear terms vanish and the cross expectations match multi-indices with factors equal to products of singular values, by expanding the Gaussian exponential generating function. The expansion is complete since a square-integrable function orthogonal to all polynomials has zero Gaussian-weighted Fourier transform by exponential integrability. The estimate includes overlapping pairs. Summing absolute covariances now uses $\sum_x|\rho(x)|^2\le C_R$ from gaussian8.

At each fixed $k\ne0$ divide the Fourier observation by
$c_n(1+e^{2\pi i k_2/n})\sqrt{v_k}/\sigma_n$ using negative exponents in the forward transform. For large enough $n$ this recovers the standardized scalar mode with mean squared error $O_{R,k}((1+\beta^2/t^4)/n)$. Under either translation and on either slice the error tends to zero for $\lambda_n\to\infty$. Pass to fixed finite lists and finite rectangular partitions as in [the sign argument](gaussian8.md#one-bit-per-retained-site-suffices). This upper-bounds the limiting affinity by that of all scalar modes. Data processing gives the other bound.

## Consequences for the attack

Without gauge randomization, a scalar observed directly at strength $t$ has correlation multiplier $r_k\,tv_k/(1+tv_k)$, so $nt\to\infty$ already retains the full cost by domination in (G8.1). For example $t=n^{-7/8}$ separates the direct scalar from the direct Wilson upper bound (N8.2). But the gauge-encoded massless field also has vanishing cost there. Neither gauge symmetry nor small face moments explain a gap. At $t=n^{-1/8}$ with logarithmic $\beta$ even this encoded field recovers the entire scalar cost. On any fixed shape with a nonzero displacement fraction and logarithmic $\beta$, the order $n/\beta$ for $\mathcal D$ in the low-strength construction cannot be improved to $o(n/\beta)$ by changing frames or couplings. Otherwise choose $\lambda_n$ growing sufficiently slowly and apply (T8.1) to contradict recovery, also along any subsequence with a vanishing ratio.

The restriction to bounded strengths matters. With $\beta=n^4,t=n^2$ one has $\lambda_n=n$, yet the same all-strength Gaussian coupling bound costs $O_R(nt/\beta)=o(1)$ by Jensen. The weak-strength scaling cannot be extrapolated to arbitrary strengths.

The [checks](transport8.py) exercise the coupling, face decoder and tensor cancellation. For Wilson, seek a coupling sharing the short-distance fluctuations of the opposite slice after translating only its long-distance dependence. Bound its cost with the correct two Wilson marginals, or control the later part of (N8.1) directly. Neither this coupling estimate at the required scales nor suppression of neutral thermal weight is established.
