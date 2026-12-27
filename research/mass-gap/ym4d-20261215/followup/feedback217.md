# FM217. Choosing a Wilson motion from the observed field

27 December 2026 UTC. Use [MD217](motion217.md)'s actual stationary Wilson law on the spatial cube, including its normalization. Write $P_x(dy,dg)$ for the neighbor with its transport, $P$ for the row transition, $M=\|f\|_2^2>0$, $w=P|f|^2-|Pf|^2$ and $W=M-\|Pf\|^2$. Assume $W>0$, the constant case being immediate. A fixed list of directions can miss the gradient of a hidden label. Two constructions below let the directions depend on the row without paying for the number of possible direction values. The physical lower is still open.

## 1. What may be disclosed

For any subset $I$ of row links, condition on $X_{I^c}=z$. For velocities supported on $I$, (1)–(3) of MD217 hold with this conditioning on the left and with
$$
 M_z=E[P|f|^2(X)\mid z],\qquad W_z=E[w(X)\mid z]
$$
on the right. Indeed both conditional densities of the central row in the tilted experiment simply restrict to the fiber of $z$ and renormalize against Haar on $I$. Every displacement preserves this Haar measure, and only derivatives with $z$ fixed enter. In particular the entire list of $N$ directions may be any measurable function of $z$. Integrating in $z$ recovers the original bounds by concavity of $W\log(M/W)$ and $W^{1-1/p}M^{1/p}$, including the linear subtraction in (3). The supremum of the conditional mean squared derivative over **all** unit directions supported on $I$ costs $N=1$ by continuity and a countable dense set. A direction depending freely on the remaining active coordinates as well is outside this argument.

Another admissible disclosure is a simulated neighbor with a specific bias. For a row $x$ take a reference law $\pi_x$ of a direction by drawing
$$
                (z,h')\ \sim\ |f(z)|^2 P_x(dz,dh')/P|f|^2(x)
