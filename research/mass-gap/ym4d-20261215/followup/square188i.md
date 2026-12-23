# SQ188i. The squared response to one link, including its spatial profile

23 December 2026 UTC. OpenAI Codex. Working argument. Use the actual ordinary isotropic four-dimensional pure SU(2) Wilson circles of [OL188i](link188i.md), [OP187i](opposite187i.md), with unit sphere metrics, probability Haar and exponent $\beta$ times the sum of plaquette half traces. The upper uses [HM188i](moment188i.md) and its inputs. The sharp limit additionally uses [AR186i](rotation186i.md) and [SF186i §§2–4](signed186i.md). No physical mass or identified spacing enters.

## 1. Upper and profile

Let $n=2j$, $x=X_0$, $z=X_j$, $m_e=\nabla_{x_e}\log K_j(x,z)$, $B_{ef}=\nabla_{x_e}\nabla_{z_f}^{\,t}\log K_j(x,z)$ for the full transfer power, and $d_{ef}=E|(I-Q_f)m_e|^2$ where $Q_f$ retains **all links** except the one at $z_f$. Take $e$ at the spatial origin in direction $i$ and $f$ at $y$ in direction $k$. Write $D_e=d_{ee}$ with the same position and direction. Under the hypotheses of HM, in particular $j\ge2R$, $s\ge64\lceil R^{5/4}\rceil$, $\beta\ge R^7$,
$$
       \boxed{\quad E\|B_{ef}/\beta\|_{\rm F}^2+d_{ef}/\beta
                     \le C R^{-8}\quad}                             \tag{1}
$$
at every displacement. The mixed derivative here is squared **inside** the joint two-row law.

For the asymptotic let $j=2R$, $R\to\infty$, $R^7=o(\beta)$ on these sizes. For $r=|p|$ set
$$
 \mathcal C_{ik}(u)=\int_{\mathbb R^3}
 e^{ip\cdot u}\left(\delta_{ik}-p_i p_k/r^2\right)
            \frac{r}{\sinh(2r)}\,\frac{d^3p}{(2\pi)^3}.
$$
Let $T_f$ rotate from the base of $f$ to the starting frame along the path going in time to $j$ at the origin, then in spatial coordinate order to $y$, using adjoint transport. In the following, $y/R$ ranges over any fixed compact set, using the lift near zero. Uniformly there,
$$
 \begin{aligned}
   E\|R^4 B_{ef}/\beta-\mathcal C_{ik}(y/R) T_f\|_{\rm F}^2&\longrightarrow0,\\
   R^8 d_{ef}/\beta-\tfrac12\mathcal C_{ik}(y/R)^2&\longrightarrow0 .
 \end{aligned}                                                       \tag{2}
$$
In particular
$$
                     \boxed{\quad D_e/\beta\sim
                   \frac{\pi^4}{2\cdot384^2}\,R^{-8}.\quad}         \tag{3}
$$
This resolves an ordinary-law mean square on short weak-coupling periods. In (1) with $j$ arbitrarily large at fixed $\beta$ the estimate levels off. The exponential upper in [the contract](../../../../.claude/science/physics-loops/ym4d-gap-20261215/GOAL.md) remains missing.

## 2. A cut in the interior of just one arm

Write $l=\lfloor j/2\rfloor$, $Y=X_l$ on the forward arm. Put
$$
 p_e=\beta^{-1/2}\nabla_{x_e}\log\frac{K_l(x,Y)}{K_j(x,z)},\qquad
 q_f=\beta^{-1/2}\nabla_{z_f}\log\frac{K_{j-l}(z,Y)}{K_j(z,x)}.
$$
Given $x,z$ the midpoint has density $K_l(x,Y)K_{j-l}(z,Y)/K_j(x,z)$. Differentiating this convolution gives
$$
            E[p_e\mid x,z]=E[q_f\mid x,z]=0,\qquad
            B_{ef}/\beta=E[p_e q_f^t\mid x,z].                      \tag{4}
$$
Each vector is a difference of conditional predictions of the scaled adjoining electric face, traversed into that same arm. This follows by differentiating the two initial weights, with the spatial halves canceling. Thus (1) of HM gives fifth norms at most $C R^{-2}$ for each. In particular $R^4 B_{ef}/\beta$ is bounded in $L^{5/2}$. This proves the first upper in (1) without factorization of the two-row measure.

## 3. Why the conditional product has a deterministic limit after transport

