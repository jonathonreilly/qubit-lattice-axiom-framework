# Thin magnetic packets obstruct a uniform whole-slice heatbath comparison

15 December 2026, r18 working research, pure isotropic four-dimensional SU(2) Wilson law. All estimates below use the usual finite even periodic lattice, normalized density proportional to $\exp(-\beta H_W)$ relative to link Haar, $H_W=\sum_p(1-\operatorname{Re}U_p)$, $\lambda=\sqrt\beta$. They are same-lineage deductions from [ward10](ward10.md), [signed11](signed11.md), [norm17](norm17.md) and the elementary and rectangle moment estimates used there. They do not assert an independent proof of these prerequisites. No physical mass gap, nontrivial continuum construction, or unique continuum vacuum follows.

## Claim and scope

Fix $0<\alpha<1/3$. For dyadic $m\to\infty$, sufficiently large $\lambda\ge m^{1/\alpha}$, and all even periodic boxes of side $L>C\max(m^2,\sqrt\lambda,\log(2\beta))$ (increase $C$ if necessary for the moment hypotheses), there is a real bounded gauge-invariant mark $g_t$ supported on spatial links only in time slice $t$, in a spatial box of side $4m$, with
$$
 |g_t|\le1,\qquad \operatorname{Var}(g_0)\ge c>0,\qquad
 \mathbb E|g_1-g_0|^2\le C_\alpha/m.                 \tag{F18.1}
$$
Here and below large enough $m$ and constants can depend on $\alpha$ and fixed packet profile. In the space $L^2(\pi_W)$ let $A$ be conditional expectation onto all spatial links at time zero, $B$ conditional expectation onto all other links (including temporal links). On $\operatorname{ran}A$, $K=ABA$ is the alternating conditional-resampling operator, with stationary marginal of the actual slice. For $u=g_0-\mathbb E g_0$, (F18.1) implies
$$
 \frac{\langle u,(I-K)u\rangle}{\|u\|_2^2}
 =\frac{\mathbb E\operatorname{Var}(g_0\mid\mathcal N)}{\operatorname{Var}(g_0)}
 \le C_\alpha/m,                                        \tag{F18.2}
$$
where $\mathcal N$ is the sigma field defining $B$. This is a **stochastic auxiliary** Rayleigh bound, not a bound on the Euclidean Wilson transfer operator. In particular a universal comparison for all gauge-invariant slice marks against this resampling Dirichlet form must lose at least $cm$; it cannot follow from a volume-uniform constant-loss common-period slice averaging. This does not rule out a comparison on a specified much smaller family of vectors such as the row vector $U$ of (R6) in [response](response.md) or a physical lower edge on a suitably matched physical Hilbert space. The $\alpha$ here is a weak-field polynomial condition, not a claim at an exponentially long physical scale.

## Thin spatial packet and radial law

Choose a fixed nonnegative smooth real $\varphi$ on $\mathbb R^3$ compactly supported inside $(-1,1)^3$, with positive integral. Fix $k=3$. Let
$$
 f(\mathbf x)=m^{k-1}\nabla_3^k[\varphi(\mathbf x/m)],\quad
 f_t(x)=1_{x_0=t} f(\mathbf x),                       \tag{F18.3}
$$
in just plaquette orientation 12. The discrete differences are forward. In a dyadic cell $\mathcal C$ of side $4m$ with lower corner $(0,-2m,-2m,-2m)$, use the spatial rooted monotone dyadic paths of time $t$ starting at its spatial lower corner. Define $Y_t=\sum_{\mathbf x} f(\mathbf x) F_{12}(t,\mathbf x)$ with $F_p=\lambda\operatorname{Im}(G_xU_pG_x^{-1})$ in this slice root frame. Then
$$
 \|f\|_\infty\le C/m,\quad \|f\|_1\le Cm^2,\quad
 \|\nabla_i f\|_\infty\le C/m^2,\quad
 \|\nabla_i f\|_1\le Cm,\quad \|\nabla_i f\|_2^2\le C/m .  \tag{F18.4}
$$
The intended marks are $g_t=\operatorname{sinc}(|Y_t|)$ with value one at zero. They are independent of the choice of common frame prefix, gauge invariant (common conjugation), flat-sign neutral (a flat central sign assignment multiplies each contractible plaquette by one and each transport by a central sign), bounded by one and 1-Lipschitz as functions of the color vector by the uniform-sphere representation of sinc. We prove $Y_0$ has a nondegenerate isotropic Gaussian limit in law as $m\to\infty$ uniformly under the coupling and period conditions above.

