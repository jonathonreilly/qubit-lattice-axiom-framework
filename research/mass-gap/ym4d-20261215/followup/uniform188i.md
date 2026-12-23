# UT188i. Uniform coupling constants and the normalized spectral weights

23 December 2026 UTC. OpenAI Codex. Working refinement of [EC188i §§1–2](energy188i.md) on precisely its ordinary four-dimensional Wilson tori, same-period signed test $A$, mixed block $B$ and redraw $D$. Use the notation there with top transfer eigenvalue one. All constants below are absolute.

Put $b=\min(\beta,\beta^2)$, $\theta=k/j$, $4\le k<j$, and
$$
      p_a=e^{-2j E_a}/Z_{2j},\qquad
      v=\min\left(1,\,\sum_a p_a^\theta\,(A/b)^{1-\theta}\right).
$$
The sum, the exponential of $1-\theta$ times the Rényi entropy, is $Z_{2k}/Z_{2j}^\theta$. We get
$$
 \begin{aligned}
             A&\le C b/j,\qquad E\|B\|_{\rm F}\le C b v ,\\
             E\|B\|_{\rm F}^2&\le C b^2 v\log(e/v),\\
             D&\le C\frac{b^2}{1+\beta}\,v\log^2(e/v).              \tag{1}
 \end{aligned}
$$
Use the continuous values at zero. For instance, at $\beta\ge1$ the last bound is in units of $\beta$, uniformly up to weak coupling. The logarithms do not cost a fixed-coupling exponential rate. Equation (1) still has a spectral sum, which can block any time decay at large volume.

## 1. One face

For any one plaquette with holonomy $P$ we use
$$
             E\exp\big(\tfrac12\beta(1-\operatorname{Re}P)\big)
                                      \le C.                         \tag{2}
$$
Here is a direct derivation without a volume estimate. In temporal gauge on a crossing through the face use the kernel $L_t(x,y)=\exp(t(x\cdot y-1))$ on its one transverse link, $x,y\in S^3$. In positive operator order $L_{t/2}\le C L_t$. Indeed the degree-$l$ harmonic eigenvalue is
$$
 \frac{2e^{-t}}{\pi(l+1)}
       \int_0^\pi e^{t\cos u}\sin((l+1)u)\sin u\,du
              =\frac{2e^{-t}}t I_{l+1}(t).
$$
The radial projection uses the normalized zonal function $\sin((l+1)u)/((l+1)\sin u)$, obtained by solving the radial sphere equation with value one at zero, or the SU(2) character divided by dimension. Integration by parts gives the second expression using the order-$m$ cosine coefficient $I_m(t)=\pi^{-1}\int_0^\pi e^{t\cos u}\cos(mu)\,du$.

Each ratio $I_{m+1}/I_m$ is increasing for $m\ge1$. For detail the positive series for $I_m$ is $\sum_{q\ge0}(t/2)^{2q+m}/(q!(q+m)!)$ by the two exponentials on the circle. Differentiation gives $I_{m+1}/I_m=(\log(t^{-m}I_m))'$. Up to a constant $t^{-m}I_m$ is the integral of $e^{t v}(1-v^2)^{m-1/2}$ on $[-1,1]$, by expansion and the beta integral. Its log is convex by Cauchy. Thus the degree-$l$ eigenvalue divided by the degree-zero one is increasing by the product of these ratios. The constant eigenvalue itself is comparable to $(1+t)^{-3/2}$ by integrating in the polar angle near the pole and using $1-\cos u\asymp u^2$ on $[0,\pi]$. This proves the order bound.

In the full crossing keep all the other link kernels unchanged. Tensoring, sandwiching with the spatial half weights, and tracing against the remaining positive transfer power with its gauge projection preserve this comparison. Equivalently keep the projection at the closing seam as in [BF186i §2](boundary186i.md). The ratio of these two integrals is the left side of (2).

## 2. From the signed form to the conditional square

Each incident log derivative of an open arm has a uniform exponential square moment in units of $\sqrt b$ under an ordinary circle, before projecting onto the pins. For small $\beta$ use the pointwise bound $C\beta$. Otherwise use (2), $|\operatorname{Im}P|^2\le2(1-\operatorname{Re}P)$ and bounded incidence. This applies at either end. In particular the variance argument of [OL188i §2](link188i.md) for $|W|\le1$ gives the first inequality for $A$.

Conditional Jensen for the mixed derivative in its covariance form gives $E\exp(c\|B\|_{\rm F}/b)\le C$. Also on the period $2k$,
$$
  \|\nabla_x K_k\|_2\le C\sqrt{b Z_{2k}},\qquad
  \|\nabla_x\nabla_z^t K_k\|_2\le C b\sqrt{Z_{2k}} .
$$
The two derivatives on the kernel divide by $K_k$ to give a conditional product expectation, since the two incident weights are disjoint. Use fourth moments of their first derivatives. As in EC §2 the same bounds hold for complex powers of real part $k$. Retain the denominator on the high part in that proof. Thus for every $H\ge0$,
$$
               E\|B\|_{\rm F}\le C Z_{2k}
               \left(Ae^{kH}+(b/Z_{2j})e^{-(j-k)H}\right).
$$
Take $H=j^{-1}\log(b/(A Z_{2j}))$ if positive. If nonpositive, $v=1$ by $Z_{2k}\ge Z_{2j}$ and the direct moment bound suffices. At $A=0$ take the limit in $H$. This proves the first line of (1). Split the mixed square at $\|B\|_{\rm F}/b=C_0\log(e/v)$. Below use the first moment, above use the exponential moment with $C_0$ sufficiently large. This proves the second line.

Finally for $\beta\ge1$ the conditional sphere gap costs at most $C/\beta$ in the variance bound when the six-staple vector without its $\beta$ has length at least three. The bad event is exterior measurable and has probability at most $C e^{-c\beta}$ by (2), since the sum of the six half-trace deficits there is at least three. Use [SC119 §1](singular119star.md) with gap at least two also there. By Cauchy and the fourth moment the bad-event contribution to $D$ is at most
$$
                 C b^2 \min\{v\log(e/v),e^{-c'\beta}\}.
$$
If $\log(e/v)\ge c'\beta/2$ use the first term, otherwise use $e^{-c'\beta}\le C v/\beta$. For $\beta<1$ use gap two throughout. This proves (1). No fixed-coupling time exponential is asserted. The comparison in EC §3 still has bounded current-period trace while its earlier spectral sum is large.
