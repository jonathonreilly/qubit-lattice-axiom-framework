# SW189i. The signed optimum and the weight near equal energies on short Wilson circles

23 December 2026 UTC. OpenAI Codex. Working proof. The distinction below concerns two orders of optimization in the [188i question §2](sources188i.md). On the stated sizes, maximizing the total response gives a **cubic** small-window law. An admissible bounded field gives a **linear** law instead. In particular the cubic upper cannot be imposed uniformly on the test class. The window here is in the difference of actual transfer energies.

## 1. Results

Use [OL188i §§1–2](link188i.md) and [SG189i §1](spatial189i.md) with even spatial side $s\ge64\lceil R^{5/4}\rceil$, period $n=4R=2j$, $R\to\infty$ integral and $R^7=o(\beta)$. The action is ordinary pure isotropic SU(2) Wilson with exponent $\beta$ times plaquette half traces, probability Haar. The link $e$ is fixed at the origin in spatial direction $i$. The observable is $O=W(X)\cdot(a_e-c_e)$ in SG. Each real field $W$ uses its **own row only**, $|W|\le1$. It can depend on all the parameters and is gauge covariant. For the signed supremum $A_e$ one may impose covariance without loss by gauge averaging on the two rows separately.

For a real orthonormal transfer eigenbasis on the physical row let the positive eigenvalues be $\lambda_b$ and let $J_W$ be the real skew two-step insertion in the corresponding units. Define the finite even measure
$$
 \eta_{R,W}={R^4\over\beta\operatorname{Tr}T^{4R}}
 \sum_{a,b}(\lambda_a\lambda_b)^{2R-2}|(J_W)_{ab}|^2
        \delta_{\,R\log(\lambda_a/\lambda_b)} .
$$
It is unchanged by dividing $T$ by its Perron value and $J_W$ by the square thereof. For integers $k$ with $|k|<2R-2$ its bilateral Laplace transform at $k/R$ is $R^4 C(2R+k,0)/\beta$. Thus its mass is twice the scaled signed form. Define the even density on the real line
$$
                     f(x)={|x|^3\over 3\pi^2\sinh(2|x|)},\qquad f(0)=0.
$$

**Optimum.** On the inputs of [SQ188i (2)](square188i.md), [AR186i](rotation186i.md), [SF186i §§2–4](signed186i.md) and [HM188i (1)](moment188i.md),
$$
 \boxed{\quad {R^4 A_e\over\beta}\longrightarrow{\pi^2\over384},
 \qquad \eta_{R,W_R}\ \Longrightarrow\ f(x)\,dx
 \quad\text{for every asymptotically maximizing sequence}.\quad}       \tag{1}
$$
Here asymptotically maximizing means attaining a fraction tending to one of $A_e$. Thus $A_e/j(0)\to1/6$ for the endpoint statistic of SF (1). There exist smooth bounded asymptotically maximizing fields. They may need growing support. In particular
$$
 \lim_{h\downarrow0}h^{-3}\lim_{R\to\infty}
              \eta_{R,W_R}([-h,h])={1\over9\pi^2}.                   \tag{2}
$$
The exact equality part is $o(1)$ in these units for any such sequence.

**A different test.** There are smooth covariant fields $V_R$, supported in a fixed multiple of $R$, with
$$
 \boxed{\quad
 \lim_{h\downarrow0}h^{-1}\lim_{R\to\infty}
                 \eta_{R,V_R}([-h,h])=c_V\in(0,\infty).\quad}         \tag{3}
$$
The limiting density is explicit in §5. Hence using the unrestricted optimizer to price the small-difference supremum loses an unbounded factor. This does not contradict [EQ189i](equal189i.md) at fixed volume. The two limits in (2) and (3) are ordered. No shrinking-window error bound at finite $R$ is asserted.

## 2. Attaining the coefficient with separate rows

Let $P_t$ transport from row $t$ at the origin back to zero by the positive temporal line in the adjoint representation. Write $W_t=W(X_t)$. SQ (2) gives, with $c_*=\pi^2/384$,
$$
 {R^4\over\beta} E\, W_0^t B_{ee} W_{2R}
              = c_* E\,W_0\cdot P_{2R}W_{2R}+o(1)                  \tag{4}
$$
uniformly in bounded fields. Here the superscript $t$ on a vector means transpose. This bounds the supremum above. The recoverability of the transport from the **pair** of rows in AR does not alone give a lower for separate fields.

