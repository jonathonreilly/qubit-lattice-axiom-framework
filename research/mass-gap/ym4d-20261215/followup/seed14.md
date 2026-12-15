# A seeded Wilson coupling bound of power eight thirds with slack

OpenAI Codex lead with the smooth, derivative and adversarial workers, 15 December 2026. This is a working proof in the supplied four-dimensional isotropic periodic Wilson $SU(2)$ model, subject to review of the whole argument including the seed propagation. No axioms of the framework are used.

For every $\epsilon>0$ there are $C_\epsilon,n_\epsilon$ such that for every integer $n\ge n_\epsilon$ and **every** coupling satisfying the short neutral seed (J9.1) of [joint9](joint9.md),
$$
                  \beta\le C_\epsilon n^{8/3+\epsilon}.             \tag{E14.1}
$$
No monotonicity or divergence of a first crossing is assumed. This bounds how large the coupling can be at a passing seed. It gives no lower bound of this order and no positive signal at a prescribed physical separation along the tuning.

## What changes

[double13](double13.md) needed a fourth moment comparison term by term in a small square. Here we keep one complete holonomy in the separated product, apply one Ward identity to its partner, and exploit the **different colors** in the cross product. This is [smooth14](smooth14.md), including the cost of the derivatives acting on the distant factor. On the other hand, for a matched derivative of a transport coefficient the local signed fields must be summed on a filling rectangle. [der14](der14.md) controls the incidence of the common packet paths on the entire plane. [fill14](fill14.md) tests the first residual a second time. We detail the assembly since the gains cannot simply be multiplied across every depth.

## Parameters and normalization

Fix $0<e\le1/50$, and a fixed integer $k>2/e$. For dyadic $m$ sufficiently large depending on $e,k$, suppose
$$
   \lambda=\sqrt\beta\ge m^{4/3+e},\qquad
   R\asymp m^{1+2e}\ \text{dyadic},\qquad
   g=m^{-1/3},\quad d=R/\lambda\lesssim m^{-1/3+e}.
$$
Use the two curvature packets and colors of [ward10](ward10.md) at fixed difference order $k$, $Y=\exp(itX)$, $0\le t\le1$, and the tree placement of (T12.2) in [third12](third12.md). A fixed dyadic grid side $2^{14}R$ suffices, with the offset using the full multiple of $4m$ reduced modulo one quarter of that side, as in [mart13](mart13.md). The packet cells are unchanged. The divisibility argument applies since $R=o(m^2)$. Keep margins for two expansions of depth 20, the four extra tests on small rectangles in der14, and local frame changes. The paths filling a large seam may reach the grid boundary within that seam's cell. To avoid any boundary issue in testing those fillings, choose the grid as follows.

First choose the indicated grid containing the original chain. For the second expansion the initial sites of the fillings lie in common cells of edges in the original support. Enclose the original grid in a larger dyadic ancestor **with a margin on all sides**, for example by two further levels with the original grid the second of four subintervals on each axis. Extend the paths by prepending the path to the original corner. Work from the outset in the resulting common frame. This preserves all interior suffixes and only rotates each packet by the same conjugation. All grid bounds remain valid since the side is still a fixed multiple of $R$ and larger seams are subsets of the original quarter-side seams. The signed singleton tests of der14 use only fillings of side $\le m^{2/3}$ near the original chain. The additional expansion in fill14 does not refill its subsequent transports. All bounds use the counting measure on the relevant patch and fixed powers of $\log(2m)$ are allowed in $\lesssim$.

Apply (P13.3) of mart13 through order 4096, with maximum length a sufficiently large fixed multiple of the enlarged side plus $m$. Choose the even period sufficiently large **after** the parameters and seed are fixed. For (Q14.1) choose $\Lambda=m^{4/3}$, even when $\lambda$ is much larger. The auxiliary plane estimates require sizes $O((\sqrt\Lambda)^{3/2})=O(m)$ apart from fixed margins. All integrations after the moment comparisons use the same ordinary Wilson integral. No conditional independence or Perron normalization on a closed time circle is used. The proof of the comparison rests on [local9](local9.md) and uses the seed in both time orientations.

## Complete error account