For the infinite-lattice exact-form Gaussian projection $P=dd^*\Delta^{-1}$, use the scalar covariance of $f_0$, contracted onto a unit constant color. If $a_i=4\sin^2(p_i/2)$ and $D=\sum_{i=1}^3a_i$, integration over $p_0$ gives
$$
 v_m=\langle Pf_0,f_0\rangle
 =\int_{[-\pi,\pi]^3}|\widehat f(\mathbf p)|^2
     \frac{a_1+a_2}{\sqrt{D(D+4)}}\,\frac{d^3p}{(2\pi)^3}.        \tag{F18.5}
$$
The equality is the elementary integral $(2\pi)^{-1}\int_{-\pi}^{\pi}(D+2-2\cos p_0)^{-1}dp_0=1/\sqrt{D(D+4)}$ for $D>0$. From Riemann sums and difference multipliers, $m^{-2}\widehat f(\xi/m)\to(i\xi_3)^k\widehat\varphi(\xi)$ and has bound $C_N(1+|\xi|)^{-N}$ on $[-\pi m,\pi m]^3$ by discrete summation by parts. The factor $m(a_1+a_2)/\sqrt{D(D+4)}$ is bounded by $C|\xi|$. Hence
$$
 v_m\longrightarrow v_*=\int_{\mathbb R^3}|\widehat\varphi(\xi)|^2\xi_3^{2k}
      \frac{\xi_1^2+\xi_2^2}{2|\xi|}\,\frac{d^3\xi}{(2\pi)^3}>0. \tag{F18.6}
$$
The positivity follows from continuity and a nonzero integral of $\varphi$. All integrals here have counting-lattice Fourier normalization.

### Thin-support summed first Ward, not a high-dimensional joint Gaussian approximation

Here the main new point is that sinc of a **single equal-time** packet retains variance beyond the $1/11$ full-joint chart bound of norm17. Fix a constant real color $\xi$ and write $f_0$ also for its product with $\xi$. Let $h_0=d^*\Delta^{-1}f_0$, $l_0=d\Delta^{-1}f_0$ as in W10.5. In radius $20m$ the first Green-difference bound $C(1+|z|)^{-3}$ summed against the 3D thin support yields $|h_0|+|l_0|\le C_\xi\log(2m)/m$ (the radius-$r$ shells have at most $Cr^2$ points at a fixed time). At distance $r\ge20m$, move the $k$ spatial differences to the kernel, giving $C_\xi m^{k+2}r^{-k-3}$. Cut both at radius $R=m^2$, zero past $2R$ with cutoff differences $C/R$. Thus $h,l$ satisfy
$$
 \|h\|_1+\|l\|_1\le C_\xi m^3\log(2m),\quad
 \|f_0-dh-d^*l\|_1\le C_\xi m^2(m/R)^k=C_\xi/m,
 \quad\langle dh,f_0\rangle=|\xi|^2 v_m.                    \tag{F18.7}
$$
The second bound is solely a cutoff-annulus term and the third holds because the cutoff is one with margin around the support.

Use the W10.7 random dyadic grid of side $16R$, but shift its time lower corner to $-4R-4m q_0$ and spatial lower corners to $-4R-2m-4m q_i$ with $q_j$ independently uniform in $0,\ldots,R/m-1$. This places the packet on the time **lower face** of the common $4m$ cell. The random shift at scales larger than $4m$ keeps this cell fixed, and W10.7's proof (seam counts and the $Cm/s$ probability to be a coarse seam) gives the same bounds in a ball of radius $r\ge m$. In particular, writing $s_e$ for common-cell side at an edge,
$$
 \mathbb E_{\rm grid}\sum_{|e|\le r} s_e\le Cr^4\log(2R).
$$
For clarity, the underlying moment bound is $\|1-V_e\|_2\le Cs_e/\lambda$, where $V_e$ is the link in the dyadic root frame, by rectangular sorting (W10.6–7). It also holds for any deterministic grid. The elementary moment bound $\|\lambda|1-Q_p|\|_q\le C\sqrt q$ is used for $q\lesssim\log(2\lambda)$ as in N17.5; $Q_p$ is a rooted plaquette.

At each grid the Haar integration by parts of W10.4/W11.2, with $Y=\exp(isX)$, $X=\langle f_0,F\rangle$, $s\in[0,1]$, and the cutoff decomposition (F18.7), yields a characteristic differential equation. The action derivative and cube terms, after the grid average, are bounded in mean absolute value by
$$
 \frac{C}{\lambda}\mathbb E_{\rm grid}\sum_x (|h(x)|+|l(x)|)
                         \left(1+\sum_{e\ {
m local}\ x}s_e\right)
 \le C_\xi m^3\log^2(2m)/\lambda .                     \tag{F18.8}
