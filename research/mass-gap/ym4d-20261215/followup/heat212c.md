# HT212c. A volume-free upper on the full transfer heat by stationary pair heat

26 December 2026 UTC. Working argument on the supplied pure isotropic four-dimensional Wilson SU(2) action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$, probability Haar. We remove the high-level truncation and the auxiliary Gaussian factor in the comparison in [211b §1](sources211b.md). The resulting **classical** heat upper needed on the right is open at logarithmic running.

## 1. The estimate

Fix spatial side $s\ge4$, $V=s^3$, $\beta>0$, $l=\max(1,\beta)$. Let $P$ be the positive stationary row transfer, with time-link integration, both spatial half weights, actual Perron division and ground-state conjugation. Use the **true stationary path** $\mu$ of $b\ge1$ consecutive bonds including the time links and both endpoint rows. Let
$$
 A=\frac1l\sum_e\nabla_e^*\nabla_e,\qquad
 Z(t)=\operatorname{Tr}_{\rm inv} e^{-t A},\qquad
 c_a=\int_0^{1/2}\frac{du}{1+12u^2+(a-2)u(1-u)}.
$$
Use the product of unit round metrics and adjoints in $\mu$. The trace is on gauge invariants under the full vertex group of this interval. Write $c=c_{168}$, about $0.030116$, and $h=(\log8065)/168$. For **every** $B>0$ with $t=cB>h$,
$$
 \boxed{\qquad \operatorname{Tr}P^B\ \le\ Z(t-h).\qquad}             \tag{1}
$$
In particular use $b=1$ and all integers $B\ge 2$. With $d=\sqrt{166^2+616}$, factor the denominator as $(1+\alpha u)(1-\delta u)$, $\alpha=(d+166)/2,\ \delta=(d-166)/2$. Then $c=d^{-1}\log[(1+\alpha/2)/(1-\delta/2)]>0.030$.

The inequality includes all multiplicities. No selected observable, bound on its supremum, or large spatial volume per Gaussian degree is required. The right side needs the **Perron** endpoints. A short periodic or freely pinned law cannot be substituted.

## 2. Interpolation with a common gauge

For every $a\ge2$ the preliminary estimate is
$$
       \operatorname{Tr}P^B\le
       (1-e^{-a c_a B})^{-12V} Z(c_a B).                            \tag{2}
$$

Put $D=12V$ and work with the first bond. Transport the second row into the frame of the first with the actual time links $g$, writing $X=X_0$, $Y=gX_1$. The pair density against row Haar is proportional to
$\rho(X)\exp(-\beta |X-Y|^2/2)\rho(Y)$, where $\rho=M\psi$ for the spatial half weight $M$ and positive Perron function $\psi$. This follows by the change of row variables and gauge invariance. On invariant row functions the temporal-gauge and physical kernels agree. Take an independent standard $D$-normal $G$ and put
$$
  Z_u=(1-u)X+uY+\sqrt{u(1-u)/\beta}\,G,\qquad
  F_u f(z)=E[f(X)\mid Z_u=z].
$$
The auxiliary variable transforms by the same orthogonal action as $X$. For bounded continuous invariant $f$, $F_u f$ is invariant. For $0<u<1$ write $h_u$ for convolution of $\rho\,dX$ with the ambient normal of covariance $uI/\beta$. The density of $Z_u$ is proportional to $h_u h_{1-u}$ with constant independent of $u$, and $F_u f$ is the corresponding quotient with $f\rho$ in the numerator and $\rho$ in the denominator, both at $u$.

Take the first $d_0$ orthonormal eigenvectors $f_i$ with positive ratios $r_i$ in descending order, starting with one. They are continuous by smoothing. Let $G_u,H_u$ be respectively the Gram of their images and of the ambient gradients under the law of $Z_u$. Then
$$
              -G'_u=H_u/\beta,\quad G_0=I,\quad
                      G_{1/2}=\operatorname{diag}(r_i).
$$
Indeed the heat equation gives $(2\beta)\partial_u F_u f=\Delta F_u f+2\nabla\log h_u\cdot\nabla F_u f$ and the opposite equations differentiate the density. Product integration by parts gives the identity, with Gaussian tails on compact interior time ranges. At zero use best prediction and continuity by approximating each $f_i(X)$ by a bounded continuous extension evaluated at $Z_u\to X$. At $1/2$ use conditional independence with equal posteriors. In particular the Gram stays positive definite on this half interval.