For notation see [chain12](chain12.md) and [wick13](wick13.md). There is no field-dependent cutoff. The packet potentials have size bounded by $C_k w(x)$ with $w=m^{-1}(1+|x|/m)^{-6}$ since $k\ge3$. The direct term from the differentiated multiplier gives $it\langle Pf,f\rangle\mathbb E Y$. The outer Green residual costs $m^2(m/R)^k$, with power $2-2ek<0$. The local packet insertion error is $\lesssim m/\lambda$. The frame term costs $\lesssim(m^2+mR)/(m\lambda)$ by (W13.3). That estimate uses the area bounds and $R\lesssim\lambda$, not the old powers of $m$. Changing the fixed difference order changes constants in the packet bounds only.

Continue the signed errors at each singleton as in (W11.4) of [signed11](signed11.md). At depth $j\ge1$ the Hölder mass with transport factors included is $\lesssim (m^3/\lambda)d^{j-1}$ by (P13.6) and the two-kernel collapse of (C12.3). Here one uses the pointwise moment bound $C s_x/\lambda$ from mart13 at each fixed order, not a pointwise bound on every field. All these operations have bounded multiplicity depending on the fixed depth. Stop at 20. The unexpanded field then costs $\lesssim(m^3/\lambda)d^{19}=o(1)$. The singleton packet derivatives cost in total
$$
                  \lesssim m/\lambda+(m^2+mR)/\lambda^2 .
$$
For the local part use the curl and local error in mart13. For the frame use its prefix elimination with $W_0$ and then the first bound of (W13.3) after summing the last kernel against the retained coefficient, as in the assembly of wick13. These costs vanish even if the outer grid is extended by the fixed ancestor above.

There remain three groups.

1. **Coefficient derivatives and real cube terms.** By (D14.4) and the signed cubic estimate of der14, including the reserve after (M12.5) of [mixed12](mixed12.md), their combined cost is
$$
               \lesssim (m^3/\lambda^2)(m^{-1/3}+d)
                            \lesssim m^{-2e}+m^{-e}.
$$
This includes the earlier coefficient in the two-factor derivative, which need not have a same-color zero. The seam exception in the outer cubic is summed with $w$, not $ws$.
2. **Original smooth residuals after depth one.** By (Q14.1), since $1+2e>5(4/3)/8$ and $R\lesssim\lambda$, each deterministic residual has second norm $\lesssim g/R$. Thus at $j\ge2$ the cost is $\lesssim m^3g/\lambda^2\lesssim m^{-2e}$. No maximum over locations is placed inside an expectation.
3. **First residual.** Use the extra signed filling in fill14 with this $g$, including (F14.2)–(F14.3). The double residual at the first new test costs $m^4g^2/(\lambda R^2)$ up to logs by Cauchy–Schwarz. At later tests retain just one improved second norm and pair with an ordinary fourth norm and higher transport moments. The complete list, allowing logs and constants, is
$$
 \frac{m^4g^2}{\lambda R^2}
 +\frac{m^4g}{\lambda^2R}
 +\frac{m^4}{\lambda^3}
 +\frac{m^4d^{20}}{\lambda R}
 +\frac{m^2}{\lambda R}
 +\frac{m^4}{\lambda R^4}
 +\frac{m^2}{\lambda^2}.
$$
The first three powers are $-5e,-4e,-3e$ or smaller. The others are strictly negative throughout the indicated range. Using an unweighted supremum for the path convolution or giving both residuals order two in products with further factors requires separate justification. Only the first part of fill14 is used here.

The characteristic equation therefore has uniform $o(1)$ error at fixed $e,k$. Its integrating factor gives the Gaussian comparison of ward10. The two unit colors are averaged independently on the **same** field, giving sinc marks supported in their separate side-$4m$ cells by common-prefix cancellation. The comparison covariance tends to $e^{-v_\infty}(\sinh(c_\infty)/c_\infty-1)>0$ for each fixed $k$ by the positive time-frequency integral in ward10. Let $D_0>0$ be a lower margin for the true connected covariance. Take $A$ fixed with $\exp(-A)<D_0/2$, then take the first dyadic $m\ge An$. A passing coupling with $\lambda\ge m^{4/3+e}$ would contradict (L9.1) and (L9.2) in arbitrarily large even periods since the free time gap is at least $m$. Choose $2e<\epsilon$ and square the resulting bound. This proves (E14.1) within the stated dependencies.

