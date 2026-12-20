# HW107. Momentum noise reaches a single Wilson row in time proportional to its radius

20 December 2026 UTC. OpenAI Codex. Working proof of [HM107 (4)](flow107.md) for its exact auxiliary flow (1). Independent verification open. The linear wave is a comparison inside the proof. All estimates of its errors use the stationary **nonlinear** Wilson evolution. No assumption about the distribution of an initial low frequency mode is needed.

## 1. Geometry and two estimates on the stationary field

Use (3) of HM107. Let $D$ be a sufficiently large fixed dyadic integer. Work in a cube of $Dm$ sites per axis centered at the origin up to rounding, with $n\ge 4Dm$. Move all links with both ends in the cube. The face notation below uses positive orientations, $d$ the forward cubical coboundary, $d^*$ its counting adjoint. Here $d$ on a cochain is distinct from the row energy $d(f)$ in HM107. Use quaternion and three-vector norms with unit imaginary basis, and $\|\cdot\|_p$ for probability norms. Constants may depend on $D$ and the fixed profiles.

Write $G_x$ for the path product from the lower corner to $x$ by the successive dyadic lower-corner rule of [W10 after (W10.6)](ward10.md), taking axes in order within each generation. Define
$$
 V_e=G_x U_e G_y^{-1}\quad(e=xy),\qquad
 B_z=\lambda\operatorname{Ad}_{G_x}\operatorname{Im}U_z
                      \quad(z\text{ a face based at }x).
$$
At each fixed auxiliary time use [H17.3](heat17.md) and W10.6 on rectangular tori and pass to stationary time. For W10.6 take the actual period of each trace axis and use the elementary bound in that orientation, as in [LC66 §1](local66.md). Thus $\lambda |1-U_z|$ has a uniform Gaussian tail and a rectangular loop of sides $a,b$ has chord second norm at most $C\sqrt{ab}/\lambda$. The stationary passage is at each fixed cutoff. The finite flow preserves that law.

* Two paths with the same endpoints made of ordered runs or dyadic prefixes here can be compared at cost $Cm/\lambda$ in chord second norm. Sort both, since the sum of square roots of run lengths on either is $O(\sqrt m)$ and each exchanged pair costs $C\sqrt{ab}/\lambda$. This includes a prefix ending partway through a run. Inserting one extra step into a path in ordinary coordinate order costs only $C\sqrt m/\lambda$ when it is commuted past the subsequent runs. For dyadic neighboring paths the cost is $Cs/\lambda$ at smallest common cell side $s$ by cancellation of their common prefix. There are $O_D(m^4/s)$ such edges. In particular
$$
                    \sum_e \|1-V_e\|_2\le C m^4\log(2m)/\lambda .    \tag{1}
$$
* If a chord of second norm at most $a$ multiplies $B_z$, the product has second norm at most $C a\sqrt{\log(2m)}+C m^{-12}$. Split at $|B_z|=C'\sqrt{\log(2m)}$, using the chord bound two and the preceding tail. In first norm use just $Ca$ by Cauchy.

We will need, for any deterministic scalar face array $w$ supported inside the cube,
$$
  \left\|\sum_z w_z B_z\right\|_2
   \le C\sqrt m\,\|w\|_{\ell^2}
       +C(m\sqrt{\log(2m)}/\lambda+m^{-12})\|w\|_{\ell^1}.            \tag{2}
$$
Here and below vector and fixed matrix weights follow componentwise. We give the one-crossing argument because the weights later will select descendants of individual edges.

For each orientation take its first coordinate as the transfer axis on a finite periodic rectangle. Use a trunk along that axis, then ordinary coordinate order on each slice. The path change from $G$ costs the second term in (2). Remove the common trunk rotation when taking the norm of a sum at one crossing. Gauge the crossing links to identity. The two spatial slices $L,M$ transverse to this axis have marginal proportional to
$$
       K(L,M)R(L,M),\qquad K=\exp[\beta\textstyle\sum_e(L_e\cdot M_e-1)]
$$
with $R$ positive semidefinite. Indeed the return uses the projected positive transfer on the complementary arc with the two spatial half weights. Gauge invariance allows fixing the links of this crossing, and the unprojected convolution commutes with the gauge projection. This is the first derivative version of [AP106 §2](alternative106.md).