On the path times $G$, use $A+a\mathcal N$ with $\mathcal N$ the positive normal Ornstein–Uhlenbeck operator. Restrict to **simultaneous** gauge invariants and denote the ordered levels by $y_i$. A pulled-back gradient with ambient value $v$ costs at most
$$
 \left[\frac{(1-u)^2+13u^2}{l}+\frac{a u(1-u)}{\beta}\right]|v|^2
          \le [1+12u^2+(a-2)u(1-u)]|v|^2/\beta .
$$
The two row tangent projections have norm at most one. Each temporal link acts isometrically on an incident tangent input, with six spatial links to sum and two endpoints per spatial link, hence the extra $12u^2$. Orthonormalize by $G_u^{-1/2}$ and apply the variational principle. With $E_i=-\log r_i$ this gives
$$
       \sum_{i\le d_0} E_i
        =\int_0^{1/2}\operatorname{Tr}(G_u^{-1}H_u)\,du/\beta
        \ \ge\ c_a \sum_{i\le d_0} y_i .                          \tag{3}
$$
Take the supremum of $d_0 q$ minus either sum over finite initial segments, including the empty one. This compares the sums of $(q-E_i)_+$ and $(q-c_a y_i)_+$. Integration with $B^2 e^{-Bq}$ proves the corresponding heat comparison.

In normal degree $j$, the invariant product heat at $\tau=c_a B$ is
$$
 e^{-a\tau j}\int \chi_j(k)\operatorname{Tr}(U_k e^{-\tau A})\,dk ,
$$
where $\chi_j$ is the normal degree character and $U_k$ the path gauge action. The latter trace uses the **full** path space. It is nonnegative by the positive scalar heat kernel integrated on $(x,kx)$ against the path law. The density is positive and smooth on a compact manifold and the action preserves it. The character is bounded in modulus by $\binom{D+j-1}{j}$. Average first and sum this bound to get (2). The invariant space is not the product of the two invariant spaces. At $q\le a c_a$ the positive-part comparison itself costs no normal factor since only degree zero can contribute.

## 3. A uniform local thermal cost

Use a real smooth orthonormal invariant eigenbasis $v_i$ of $A$ with eigenvalues $\lambda_i$. This exists by compact ellipticity and commutation with the gauge projection. At any $t>0$ put $p_i=e^{-t\lambda_i}/Z(t)$. For one temporal plaquette $p$ define
$$
 e_p=\sum_i p_i\sum_{e\in p}\|\nabla_e v_i\|_\mu^2/l .
$$
We claim
$$
                       e_p\ge e^{-168t}.                           \tag{4}
$$
Take $\theta=\arccos(\operatorname{Tr} U_p/2)$ and $H=\exp(i\sqrt l\,\theta)$. In each of the four links, holding the rest fixed, $\theta$ is the polar angle on $S^3$ up to an isometry. Put $D_H=\nabla\bar H\cdot\nabla/l$ and use matrix entries with output index first, all in the invariant space. The function $H$ is Lipschitz, with $\Delta_e H=H(-l+2i\sqrt l\cot\theta)$ in weak $L^2$. Indeed excise both polar caps, whose boundary flux is $O(\epsilon^2)$ at fixed parameters, and use the radial weight $\sin^2\theta$. Thus $Hv_i$ belongs to the operator domain, and $D_H v_i$ is invariant.

For $\Delta_{ji}=\lambda_j-\lambda_i$, integration by parts and the real basis give
$$
 \Delta_{ji}H_{ji}=\overline{(D_H)_{ij}-(D_H)_{ji}},\qquad
 \sum_{i,j}p_i\Delta_{ji}|H_{ji}|^2=4 .
$$
For the latter subtract the forms of $Hv_i$ and $v_i$. The phase cross term vanishes. Over $\Delta_{ji}>0$ alone the first moment $S$ is therefore at least four. The second moment with an extra exponential satisfies
$$
 \sum_{\Delta_{ji}>0} p_i e^{-t\Delta_{ji}}\Delta_{ji}^2|H_{ji}|^2
 \le 2\sum_{\Delta_{ji}>0}
      (p_j|(D_H)_{ij}|^2+p_i|(D_H)_{ji}|^2)
 \le 8e_p .
$$
Indeed the two triangular sums are disjoint after transposition, and $\sum_i p_i\|D_H v_i\|^2\le4e_p$. Cauchy using $\sum p_i|H_{ji}|^2=1$ (summed over both indices), then Jensen with probability weights $p_i\Delta_{ji}|H_{ji}|^2/S$ on positive differences, gives
$$
       \sqrt{8e_p}\ge S e^{-t M_2/(2S)}\ge4e^{-t M_2/8},\qquad
       M_2=\sum_i p_i\|[A,H]v_i\|^2 .