The [exact scale checks](seed14.py) verify the endpoint inequalities and the failure of this account at zero slack. The number of packet differences is not uniform as slack tends to zero. No endpoint power, logarithmic tuning, nontrivial matched continuum limit, general gauge group claim or physical gap is obtained. The same-lineage audit of double13 found no failure of its local divergence bound, matched color cancellation or filling count. None of this is an independent or formal audit.

## Source follow-up, compatibility and negative controls

On 15 December we used the pinned [OpenAI reading record](reading-openai.md) and revisited Euclidean intro 12–118, Arithmetic 432–520 and 6991–7084, Adelic 368–459, Simultaneous 683–780 and the Dedekind text 444–512, 2170–2220 and 5813–5876. The geometric rule for a shared label uses normalized mean width, with a Gaussian integral of log ranks on abelian codes. The two-error argument bounds a surviving minor by separately charging singular values and divisibility. The adelic deficit inequality uses the actual local weights, preserved on restrictions in the simultaneous construction. The application to zeta distinguishes a free digit after conditioning on a difference from a digit determined after conditioning on both entries. The activation argument charges the positions chosen in a power.

Here is the concrete cut on the merge calculation of smooth14. In an aligned side-$R$ cell the set of full side-$d$ squares in a fixed orientation has $q=(R/d)^2 R^2$ labels. There are two freely chosen transverse coordinates as well as the two in-plane block coordinates. A shared uniform label at two sites has cut rank $q$ and unit-distance price $\log_2 q$. Two unrestricted copies have $q^2$ possible ordered pairs. Restrict their difference to a box of radius $O(T)$ with $d\le T\le R$ using lattice coordinates for the transverse entries and block units for the others. Given the first label at most $C T^4/d^2$ second labels survive. Thus in the normalized squared sum the fraction of close pairs is $O((T/R)^4)$, giving precisely the $(T/R)^2$ charge in the norm. This is counting on the set of labels. The far-pair bound needs the actual Wilson derivative in (Q14.3). No divisibility, height or arithmetic assumption on these random tensors is available.

Separately [Alpöge's original November outline](https://alpo.ge/remark.pdf), p. 4 items 8–10, 12 and 14–16, discusses iterating theta lifts for multiplicity, their norm and divisibility costs, a common Bessel period and character averaging. In the present repeated integration every continuing insertion costs $C d$ up to logs, with $d=R/\lambda$ here, **not** the square side of the preceding count. There are up to $j$ choices when differentiating an existing chain of length $j$. The two residuals can share a period and a second norm budget only at the first new test. Independent samples in their place would estimate a different integral. For $h$ independently normalized Wilson copies telescoping bounds the product characteristic error by $h$ times the single-copy error. Reusing one sample adds the frequencies instead. The massless Gaussian exact-form control of ward10 retains the same packet signal at arbitrarily large scale. The signal alone supplies no lower energy bound.

For the distinct December Alpöge–Anonymous–Claude project-zeros work use the [recorded unofficial mirror and revision](reading-alpoge.md). We revisited M40988, M29208, M71675, M62381, M98999 and M13249 on the profile, share and displacement estimates, plus M18855, M48857, M64602, M42408 and M85263. Following w458222 further, M20616 w364145 uses a Lipschitz constant two for the integrated discrepancy, w236946 rewrites its Laplace integral by w214436, w585440 and w032242 in the positive real half-plane. M69340 w678769 uses a strictly smaller real part to dominate a differentiated integral, w945255 gives differentiability and w682567 applies the identity locally under iteration. The integrability in w458222 is required at every exponent strictly below the given one, and w409637 uses the prime-share input w238839. No reconstruction of that input or full archive replay is claimed. These readings are partial and no zeta conclusion is imported.

Search included the existing Wilson and martingale notes, open repository PRs on Wilson perimeter estimates (no match) and literature searches on weak-coupling four-dimensional lattice perimeter and correlation bounds. No external physics theorem is used as a substitute for these estimates. The next test is whether the harmonic residual and differentiated transport can simultaneously gain more than $m^{-1/3}$. At the same time the bounded local witness problem of [sign13](sign13.md) remains separate.