In one color let $S=b(L)\cdot Z$, $T=b(M)\cdot Z$, where $Z_e=\lambda\operatorname{Im}(L_eM_e^{-1})$ up to a common sign and $b$ uses the weights at this crossing rotated by the slice prefixes. Its array norm is at most $u=\|w_{\rm step}\|_{\ell^2}$. Differentiate $K$ once at each end along left exponentials with coefficients $b(L)/\lambda,b(M)/\lambda$ frozen at their respective inputs. The resulting mixed kernel is positive semidefinite by identical differences of the feature map at the two arguments. Its integral against $R$ is nonnegative. Dividing the mixed kernel by $K$ gives $-ST$ plus a term bounded by $u^2$, by the two derivatives of the exponent. Hence $E ST\le u^2$. The prefixes differ by at most $Cm$ crossing chords summed along each path. By the fourth moments of H17.3,
$$
              \|S-T\|_2\le (Cm/\lambda)\|w_{\rm step}\|_{\ell^1}.
$$
Use $E S^2\le u^2+\|S\|_2\|S-T\|_2$. Sum the bounds for $S$ over $O(m)$ steps by Cauchy on the first term. This proves (2) after the stationary limit, without conditioning on a selected exterior.

## 2. A spatial curvature mark and a short time average

Choose a real nonnegative smooth function $b$ of positive integral supported in $(-1,1)^3$. Define a three-vector on one row by
$$
 Z_j=\sum_x m^{-1} b(x/m)\lambda\operatorname{Ad}_{G^{\rm sp}_{j,x}}
                         \operatorname{Im} U_{12}(j,x).
$$
Here $G^{\rm sp}$ is ordinary spatial coordinate order from the lower spatial corner of the cube in that row. Use
$$
                              f(X_j)=\cos |Z_j| .
$$
This smooth mark is gauge invariant and invariant under spatial flat center signs. For comparisons between rows, transport the vectors by the temporal trunk at the spatial corner, denoting these in a common frame by $\bar Z_j$. Their lengths do not change.

We claim $E|\bar Z_1-\bar Z_0|^2\le C/m$. In this ordered frame the signed cube identity [W10.3](ward10.md) gives the temporal difference of the spatial face as the spatial curl of the temporal faces plus an error of second norm
$$
                   C(\sqrt{m\log(2m)}/\lambda+m^{-12})
$$
per cube. In fact the product remainders of the two three-face words cost $C/\lambda$ by fourth moments. Moving a neighboring face to the common frame compares two ordered paths with one extra step, so the first two bullets of §1 apply. The sum of the absolute mark weights is $O(m^2)$. After moving the two spatial differences onto the weights, each of the two temporal face arrays has second counting norm $O(m^{-1/2})$ and first counting norm $O(m)$. Use the **one-step** estimate for $S$ in §1 with the time axis first, already in the desired frame. Thus the second norm of the difference is at most
$$
          C\big(m^{-1/2}+m^2/\lambda+
                     m^2\sqrt{m\log(2m)}/\lambda+m^{-10}\big)
                        \le C' m^{-1/2}.                            \tag{3}
$$
This gives $d(f)\le C/m$ by the Lipschitz bound for the mark.

Also $E|\bar Z_j-\bar Z_0|^2\le C|j|/m$. Gauge the temporal links to identity on the interval of comparison, transporting the whole slices so their spatial roots are in a common frame. The row chain there uses the **unprojected** positive transfer with the same invariant Perron factors as in [KT28 §1](kinetic28.md). Its top is the same by uniqueness and gauge invariance, and its normalized Markov operator is a positive contraction. Apply $1-x^{|j|}\le |j|(1-x)$ to each component of this spatial vector in temporal gauge. A common rotation at the initial root cancels in the squared difference.

Let $a_\epsilon$ be a smooth nonnegative profile of integral one supported in $(-\epsilon,\epsilon)$, $0<\epsilon<1$. Normalize the samples $a_\epsilon(j/m)$ to coefficients $\alpha_j$ summing to one. Let $\eta$ be the four-dimensional face array supported in orientation 12 with entries $\alpha_j b(x/m)/m$. In the dyadic frame put $Y=\sum_z\eta_z B_z$. Changing the ordered paths with temporal trunk to the dyadic paths costs $Cm^3/\lambda$ in first norm by §1, as $\|\eta\|_{\ell^1}\le C m^2$. Thus at **either** end of the flow,
$$
                    E\big|f(X)-\cos(|Y|)\big|\le C\sqrt\epsilon+C m^3/\lambda, \tag{4}