$$

To bound $M_2$ write $g_i=\sqrt{\mu}\,v_i$ in Haar coordinates, using the density for $\mu$. For **each** link $e$, $-\Delta_e\log\mu\le18\beta$. Indeed with remaining links fixed the density in this one is a positive mixture of exponentials of linear fields of norm $\le6\beta$. At a spatial endpoint use $\rho=M\psi=\mathrm{const}\cdot M^2\int K(\cdot,y)\rho(y)\,dy$ with the temporal-gauge crossing $K$. This supplies a full spatial weight and the one missing exterior neighbor, including at $b=1$. Apply $\Delta_e$ to the log mixture and drop a nonnegative conditional variance, using $\Delta_e x=-3x$ in the ambient link coordinates. Conjugating the gradient square to Haar adds the potential $\Delta_e\log\mu/2+|\nabla_e\log\mu|^2/4$ before division by $l$, so
$$
                   \|\nabla_e g_i\|^2\le \|\nabla_e v_i\|_\mu^2+9\beta .
$$
The potential commutes with $H$. In Haar variables,
$$
 \sqrt\mu[A,H]v_i
 =H\left[4g_i-\frac{2i}{\sqrt l}
              \sum_{e\in p}(\partial_{\theta,e}+\cot\theta)g_i\right].
$$
On each polar sphere $\|(\partial_\theta+\cot\theta)g\|^2=\|\partial_\theta g\|^2+\|g\|^2$ by integrating the cross term with weight $\sin^2\theta$. Reality, Cauchy on the four summands and the last gradient bound give
$M_2\le16+16(e_p+36+4)=656+16e_p$. If $e_p\le1$ then $e_p\ge2e^{-168t}$ by the Jensen inequality above. If $e_p>1$ the desired (4) is automatic.

## 4. Remove the normal factor before taking volume limits

There are $3bV$ temporal plaquettes, with each path link counted at most six times. Hence $-(\log Z)'(t)\ge bV e^{-168t}/2$. At $t>h$,
$$
 \log Z(t-h)-\log Z(t)
     \ge bV e^{-168t}(e^{168h}-1)/336
     \ge -12V\log(1-e^{-168t}).
$$
The last step uses $e^{-168t}<1/2$ and $b\ge1$. Apply (2) with $a=168$. This proves (1), with no residual volume error.

At inverse spacing $m$, physical side $L=s/m$, $B\sim C m\log L$, (1) with $b=1$ transfers [GA30.5](activation30.md) from the stationary pair log trace at $cB-h$. For a stronger absolute test take the spatial limit at each sufficiently large fixed $m$ and then refine. If $Z(cB-h)-1\le L^{-\gamma+o(1)}$ with fixed $\gamma>0$, the largest centered ratio satisfies $\limsup_{L\to\infty}r_1^{\lceil mT\rceil}\le e^{-\gamma T/C}$ for every $T>0$. All normalized survivors after arbitrary prior waits are included. A strongly continuous total match with constants identified would inherit the loss. Neither that construction nor the needed pair bound has been proved.

**Controls.** For independent real Gaussian row chains of covariance $e^{-E|k|}/(2\beta\sinh E)$, $\beta\ge1$, the pair gradient divided by $\beta$ has one-coordinate rates $e^E-1,e^E+1$, by inverting its covariance. The transfer energies are $jE$, $j\ge0$, by the Hermite generating function. The pair heat comparison with the displayed late time passes for $E=\mu/m$, $\mu>0$ fixed, and polynomially many copies in $L$ at sufficiently large $C$. Replacing that time by $B$ fails at fixed $E>0$ as $B\to\infty$. At $E_j=2\pi|j|/(mL)$ on the three-dimensional momentum grid excluding zero, the cube $0<|j|\le c' L/\log L$ gives log heat at least order $(L/\log L)^3$ on both tests. A single extra mode with $mE=L^{-2}$ defeats the absolute test. These are controls, not bounds for a tuned Wilson law.

**Decision.** Work on the invariant pair heat with the two endpoint factors. Arbitrarily long classical paths add their own excitation entropy. [GD119 (6)](singular119.md) remains useful for their very low levels. The Gaussian proof uses the differentiated prediction idea of [Klartag and Putterman](https://arxiv.org/pdf/2107.09496), Proposition 2.3, (13) and the quotient argument near (34), with a two-sided density and a new trace comparison. Their spectral monotonicity uses log concavity, which we do not assume. [Finite diagnostics](heat212c.py) check Gaussian ratios, the polar commutator and the time debit. Same-family working mathematics. Independent and formal checks remain open.