Use the spatial statistic $Z_t^{\rm loc}(g)$ of AR (4), with its origin at the given link. It sums the scaled spatial imaginary plaquettes transported by the row coordinate paths, against the unscaled discrete curl of $g(\cdot/R)$ for a smooth compactly supported real spatial one-form $g$. It transforms as an adjoint vector at that origin. With $r=|p|_2$, $\pi_p=I-pp^t/r^2$, write
$$
   d\alpha_g(p)=\tfrac12 r^3|\pi_p\widehat g(p)|^2\,{d^3p\over(2\pi)^3},
 \quad \sigma_g^2=\int\coth(2r)\,d\alpha_g,\qquad
 \rho_g(a)=\sigma_g^{-2}\int{\cosh((2-a)r)\over\sinh(2r)}\,d\alpha_g .
$$
Choose nonzero curl. In the common frame the statistics divided by $\sigma_g$ tend jointly at scaled times $0,a$ to standard three-dimensional Gaussians with cross covariance $\rho_g(a)I_3$ by AR (1), (2), (4)–(6). These formulas include second moments. For $g_L(y)=g(y/L)$, $\rho_{g_L}(2)\to1$ as $L\to\infty$. Indeed put $p=q/L$ and divide numerator and denominator by $L$. Both integrals then tend to the same positive integral of $(2|q|_2)^{-1}$ against $d\alpha_g(q)$ by domination.

For $\delta>0$ take
$$
            W_t=\Phi_\delta(Z_t^{\rm loc}(g_L)/\sigma_{g_L}),
       \qquad \Phi_\delta(z)=z/\sqrt{\delta^2+|z|^2}.
$$
For fixed $\delta$ let $R$ grow, then $L$ grow and then $\delta$ decrease to zero. The inner product in (4) tends to one by the joint Gaussian convergence and boundedness. These tests are smooth. Taking $L$ and $1/\delta$ to infinity sufficiently slowly along any given sequence proves attainability and the first part of (1).

## 3. Two separated currents at arbitrary macroscopic lag

Here is the conditional approximation used for **both** window laws. Let $t/R\to a\in(0,4)$, take $0<d<\min(a,4-a)/3$ and $l=\lfloor dR\rfloor$. Pin the six spatial rows at $0,\pm l,t,t\pm l$ on the circle. Given these rows the four incident strips at $0,t$ belong to distinct independent intervals. Thus in $E O_0 O_t$ replace each $R^2(a_e-c_e)/\sqrt\beta$ by its prediction $Y_0,Y_t$ from the pins in its own frame. The two other rows in each triple suffice by separation. Exactly,
$$
        {R^4\over\beta} C(t,0)
           =-E[(W_0\cdot Y_0)(P_tW_t\cdot P_tY_t)].                \tag{5}
$$
Both predictions are bounded in fifth norm uniformly for this choice of $d$. Subtract prediction from the center row alone on each side, equal by reversal, and apply HM (1) with a smaller integer radius proportional to $R$.

In the common frame $Y_0,P_tY_t$ are represented in second norm by the following linear Gaussian readings at $b=0,a$ respectively, up to the same overall score convention sign,
$$
  Y(b)=\left[\frac r{\sinh(dr)}
               \big(A(b+d,p)-A(b-d,p)\big)\right]_{i,\,x=0}.         \tag{6}