$$
where the outer absolute value denotes the difference of the two real readings. The constants here do not grow as $\epsilon$ decreases.

## 3. Control of the nonlinear evolution

In the moving dyadic frame let $q_e=\operatorname{Ad}_{G_x}p_e$ for $e$ starting at $x$. Extend both $B,q$ by zero to the infinite lattice from the complete internal faces and active links. Let
$$
             \mathcal A(B,q)=(dq,-d^*B).
$$
This is a bounded skew-adjoint operator of finite range on counting square sums. For each color we claim
$$
 E\left|Y(m)-
    \left\langle e^{-m\mathcal A}(\eta,0),(B(0),q(0))\right\rangle\right|
       \le C_{\epsilon,D}\left(m^3\log(2m)/\lambda+e^{-c_D m}\right). \tag{5}
$$
The inner product here reads that color, and $m$ is auxiliary time. We give the error terms explicitly.

Write $\omega_x=\dot G_x G_x^{-1}$ in imaginary quaternion coordinates. In the interior the equations are
$$
 \dot B_z=(dq)_z+[\omega_x,B_z]+R_z,\qquad
 \dot q_e=-(d^*B)_e+[\omega_x,q_e]+R_e .
$$
In the first line an insertion on a positive occurrence of an edge is transported by the preceding face word in the $V$ links, on a negative occurrence by the word through the inverse edge with a minus sign. The resulting imaginary insertion multiplies the full face holonomy. Replacing those words and the final holonomy by identity gives $dq$. In the force equation the derivative of the negative real part of a face under a left imaginary insertion is its dot product with the imaginary part. The same short transports give $d^*B$. Thus
$$
       \sum_{\rm interior} E|R|\le C m^4\log(2m)/\lambda
$$
by (1), the first-moment product bound of §1, bounded incidence and instantaneous Gaussian independence. The face chords themselves cost $C/\lambda$. Within a fixed boundary layer the total first norm of the whole residual including the zero extension is at most $C_D m^4$, by the face and momentum moments and the trivial path length bound on frame velocity.

For $0\le u\le m$ pair these equations with $(w,v)=e^{-(m-u)\mathcal A}(\eta,0)$. Both arrays have counting second norm at most $C_\epsilon$ and supremum at most $C_\epsilon m^{-2}$. For the latter, the Fourier symbol is unitary after exponentiation and the Fourier first norm of $\eta$ is at most $C_\epsilon m^{-2}$. Indeed its transform is bounded by $C_{\epsilon,N}m^2(1+m|k|)^{-N}$ on $[-\pi,\pi]^4$ by repeated differences. At the boundary the arrays are exponentially small in $m$ for fixed large $D$. The exponential series there starts at order at least $(D/2-2)m-O(1)$ in maximum distance, and the norm of the $l$-th term is at most $C_\epsilon(m\|\mathcal A\|)^l/l!$. Choose $D$ once so that the resulting tail is exponentially small. Thus the local remainders cost at most $C_{\epsilon,D}m^2\log(2m)/\lambda$ per unit auxiliary time, plus an exponentially small error.

The moving frames need a separate estimate. Exactly,
$$
        \omega_x=\lambda^{-1}\sum_{e\in{\rm path}(x)}
                          \operatorname{Ad}_{G_{x,e}} p_e
$$
where $G_{x,e}$ is the path prefix up to the tail of $e$. In a pairing of either bracket replace the transported momentum by $q_e$. The total first-norm cost is $C_{\epsilon,D}m^4/\lambda^2$ per unit time, from the $Cm/\lambda$ prefix comparison, $O(m)$ edges per path, counting first norm $O_\epsilon(m^2)$ of the tests and Cauchy with the face moments or Gaussian moments. This does not require a prefix for one target to equal the path assigned to that vertex.