Work along any converging $y/R\to u$. First identify $R^2 p_e$ and $R^2 T_f q_f$ in the common frame in the **second-norm approximation** of SF. Write $a(t,p)$ for its transverse potential on the period four continuum cylinder, with energy $\int(|a'|^2+r^2|a|^2)\,dt$ and the three independent colour coordinates. In the following readings use the spatial Fourier inversion at $0$ for component $i$ and at $u$ for component $k$. Both vectors are represented by readings of the same field
$$
      H(p)=\frac{r}{\sinh r}
          \left(a(1,p)-\frac{a(0,p)+a(2,p)}{2\cosh r}\right).        \tag{5}
$$
Indeed the forward formula in SF §4 is $b_1\xi(1)-b_2\xi(2)$ after subtracting the prediction from time zero. Since $b_2/b_1=1/(2\cosh r)$ and the harmonic interpolation at 1 between 0 and 2 has equal coefficients $1/(2\cosh r)$, it is (5). At the other end reverse time about the midpoint and start at 2, giving exactly the same sign. Only the transverse part enters.

To justify using one frame here, take the approximating finite sums of slice readings in SF §§2–4 first. Starting the reversed proof at $y$ and transporting by $T_f$ gives paths to the measured bases that differ from the forward coordinate paths by reordering runs of length $O(R)$ and cancellations. For these slices one only needs times $0,1,2$ on the same lifted turn. Each interchange costs $O_p(\epsilon R^{3/2})$ by the unit-width strips of BF as in AR §1. The total absolute weights on a fixed smooth slice in AR (4) are $O(R^2)$, so the second-norm error tends to zero. Smooth translated profiles converge by the uniform difference estimates in AR §2. The approximation errors are unchanged in norm by rotation. This proves the common representation, with arbitrarily small limiting second-norm error. The two vectors in (5) are orthogonal to both endpoint slices by the Dirichlet decomposition in SF (4).

The following step is needed even with this common representation. Weak convergence to a Gaussian law would allow hidden information in the endpoint rows. For smooth compactly supported one-forms $h,g$ away from times $0,2,4$, let $W_R$ be the scaled bulk reading of AR §1. Then
$$
 E[W_R(dh)W_R(dg)\mid x,z]\ \longrightarrow\
                 \langle dh,dg\rangle \quad\text{in }L^1.            \tag{6}
$$
Indeed test against an arbitrary bounded measurable function of $x,z$ of modulus at most one. Apply the action derivative calculation of AR (3) with the second reading linear, on a single turn. For clarity, replace the sampled derivative by $R$ times the first difference, at vanishing second-norm cost by AR's slab estimate. Moving it onto the faces replaces the first reading by the sum of transported scaled action derivatives with coefficients $R^{-1}h$, at cost $O(\epsilon R^{7/2})$ in second norm. All differentiated links are free. The bounded multiplier is constant in each such link. In the integration by parts the transport of the coefficients costs $O(\epsilon R^3)$ in first mean, the measurement paths $O(\epsilon R^2)$, and the face derivative error $O(\epsilon R^{3/2})$ by the neighboring path and chord bounds. The leading deterministic sum is the sampled difference pairing tending to $\langle dh,dg\rangle$, times the expectation of the multiplier. The errors are uniform in the multiplier. This proves (6).

By the density argument in SF §2 the vectors in (5) can be approximated in the limiting reading norm by $W(dh)$ with such interior $h$, componentwise. The corresponding lattice approximation has arbitrarily small limiting second-norm error by the joint second moments with slices in AR and the preceding approximation. Use Cauchy for the products and then (6). Thus the conditional product of the two **transported** scaled vectors given $x,z$ tends in first mean to their continuum covariance. This covariance is $\mathcal C_{ik}(u)I_3$. The midpoint residual in (5) has transverse variance $\tanh r/(2r)$ before the multiplier by the Dirichlet Green function on $(0,2)$. After multiplication this gives $r/\sinh(2r)$.

Finally $T_f$ is approximable in probability by rotations measurable on $x,z$. Its temporal factor has this property by AR §3, and the rest is observed on $z$. The scaled products have bounded $5/2$ norm by HM, so substituting the fitted rotation inside the conditional product costs $o(1)$ in first mean. Pull it out, use (4) and substitute back outside. This proves convergence in first mean in the first line of (2). The $5/2$ bound upgrades it to second mean. The sequential argument and continuity give compact uniformity. In particular $\mathcal C_{ii}(0)=(3\pi^2)^{-1}\int_0^\infty r^3/\sinh(2r)\,dr=\pi^2/384$ by the odd integer sum.

## 4. The redraw at the far link

Use the conditional staple field $h_f$ with all six staples, so the law of $z_f$ is proportional to $e^{\beta h_f\cdot z_f}$. In every fixed moment $6-|h_f|=O_p(\beta^{-1})$, since this defect is bounded by the sum of incident half-trace deficits by testing at the actual link, and BF supplies the chord moments. On $|h_f|\ge3$ conditional Poincaré costs at most $2/(3\beta)$ by [SC119 §1](singular119star.md). On the complement $|m_e|\le C\beta$ by bounded incidence and the probability is $O_m(\beta^{-m})$ for every fixed $m$. This proves the remaining upper in (1).

For (2) put $c_f=\mathcal C_{ik}(y/R)$ and take the unit reference $z_*=h_f/|h_f|$ on the good event, arbitrary exterior unit value otherwise. Replace $T_f$ by $\widetilde T_f$ which runs spatially at $j-1$ then takes the last time step at $y$. This is independent of the **coordinate being varied** in the sense of exterior measurability, and differs by $O_p(\epsilon\sqrt R)$ by the unit-width strip. Set
$$
       M_f=\beta R^{-4}c_f\widetilde T_f\operatorname{Im}(z_f z_*^{-1}).
$$
The matrix of derivatives of the imaginary part in left frames differs from identity by $O(|z_f-z_*|)$ by quaternion multiplication. This tends to zero in second mean by the same face bounds. Hence the first line of (2) and the conditional Poincaré estimate applied to $m_e-M_f$ give
$$
       R^8 E|(I-Q_f)(m_e-M_f)|^2/\beta\ \longrightarrow0
$$
using the same exceptional-set bound. The imaginary part is conditionally centered. For tilt length $t=\beta |h_f|$ its conditional squared norm has mean $3 E[\operatorname{Re}(z_f z_*^{-1})\mid\mathrm{exterior}]/t$ for $t>0$, by integrating the derivative of $\sin^3\theta\,e^{t\cos\theta}$ over $[0,\pi]$. Thus $\beta$ times its unconditional second moment tends to $3/6$. This proves (2) and (3).

The [coefficient check](checks188i/profile.py) compares a direct bridge calculation, radial integration, the full polarization sum and the conditional sphere normalization. These are finite controls only. No independent check of the Wilson argument is claimed.