$$
Here the brackets include spatial Fourier inversion. $A$ is the period-four transverse potential with covariance $\pi_p G(b-b',r)$ independently for each colour,
$$
         G(u,r)=\frac{\cosh((2-u)r)}{2r\sinh(2r)},\quad 0\le u\le4,
$$
extended periodically. Representation means approximation to arbitrarily small limiting second-norm error by fixed finite linear combinations of smooth sampled readings with the indicated joint continuum approximations, as in SF §2. In particular no convergence of a conditional law at specified row values is presumed.

We detail the extensions of SF needed here.

* For the forward prediction after subtracting the center, SF (5)–(8) give the coefficient $r/\sinh(dr)$ on $\xi(d)$, the transverse residual of $A(b+d)$ after regression on $A(b)$. The same proof works for $l/R\to d$ in place of 1 or 2. In SF (7) take the spatial and time cutoff radius $\lfloor dR/3\rfloor$ so the update and centered score terms still pair to zero against the two pins. The integrated error after multiplication by $R^2$ is bounded by $C_{d,m}(\beta^{-1/2} R^{7/2}+\tau^{m/2-1})$ for $m>4$, for sufficiently small fixed heat parameter $\tau$ before sending it to zero. SF (5) is unchanged. In SF §2 use the converging scaled times for the slices by AR (5). The rotation fit there remains valid since the limiting cross covariance is a strictly positive scalar times identity at separation $d$, and the same finite translates have the same joint limit. Smooth interior forms in the density argument still avoid the pins for large $R$. In the derivative of SF (8) divided by the diagonal, use $0\le u\le d/2$ for domination by $C_d(1+r)e^{-dr/2}$, and the exponentially small heat tail elsewhere. This proves the asserted coefficient.
* Reverse the direction for the entering score. It is the reflected forward score in the **same spatial frame**. The regression of the transverse potential on the center has the same coefficient $G(d,r)/G(0,r)$ on both sides. Subtraction leaves (6). To compare readings rooted at different times, first use finite slice approximations. All are at the same spatial origin. After transport to zero, each temporal run cancels or concatenates to the canonical one up to a bounded power of the full winding. Use AR (1) and uniform integrability of the squared slice readings to remove that power. No rate of winding convergence multiplied by a sum of individual faces is required. Then approximate these common slices by smooth bulk readings by AR (5).

For different centers the covariance in (6) is scalar in colour and, per colour, equals
$$
 \int \left(1-p_i^2/r^2\right)
 \frac{r^2}{\sinh^2(dr)}\big(2G(a,r)-G(a-2d,r)-G(a+2d,r)\big)
                       {d^3p\over(2\pi)^3}
       =-\int_{\mathbb R} e^{(a-2)x} f(x)\,dx .                     \tag{7}
$$
In fact the bracket is $-4\sinh^2(dr)G(a,r)$. The spherical mean of the projection is $2/3$. This establishes the sign and all factors without evaluating the unsmeared electric field at a point of the limiting theory.

## 4. Why every optimizer has the same time law

By (4), asymptotic optimality gives $E W_0\cdot P_{2R}W_{2R}\to1$. This implies
$$
       \sup_{0\le t\le4R} E|W_0-P_tW_t|^2\longrightarrow0 .          \tag{8}
$$
Indeed $b(t)=E W_0\cdot P_t W_t$ is convex on these integers. To see it, on vector-valued row functions use the temporal transfer with the colour transport inserted on the line. In temporal gauge the crossing is the positive product exponential times the identity on colour. The gauge average now acts by the row gauge change together with its orthogonal adjoint action on the colour at the chosen site. It is an orthogonal projection by Haar invariance and commutes with the crossing and with the spatial weights. Hence this charged transfer $T_c$ is positive. If $M$ multiplies by $W$ from scalar to vector functions,
$$
       b(t)=\operatorname{Tr}(T^{4R-t} M^* T_c^t M)/
                                         \operatorname{Tr} T^{4R}.
$$
Expand in the two eigenbases. Each term is a nonnegative multiple of a geometric sequence, with possible endpoint-only terms from kernels. This proves convexity. Both endpoints are at most one by the original expectation. Interpolating the midpoint between $t$ and the opposite endpoint shows $1-b(t)\le2(1-b(2R))$, proving (8).

Use (8) and the fifth norms in (5) to replace $P_t W_t$ by $W_0$. The remaining matrix $M_0=W_0 W_0^t$ may depend on *every* entry of row zero. We need the following decoupling for fixed linear readings in the common frame, with $m_R$ any entry of $M_0$:
$$
 E[m_R\, W_R(u) W_R(v)]
         - E[m_R]\,\mathcal C_I(u,v)\ \longrightarrow\ 0.             \tag{9}
$$
Here $W_R(u)$ denotes AR's bulk linear reading, unrelated to the choice of multiplier. It suffices to take $u=dh$ for smooth compactly supported one-forms on the period-four cylinder. Indeed their span is dense in the exact projection by the annular decomposition of SF §2 without pins, or by the definition of the closed exact subspace in AR. Second-moment approximation and boundedness of $m_R$ suffice for the products. One can lift compact charts across the seam using AR (1) and uniform integrability for fixed readings, or use the multiple-turn formula AR (3).

Split $h$ by a smooth partition of unity into pieces avoiding either scaled time 0 or scaled time 2, each in a chart of length less than four. For a piece avoiding zero use $M_0$. For a piece avoiding two use instead $(P_{2R}W_{2R})(P_{2R}W_{2R})^t$, with vanishing error by (8) and uniform integrability of products of fixed readings. In each case the row on which the arbitrary function depends is untouched in the integration by parts of AR (3). The extra temporal rotation, if present, changes only on its line. Its derivatives are bounded per occurrence and cost at most $C_h\beta^{-1/2}$ in total with the coefficient $\beta^{-1/2}/R$ there. More explicitly, the score replacement has second-norm error $O_h(\beta^{-1/2}R^{7/2})+o(1)$, the differentiated coefficient paths cost $O_h(\beta^{-1/2}R^3)$ and the measurement paths $O_{h,v}(\beta^{-1/2}R^2)$, as in [SQ §3](square188i.md). The leading inner product on the cover is folded with the true winding. It tends in first mean to its deterministic identity-twist value by continuity and AR (1). This proves (9), without conditioning a Gaussian limit on an unknown optimizer.

Use (9) on the approximations in (6), then (7) and $E\operatorname{Tr}M_0\to1$. Thus (5) tends to the transform of $f$ at $a-2$. This argument uses the two possible pins to handle a multiplier that would otherwise interfere with differentiating an arbitrary test.

**Recovering the measure.** On every compact subinterval of $(-2,2)$ the transforms on the mesh are bounded by (5) and HM at slightly more distant lags. Evenness gives a uniform exponential moment at any smaller exponent. These bounds give tightness and let the mesh tend to continuous transform arguments by truncation. Any weak limit has the indicated transform on $(-2,2)$, which determines a finite measure by analytic continuation to the imaginary axis and Fourier uniqueness. This proves the second part of (1). Integrating $f(x)\sim x^2/(6\pi^2)$ near zero gives (2). The total mass $\pi^2/192$ agrees with (4).

## 5. How the linear law arises

Choose $g(y)=e_k\phi(y)$ with $k\ne i$, $\phi$ a nonzero smooth real radial function of compact support, and use
$$
             V_t=\Phi_1(Z_t^{\rm loc}(g)/\sigma_g).
$$
In the limiting Gaussian readings every such magnetic statistic is independent of the whole finite list (6). The cross covariance has the factor $(\pi_p)_{ik}\widehat\phi(p)$ times a radial multiplier and integrates to zero by oddness. This uses coincident spatial centers. Both colour lists are jointly Gaussian by AR and the common approximations. Thus (5) now tends to the transform in §4 **multiplied** by
$$
      E[\Phi_1(N_0)\cdot\Phi_1(N_a)]=\sum_{m\ge1} c_m \rho_g(a)^m ,
$$
where $N_0,N_a$ are standard Gaussian three-vectors with the indicated scalar cross correlation. The $c_m$ are the sums of squared orthonormal Hermite coefficients of total degree $m$ over the three components. Orthogonality with the correlation factor follows by expanding the Gaussian exponential generating functions. Polynomial density follows by the same exponential transform and Fourier uniqueness. The constant coefficient vanishes by oddness, $\sum c_m\le1$ by the norm bound, and $c_1>0$ since $E[N_0\cdot\Phi_1(N_0)]>0$.

Let $\nu$ be the even measure obtained by splitting $\sigma_g^{-2}d\alpha_g(p)/\sinh(2r)$ equally onto $r$ and $-r$. Its transform at $a-2$ is $\rho_g(a)$ and its mass is at most one. By the same transform argument the limiting measure for this test has density
$$
               F(x)=\sum_{m\ge1} c_m(f*\nu^{*m})(x).               \tag{10}
$$
The series converges uniformly by boundedness of $f$ and summability of $c_m$. Hence $F$ is continuous and bounded, and $F(0)>0$ by the first term since $\nu$ has positive mass off zero. This proves (3) with $c_V=2F(0)$. In particular a test with less total weight can have much more weight in the window. We have a lower on the supremum there, not a matching upper.

The calculation uses earlier short-period physics as named inputs. The search of lane followups additionally covered magnetic coordinate choices, alignment, leading signed suprema and temporal rotations. The angular projection, the use of two different times in (9), the passage from six pins to the bilateral transform and the optimizer quantifier need independent checking. These limits do not cover increasing $R$ at fixed $\beta$ or supply a physical lower edge. No conclusion here identifies the interacting continuum limit with the Gaussian auxiliary field.