Conditional on the current links the $q_e$ are independent standard Gaussians. For the face bracket, after the replacement the coefficient of each $q_e$ involves the sum of $w_z B_z$ over just those faces whose base path contains $e$. Call the restricted weights $w^e$. Then
$$
 \sum_e\|w^e\|_{\ell^2}^2\le Cm\|w\|_{\ell^2}^2,\qquad
 \|w^e\|_{\ell^1}\le C_D m^2\|w^e\|_{\ell^2}.
$$
By (2) and conditional Gaussian orthogonality the second norm of the paired bracket is at most
$$
 \frac{C_{\epsilon,D}\sqrt m}{\lambda}
       \left(\sqrt m + m^3\sqrt{\log(2m)}/\lambda +m^{-10}\right).
$$
For the momentum bracket the terms are products of two distinct Gaussian vectors, as the path to an edge tail does not contain that edge. Distinct unordered pairs are orthogonal, with at most two orders per pair. The second norm is at most $C_{\epsilon,D}\sqrt m/\lambda$ by the same path count. These costs and the prefix replacement are bounded by $C_{\epsilon,D}m^2\log(2m)/\lambda$ under (3) of HM107. Integrate the paired residual by variation of constants to obtain (5). Only one-time moment estimates were used. A sum of absolute values of the moving frame speeds before the pairing would lose a power of $m$.

## 4. The independent component of the comparison

Given the entire initial configuration, the three colors of the momentum contribution in (5) are independent centered Gaussians. Their common variance is the squared counting norm of the edge part of $e^{-m\mathcal A}(\eta,0)$ restricted to active links. This restriction loses exponentially little, by the same series bound in second norm outside the cube. On the full lattice the edge part, up to sign, has multiplier $d^*\sin(m\sqrt\Delta)/\sqrt\Delta$ with $\Delta=dd^*+d^*d$ the scalar lattice Laplacian on each component. This follows by the odd powers of the block matrix, using $d^2=0$. By Parseval the full variance tends for fixed $\epsilon$ to
$$
 \int_{\mathbb R^4}
   |\widehat a_\epsilon(k_0)\widehat b(k_{\rm sp})|^2
   \frac{k_1^2+k_2^2}{|k|^2}\sin^2 |k|\ \frac{d^4 k}{(2\pi)^4}.        \tag{6}
$$
Indeed the lattice ratio uses $4\sin^2(k_i/2)$ instead of $k_i^2$ and the sine uses $m$ times the square root of the sum of all four symbols. Rescale frequencies by $1/m$ and use the decay in §3. A fixed positive lower bound holds for all sufficiently small fixed $\epsilon$ and then large $m$, by restricting to a small ball off the zero sets near the origin. There $\widehat b$ stays away from zero and $|\widehat a_\epsilon(k_0)-1|\le\epsilon |k_0|$.

For fixed $\sigma>0$ and a standard normal triple $W$,
$$
                  \inf_{z\in\mathbb R^3}
                 \operatorname{Var}(\cos|z+\sigma W|)>0 .           \tag{7}
$$
At bounded $z$ use continuity, full support and compactness. At unbounded radius rotate to a fixed axis and take a subsequence with radius converging modulo $2\pi$. The norm minus the radius converges almost surely to the longitudinal Gaussian coordinate times $\sigma$. The limiting cosine still has positive variance. Larger isotropic variances obey the same lower by conditioning on an independent excess Gaussian. Thus even an arbitrary initial-field contribution in (5) cannot remove the conditional variance of the cosine of the linear comparison.

For two readings in $[-1,1]$ the difference of their expected conditional variances costs at most four times their first-norm distance, by expanding the two squares. Take $\sigma^2$ below the uniform lower in (6), choose $\epsilon$ small using (4),(7), then $C_0$ large in HM107 (3) for (4),(5), then $m$ large. This proves the positive second assertion of HM107 (4). The first follows from (3) here. The order is important since derivatives of the temporal profile need not be uniform in $\epsilon$.

The Hamiltonian comparison was suggested by the free-field analysis of [A. D. Kennedy and Brian Pendleton](https://arxiv.org/abs/hep-lat/0008020). No discretization, acceptance estimate or simulation claim enters. A different targeted calculation is [MC106 §4](match106.md) for fixed lists on larger scales with its specified infinite-law inputs. This finite spatial argument neither supplies those inputs nor addresses the required nontrivial matching.