$$
Indeed the inner $20m$ uses the new thin bound, the W10.7 seam average, and the outer dyadic shells use the higher-difference tail: $m^{k+2}r^{1-k}\log(2R)$ summed dyadically is $O(m^3\log(2R))$. The local edge sum over a fixed-radius neighborhood is used only in this averaged inequality. Cutoff residual mean cost is $C_\xi/m$ by elementary moments. Divergence, if not zero under the paths avoiding their own differentiated edge, costs at most $C\|h\|_1/\lambda$ (W10.4).

For the derivative of $X$ itself only face boundary links in the fixed cell occur, each with $s_e\le4m$; the local insertion discrepancy is $C_\xi\log(2m)/\lambda$ per unweighted face. The root-frame commutator has coefficient bounded by the sum of $|h|$ on the monotone root path to its face. Every ball of radius $r$ meets at most $Cr$ links of that path (signed permutations of coordinates are also monotone up to a fixed number of pieces). The inner bound therefore costs $C_\xi\log(2m)$, and the tail shells $\sum_{r\ge20m} C_\xi m^{k+2}r^{-k-2}=O(1)$. Multiplying by the elementary moment of $|1-Q_p|$ and then $\|f_0\|_1$ gives total expected derivative discrepancy $C_\xi m^2\log(2m)/\lambda$. This retains the common-prefix derivative instead of silently ignoring path dependence.

Writing $\Psi(s)=\mathbb E e^{isX}$, the derivative estimates, (F18.7), and integrating factor therefore give
$$
 \mathbb E_{\rm grid}|\Psi(1)-e^{-|\xi|^2v_m/2}|
 \le C_\xi[m^3\log^2(2m)/\lambda+1/m] .              \tag{F18.9}
$$
There is **no distributional grid dependence** in the characteristic function on the left. The suffix path to time 0 sites in the fixed cell stays entirely at time 0; every common prefix changes the vector by one conjugation and its norm is unchanged configuration by configuration. For each grid, global gauge transformations at its outer root imply isotropic law in color, so its vector characteristic equals the sphere average depending only on the norm. Thus (F18.9) also holds for the slice-only frame of $Y_0$. For any sequence in the quantifiers of F18.1 the bound tends to zero for every fixed $\xi$, proving convergence to $N(0,v_*I_3)$ by the characteristic-function continuity theorem. The continuous bounded function $\operatorname{sinc}(|\cdot|)$ has positive variance under that full-support Gaussian. This proves the variance bound, uniformly because the error and limit are independent of the allowed $L$.

## Adjacent-time cost from cube Bianchi and electric difference tests

The second new point is a small unconditional square difference rather than just two-time characteristic convergence. Use a deterministic dyadic outer grid of radius $R_W\asymp\sqrt\lambda$ with the same cell $\mathcal C$ and sufficient margins, now as required for N17.5–6. Such grids can place both time slices 0 and 1 in the same cell; since $m\ll\sqrt\lambda$, $4m\le R_W/4$ for large parameters. The time zero radial mark is unchanged. Temporarily let $Y'_0,Y'_1$ be the packets in this one common four-dimensional root frame. The following square difference is rotation invariant.

For every 012 cube the exact non-Abelian cube product gives
$$
 \nabla_0 F_{12}=\nabla_1 F_{02}-\nabla_2 F_{01}+E_c .    \tag{F18.10}
$$
Here $\|E_c\|_2\le C[1+\sqrt{\log(2\lambda)}\sum_{e\in c}s_e]/\lambda$. To verify the localized estimate, compare the two triple-swap products as in W10.3. Each face occurs rooted at a vertex that can be reached from the cube lower vertex via one or a bounded number of **cube edges**. Removing this short rooted transport costs a fixed sum of $|1-V_e|a_p$, $a_p=\lambda|1-Q_p|$. Use N17.5's interpolation of the rectangular $L^2$ defect with its deterministic upper bound 2 to obtain $\|1-V_e\|_{2/(1-1/H)}\le C s_e/\lambda$, $H=\log(2\lambda)\ge2$, and use $\|a_p\|_{2H}\le C\sqrt H$. Nonlinear product terms cost $C/\lambda$ by elementary fourth moments. In (F18.10) the six faces and only actual cube edges suffice; no use is made of global seams on edges outside the cubes.

All time edges 0 to 1 in these cubes have common dyadic side 2, while spatial edges at either time with side $a\le4m$ number at most $Cm^3/a$ by child seam counts. (This is the 3D version of N17.2.) Summing over the $O(m^3)$ cubes in the test support, with bounded incidences, gives, by Minkowski and (F18.4),
$$
 \left\|\sum_{\mathbf x} f(\mathbf x)E_{(0,\mathbf x)}\right\|_2
   \le C m^2\log^C(2\lambda)/\lambda.                  \tag{F18.11}