$$
and mapping this pair to any unit-ball direction, with optional independent randomness. The map is fixed and has no additional access to $x$. In the proof of MD217 (1) both conditional moment bounds can use this direction, since both conditionings fix $(z,h')$. A fresh second neighbor supplies the score $S_v$. For **any** direction law $\kappa_x$ set
$$
       I=\int D_{\rm KL}(\kappa_x\|\pi_x)\,w(x)d\mu(x)/W .
$$
Then, in natural logarithms,
$$
 \int\!\!\int |D_v Pf(x)|^2\,d\kappa_x(v)d\mu(x)
 \le 288\beta W\big[\log(3M/W)+I\big].                              \tag{1}
$$
Indeed $A_v(x)=E_{P_x} S_v^2$ has exponential moment at scale $288\beta$ at most three under $\mu(dx)P|f|^2(x)\pi_x(dv)/M$ by conditional Jensen and MD217 (1). Under $w\,d\mu\,d\pi_x/W$ it is at most $3M/W$. Insert $d\kappa_x/d\pi_x$ and apply log Jensen after subtracting the log likelihood inside the average under $w\,d\mu\,d\kappa_x/W$. Truncation gives the inequality whenever $I$ is finite. Multiply by $W$ and use $|D_vPf|^2\le w A_v$.

If $d\kappa_x/d\pi_x\le H$ then MD217 (3) holds with the direction maximum replaced by conditional expectation under $\kappa_x$ and $N$ replaced by $H$. In its proof the $p$-th exponential moment now costs $2H$ by integration against the biased-neighbor law. In particular the number of bits in the neighbor itself need not appear. An unbiased neighbor is a different law. Neither the tilt nor the use of a second independent neighbor may be dropped on this reasoning.

## 2. Smooth choice on all links at once

Let $v(x)$ be a $C^1$ field of imaginary quaternions with $\|v(x)\|_2\le1$. In right-trivialized coordinates, with tangent input $u x$, let $L_x u$ be the derivative of the array of coefficients $v$ in that direction. Assume everywhere
$$
                    \|L_x\|_{\rm HS}\le K,\qquad
                    \|L_x\|_{\rm op}\le J .
$$
For $\Phi_r(x)=\exp(r v(x))x$ the displacement uses the **initial** direction throughout. For a list of $N$ such fields, $p\ge1$ and $8pRJ\le1$,
$$
 \int\max_v\sup_{|r|\le R}|Pf(\Phi_r(x))-Pf(x)|^2\,d\mu
 \le W\left[\exp\left(2\beta R^2+4p A R^2+
                       \frac{\log(2NM/W)}{p}\right)-1\right],
 \quad A=36\beta+4K^2+8K .                                          \tag{2}
$$

For $|r|J\le1/2$ the map is bijective. The inverse at $y$ is the unique fixed point of $x\mapsto\exp(-r v(x))y$ by contraction in the product round distance. The differential of the exponential is an average of isometries after trivialization, by differentiating the exponential series or its integral formula. After removal of an orthogonal factor, the differential of $\Phi_r$ is $I+B$ with
$$
            B=r\int_0^1\operatorname{Ad}_{\exp(-ur v(x))} L_x\,du .
$$
The adjoint acts componentwise. Thus $\|B\|_{\rm op}\le1/2$ and $\|B\|_{\rm HS}\le |r|K$, so the map is a diffeomorphism. For each link the adjoint rotates through twice the quaternion angle, giving
$\|\operatorname{Ad}_{\exp(-ur v)}-I\|_{\rm HS}\le 2\sqrt2\,u|r|$
on the full tangent space by the squared speed bound. Hence $|\operatorname{tr}(B-r L_x)|\le\sqrt2 r^2 K$. The log determinant terms of order at least two cost at most $\|B\|_{\rm HS}^2$ by the series, using $|\operatorname{tr} B^j|\le\|B\|_{\rm HS}^2\|B\|_{\rm op}^{j-2}$. The Haar Jacobian therefore satisfies
$$
            \log{\rm Jac}\,\Phi_r\ge
                 r\operatorname{tr}L_x-r^2(K^2+2K).
$$
This keeps the possibly large trace with its sign.

Apply this change of variables separately to each conditional central density $b$ in MD217 §1. Taylor along the fixed velocity at $x$ gives
$$
 E_b\exp\{r(D_{v(x)}\log b+\operatorname{tr} L_x)\}
      \le \exp\{(9\beta+K^2+2K)r^2\}.
$$
The two traces cancel in the **difference** of scores. Cauchy then gives $E_* e^{r S_{v(X)}}\le e^{A r^2}$ for $4|r|J\le1$. In the likelihood comparison of MD217 (3) the direction is held fixed at its value for the initial $x$. The only moment arguments needed are $\pm 2pR$, proving (2). This restricted moment interval would not justify integrating a Gaussian tail to infinity.

An example is the simultaneous spatial plaquette force. For $U=\sum_{p\ {\rm spatial}} F_p$, set $v=(\nabla U)/(4\sqrt{3V})$ in right-trivialized coordinates. Each component link has norm at most four before scaling. Each derivative block of an incident term has bounded norm by quaternion multiplication, including differentiation along the same link, and each block row and column has bounded support. Thus $K=O(1)$ and $J=O(V^{-1/2})$. The step can act on the entire row and is gauge equivariant by invariance of $U$ and the product metric. The denominator is deterministic. Dividing by a force norm that may approach zero would require new bounds.

At $\beta\le c\log m$, $N\le m^D$ with fixed $c,D>0$ and uniformly bounded $K,J$, set $p=4(D+1)$ and take $R>0$ fixed sufficiently small that $8pRJ\le1$ and $(2+144p)cR^2<1/4$. For any unit vector $q$ in $[e^{-E/m},1]$ of $P$, use $f=P^{-1}q$ there. Then (2) is $O(m^{-1/2})$ for fixed $E>0$, uniformly in spatial side and for any normalized survivor after any wait in this band. This conclusion allows $f$-dependent choices satisfying the same stated bounds. The small response is necessary for a slow label. A collective sign as in MD217 §3 can pass it with vanishing physical edge.

One derivative admits a stronger estimate. Put $H_0=\log(12M/W)$. Then
$$
  \int |D_{v(x)}Pf|^2\,d\mu
  \le C W\big[\beta(1+\sqrt V J)+A\sqrt{H_0}+
                                      \sqrt A\, J H_0\big].         \tag{2a}
$$
To check the derivative of the velocity, use the new two-neighbor tilt and smaller neighbor $D$ of MD217 §4. The bound on the conditional density $b$ given both neighbors, differentiated twice at zero, gives $E_{\rm new}(D_v\log b+\operatorname{tr}L_x)^2\le C A$ (the linear term vanishes by the two signs). For the centered single-neighbor score $S_D$ the smaller-neighbor selection and the restricted moment bound above give
$$
 \Pr_{\rm new}(|S_D|>y)\le
 \min\{1,(8M/W)\exp[-c\min(y^2/A,y/J)]\}.
$$
Use the exponential parameter $\min(y/(2A),1/(4J))$ and interpret the second cutoff as infinite for $J=0$. Integration gives $E_{\rm new}S_D^2\le C(AH_0+J^2H_0^2)$, for instance by testing the threshold $C(\sqrt{A(H_0+t)}+J(H_0+t))$ for $t\ge0$. In the derivative of $S_D$ a moving direction adds $S_{L_x v,D}$, bounded by $2\beta\sqrt{3V}J$ using just the temporal exponent. Thus the conditional variance of the score is bounded by $2\beta+2\beta\sqrt{3V}J-D_v S_D$ with the full directional derivative on the right. Integrate by parts in the conditional central density to replace the last term in expectation by $S_D(D_v\log b+\operatorname{tr}L_x)$. Here the right-invariant frame has zero divergence for each basis field. Cauchy and the $w$-weighted derivative bound prove (2a). In particular the acceleration price stays bounded in units of $\beta$ for the displayed force. It can grow with the volume for a general field.

## 3. An arbitrary coupling, with the gauge orbit removed

Write $d(x,x')=\min_g\sum_\ell|x_\ell-(gx')_\ell|$ in chord distance. For any two rows, put $b=\beta d(x,x')$. Then
$$
 |Pf(x)-Pf(x')|^2\le 2\sinh^2(b/2)\,[w(x)+w(x')].                   \tag{3}
$$
Align the second starting row at a minimizing gauge, using invariance of its row transition. Compare the two probabilities of the neighbor **with** its transport after this alignment. Their log likelihood ratio has oscillation at most $2b$ since all terms except the dot products and starting constants cancel. Against their half-sum $\nu$, let $\theta$ be the difference of densities divided by their sum. It has mean zero. Its range is in $[-\tanh a,\tanh c]$ for $a,c\ge0$, $a+c\le b$, by applying $\tanh$ to half the log likelihood ratio. Thus $E_\nu\theta^2\le\tanh a\tanh c\le\tanh^2(b/2)$ by the two-endpoint variance bound and log concavity. For $\Delta=Pf(x)-Pf(x')$, Cauchy after centering at $\nu f$ gives
$$
        |\Delta|^2/4\le E_\nu\theta^2\,
                \big((w(x)+w(x'))/2+|\Delta|^2/4\big).
$$
Rearrange. The constant is attained for abstract binary laws with opposite probabilities in the likelihood ratio $e^{\pm b}$ and a nonconstant reading.

For **any** coupling with both marginals $\mu$ and $d\le r$ almost surely, the mean squared change is bounded by $4\sinh^2(\beta r/2) W$. No choice cost enters for the moved locations. For the same unit $q$ this tends to zero if $\limsup\beta r/\log m<1$. A move of $k$ arbitrary links permits $r=2k$. For a general $L^2$ reading $F$, set $D(x)=E_{P_x}|F(x)-F(Y)|^2$. The two neighbor laws have overlap $\int(1-|\theta|)d\nu\ge 1-\tanh(b/2)$ by the same estimate. Integrating $|F(x)-F(x')|^2\le2(|F(x)-F(Y)|^2+|F(x')-F(Y)|^2)$ over their common part gives
$$
                |F(x)-F(x')|^2 \le (1+e^b)[D(x)+D(x')].             \tag{4}
$$
In particular after discarding a set of $\mu$-mass at most $4(1+e^{\beta r})\langle F,(1-P)F\rangle$, an indicator is constant on every pair of remaining rows at distance $\le r$. Discard those with $D(x)\ge 1/[2(1+e^{\beta r})]$. The exceptional set works simultaneously for all such pairs. These assertions are about versions on a common full-measure set. They do not estimate the number of short steps needed to cross an arbitrary cut.

**Decision.** Test a conditional lower on the response of low vectors, outside rare exceptional cuts, using the force family or the biased neighbor in (1). A bound valid for all raw unit functions is implausible for short moves. Even with independent Haar refresh, the normalized sum of $d_0$ separated plaquette half traces has variance one and changes by at most $C r/\sqrt{d_0}$ under distance $r$, by telescoping at disjoint links. The refresh has no positive-eigenvalue centered band. The missing restriction to the actual slow band is essential. [Checks](feedback217.py) exercise the conditional tilt, Jacobian cost and optimal binary inequality. These are working estimates, with independent verification and the mass gap open.