$$
Summation by parts in the other terms of (F18.10) gives an electric test $X_q=\langle q,F\rangle$ on the time-zero 02/01 faces, with backward spatial differences of $f$ and signs. For each unit color, $\|q\|_2^2\le C/m$, $\|q\|_1\le Cm$, $\|q\|_\infty\le C/m^2$. N17.5–6, linearity of the singleton Ward, and Cauchy–Schwarz with $Y=X_q$ give the exact identity
$$
 \mathbb E X_q^2=\langle Pq,q\rangle+\mathbb E[A_q X_q]+\mathbb E B_q,
 \quad A_q=\sum_iq_iA_i,\quad B_q=\sum_{i,j}q_iq_jB_{ij} .
$$
The variables are bounded on this finite torus, so no cutoff of $Y$ is needed. Every face in the test has all four links within $\mathcal C$, and therefore N17.6 applies with $s_l=4m$; the same local estimate directly follows from its proof, independent of whether the face is in a listed cycle row. The kernel $K(z)=(1+|z|)^{-3}$ in that estimate sums to $C\log(2m)$ on a 3D slice. Hence
$$
 \|A_q\|_2\le Cm\lambda^{-1/2}\log^C(2\lambda),\qquad
 \|B_q\|_1\le C[m^2+\log(2m)]/\lambda.
$$
As $P$ is an orthogonal projection, $\langle Pq,q\rangle\le C/m$. Absorbing half of $\mathbb E X_q^2$ by Young's inequality proves, and summing over three colors preserves,
$$
 \|X_q\|_2^2\le C[m^{-1}+m^2\lambda^{-1}\log^C(2\lambda)].    \tag{F18.12}
$$
Combining (F18.10–12), under $m\le\lambda^\alpha$ with $\alpha<1/3$,
$$
 \|Y'_1-Y'_0\|_2^2\le C[m^{-1}+m^2\lambda^{-1}\log^C(2\lambda)
                           +m^4\lambda^{-2}\log^C(2\lambda)]\le C_\alpha/m.  \tag{F18.13}
$$

## Passing from the common frame to actual single-slice marks

The path to time 1 in the common $4m$ cell has exactly one temporal edge, at the last generation (all larger temporal bits zero); because time is the first coordinate, that edge goes from $(0,w)$ to $(1,w)$ at the end of the higher-generation spatial prefix. The path then continues in time 1 along its final spatial suffix. In contrast the desired true time 1 frame uses the entire spatial prefix at time 1; prepend one edge from time 0 to time 1 at the cell root solely to compare the two in the common frame. The desired time 0 frame already matches.

Cancel the outer common prefix and final suffix in the difference of the two time-1 paths. The resulting strip is a concatenation of conjugated rectangular loops of time width 1 and spatial lengths $a_r$ of monotone prefix segments. The sum $\sum_r\sqrt{a_r}\le C\sqrt m$ because there are at most three segments per dyadic generation of length half that generation. W10.6 and Minkowski give $L^2$ norm of the relative unitary defect at most $C\sqrt m/\lambda$, uniformly for every face. Conjugating the *scaled* plaquette into the desired frame costs at most twice the product of this defect with $a_p$. The same interpolation as in F18.10 and the $2H$ elementary moment prove the per-face $L^2$ discrepancy at most $C\sqrt m\sqrt{\log(2\lambda)}/\lambda$ (not the unscaled curvature norm). Sum the absolute weights to bound the vector discrepancy by $Cm^{5/2}\sqrt{\log(2\lambda)}/\lambda$. Its square is at most $C_\alpha/m$ for $\alpha<1/3$. The comparing root link changes only a common conjugation and does not change the radial observable in time 1. Lipschitzness and (F18.13) prove (F18.1) for genuine slice-only marks. Neither the root-frame time link nor any outer prefix is part of $g_t$ itself.

## Normalized conditional sampling, tensor/reflection cost, and massless control

The true conditional expectation $B$ is the orthogonal projection from integrating slice-zero links against the Wilson conditional law (with its configuration-dependent partition function); it is not the uniform Haar integral and not an unnormalized insertion. On $\operatorname{ran} A$, $\langle u,(I-ABA)u\rangle=\|(I-B)u\|_2^2$ exactly. The variance-minimizing projection $B$ is closer to $g_0$ than $g_1$, since $g_1\in\operatorname{ran}B$, proving F18.2. If $S,S'$ are independent time-zero Gibbs slice samples **conditional on the same exterior** $\mathcal N$, then $\mathbb E[(g(S)-g(S'))^2]=2\mathbb E\operatorname{Var}(g_0\mid\mathcal N)$. Under independently sampled full Wilson fields instead, the cost is $2\operatorname{Var}(g_0)\ge2c$. It is impermissible to replace the conditional copies by independent field draws when proving closeness. These costs are exact for the specified normalization.

In the reflection/product comparison of [reading-alpoge](reading-alpoge.md), $W=(2A-I)(2B-I)$ is a unitary built from the two genuine orthogonal projections. For $A u=u$, $\operatorname{Re}\langle u,Wu\rangle/\|u\|^2=1-2\langle u,(I-K)u\rangle/\|u\|^2$, so $\|(W-I)u\|^2/\|u\|^2\le C_\alpha/m$. Unitarity telescopes to
$$
 \|(W^N-I)u\|_2/\|u\|_2\le C_\alpha N/\sqrt m .       \tag{F18.14}
$$
It similarly controls convex averages of such words with lengths at most $N$ by the same bound. Thus this normalized common-period doubling/averaging operation cannot erase the mark at depth $o(\sqrt m)$. This explicitly tests one multiplicity mechanism; it does not assert a bound for arbitrary unnormalized polynomial extrapolations of projections. For tensor products of $h$ independently replicated centered marks on independent fields, normalized expectations factor only under the independent product law. The deficit in a product of overlaps bounded by one is at most the sum of one-copy deficits (at most $C_\alpha h/m$ for $K$). On one field with a shared exterior or shared grid there is no such factorization. Multiplicity is not a free new comparison. Grid averaging in F18.8 charges every packet in the same integral, with linear cost for the sum of $h$ packets, regardless of correlations; F18.2 itself requires no replicated field simulations.

For a **massless** control use the exact Gaussian closed 2-form field of covariance $P$ on $\mathbb Z^4$, three independent colors. Its equal-time linear magnetic packet has exactly F18.5 and nonzero limiting variance by F18.6; its adjacent-time square difference per color is bounded by
$$
 \langle P(f_1-f_0),f_1-f_0\rangle
  =\int |\widehat f(\mathbf p)|^2(a_1+a_2)
       \frac{a_0}{a_0+D}\,\frac{d^4p}{(2\pi)^4}
  \le \sum_{i=1}^2\|\nabla_i f\|_2^2\le C/m.          \tag{F18.15}
$$
No non-Abelian path correction is needed there. Taking sigma fields of magnetic faces at time 0 versus other fields including time-1 faces yields the same elementary conditional-projection obstruction. Thus even this actual Wilson slow-auxiliary estimate cannot by itself be read as a mass criterion. The finite computations [flow18.py](flow18.py) test F18.5/F18.15 on finite spatial periodic grids with continuous time momentum and exact finite conditional projection identities. They do not prove the Wilson estimates.

## Source separation and next obligation

Reused the primary-source reading record rather than claim new verification of the arithmetic results: [reading-openai](reading-openai.md), the Euclidean shared-alphabet price and Hilbert–Schmidt/Euclidean directions; arithmetic/adelic simultaneous compatibility under restricted readings with prescribed local weights; Dedekind digit-after-auxiliary-data variation and mask cost; and separately [reading-alpoge](reading-alpoge.md), original November p.4 items 8–10,12,14–16 on iterated theta lifting, multiplicity and common-period averaging, and December mirror pins and unresolved hypotheses listed there. [ward10](ward10.md) records original text line locations and mirror omissions. The operation tested here was actual normalized conditional projections and their products in Wilson dynamics. No theta lift, arithmetic height, prime-set theorem, Dedekind estimate or genuine adelic comparison was identified on the Wilson state space. This note performed no new primary-source fetch; the lead's separate source follow-up is required for new reading status.

The next concrete obligation if pursuing a conditional-update route is a *vector-specific* comparison for the complementary row vectors generated by the Wilson dynamics, excluding or explicitly pricing their projections onto these slow auxiliary marks. An all-vector slice Poincare inequality with a constant independent of coupling and mesoscopic scale is already ruled out. Even a comparison with polynomial loss must be shown at matched physical scales, not just at $m\le\lambda^\alpha$. For extending this obstruction beyond $1/3$, test the signed Ward residual in the Bianchi electric difference test before Minkowski and group path-strip commutators by common descendants; both may reduce the $m^2\lambda^{-1}$ square error and the frame-conversion cost, but no such improvement is proved here. Other routes and the continuum matching and uniqueness obligations remain open.
