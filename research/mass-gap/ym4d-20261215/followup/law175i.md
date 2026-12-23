# GL175i. Gaussian law for the actual loop readings across the square-root scale

23 December 2026 UTC. OpenAI Codex. Working proof on [MX175i](mixed175i.md) and [UC175i](ceiling175i.md), including their imports. No independent or formal verification. Compare [LS160i](signal160i.md) for different observables below the square-root scale.

## 1. Joint law

Use any thermodynamic limits of ordinary periodic even four-cubes at fixed coupling first, then $m\to\infty$, $m=O(\beta^{1/2+\sigma})$ for fixed $0<\sigma<1/288$. For the exact $Q$ of [SP174i (1)](space174i.md) take any finite list of placements and signed coordinate copies with $J_a/m\to b_a\in(0,\infty)$, $J_a$ dyadic. Use UC §2's common color convention. Define a four-current $J^{(a)}$ by putting the spatial current of UC §1 on its observation hyperplane, with the delta measure in the normal direction, translating and applying the indicated signed permutation. The superscript distinguishes currents from lattice lengths. Each current is divergence free in four dimensions and has only two nonzero coordinate slots.

The limiting vectors $Q_a$ are jointly centered Gaussian, with
$$
 E Q_a^\alpha Q_c^\eta
     =\delta_{\alpha\eta}\,C_{ac},\qquad
 C_{ac}=\int_{\mathbb R^4}
          \frac{\overline{\widehat J^{(a)}(k)}\cdot\widehat J^{(c)}(k)}
               {|k|^2}\,\frac{d^4k}{(2\pi)^4}.                              \tag{1}
$$
In particular **bounded continuous invariant functions** of a list at one common root are actual gauge-invariant Wilson readings with the indicated limiting expectations. Products over lists with separate roots work as well. Each list uses only a bounded physical box including its connecting paths. In (1) there is no gauge fixing in the probability law. The Gaussian law is a conclusion for these currents. It is not a comparison in total variation for the underlying configurations.

## 2. Equality in integration by parts

Use a scalar $X=Q_a^\alpha$. Rotate coordinate labels so its plane is a time slice. Variation profiles $A=h\,dx_i+k'\,dx_j$ occupy its two nonzero slots. For every other scalar $Y=Q_c^\eta$ on the list, with the chosen root color $\alpha$ of MX, the directional derivative satisfies
$$
                D_A Y_m\longrightarrow
                 \delta_{\alpha\eta}\langle J^{(c)},A\rangle
                         \quad\text{in first norm}.                         \tag{2}
$$
Here the scalar at cutoff is read at the same remote vertex as the motion. To see this, differentiate each word including transports to that vertex. The $O(m)$ factors, velocity $\epsilon/m$ and final division by $\epsilon$ give bounded total coefficient. Therefore the uniform second-norm velocity errors of MX contribute $o(1)$ even before summing signed terms. For the leading insertions all transports to a particular base agree in second norm up to $o(1)$, by UC §2 and dyadic sorting. The holonomy of each square differs from one by $o(1)$ in second norm. Connector terms retain this small imaginary factor. The square terms have the oriented signs of the line integral, including the minus sign at an inverted link. The remaining sums with weight $1/m$ converge by ordinary Riemann integration. This argument also applies to a comparison route of any fixed physical length made of boundedly many coordinate runs. In particular the root may depend on a **fixed** auxiliary choice in MX §4. The joint moments and smooth bounded tests of the original scalars have the same limit in all these choices by UC §2. No differentiation of an asymptotic equivalence of observables is required.

Define $A_* =(-\Delta)^{-1} J^{(a)}$ using the whole four-dimensional Laplacian. Its two occupied slots suffice. It has finite gradient norm, since integration in the normal frequency gives
$$
 \|\nabla A_*\|_2^2=\|dA_*\|_2^2=\langle J^{(a)},A_*\rangle
                         =C_{aa}=V_j .                                    \tag{3}
$$
Use Plancherel and transversality. The integral is finite by the bounded compact spatial current and local integrability of $1/|p|$ in three dimensions. Similarly $\langle J^{(c)},A_*\rangle=C_{ca}$ by the gradient-dual pairing. Real smooth compactly supported two-slot profiles $A_n$ approximate $A_*$ in gradient norm, for example by smooth frequency truncation away from zero followed by spatial cutoff of Schwartz approximations. We need no divergence constraint on the approximants.

At finite cutoff $E s(A_n)X_m=E D_{A_n}X_m$ by the Haar integration by parts of MX. Expand the mean square of $s(A_n)-X_m$. In any subsequential law, use MX (1) and (2) above in the order of limits of MX §4, with $n$ fixed. Uniform integrability of the readings follows from SP (2). The resulting mean square is
$$
       \|d A_n\|_2^2 - 2\langle J^{(a)},A_n\rangle+E X^2 .                    \tag{4}
$$
One may first extract the joint readings, then make every further extraction for the score. All estimates in (2) above are used for each member of a finite average before increasing the averaging domain. By nonnegativity and (3), $E X^2\ge V_j$. UC (1) gives the opposite inequality. Thus (4) tends to **zero**. Equality also forces the time-zero spectral measure of this scalar onto $E=|p|$, by UC (5) and the absence of a zero atom.

Take a bounded smooth function $F$ of the list of scalars, with bounded continuous first derivatives. Apply the same integration by parts to $F$ and replace $s(A_n)$ on the left by $X_m$, at cost at most $\|F\|_\infty$ times the square root in (4) after passage to the limits. On the right use (2) above and send $n\to\infty$. We get
$$
               E X F=\sum_c C_{ac}\,E\partial_{c,\alpha}F .                \tag{5}
$$
The argument applies to each scalar separately. No simultaneous choice of optimal scores for all the colors or planes is needed. Applying (5) to exponentials gives the characteristic function along every line by the scalar differential equation $\varphi'(u)=-u\,\operatorname{Var}(v\cdot Q)\varphi(u)$ for the direction $v$, with variance from (1) by (5) or differentiation at zero. This proves (1), including singular lists, for every subsequential law. Hence convergence holds along the given length ratios. All fixed moments converge as well.

## 3. One fixed bounded gauge-invariant detector

Fix any one $b$ and one spatial orientation and center. For each $a>0$ take $F=\exp(-a|Q|^2)$, using the same loop average at all times and its own root at each time. Use $V=V_j$. The single-color covariance at time difference $t$ and zero spatial shift is
$$
    c(t)=\int \frac{|\widehat j(p)|^2}{2|p|}\,e^{-|p|\,|t|}
                                 \frac{d^3p}{(2\pi)^3}
         \sim \frac{4b^6}{\pi^2}|t|^{-6}.                                  \tag{6}
$$
Indeed the square contributes $b^4(p_1^2+p_3^2)$ to leading squared order, the difference $b^2p_2^2$, and the averaging factors tend to one. For the limit after $p=q/|t|$ use the global bound $|\widehat j(p)|\le C_b |p|^2$ from cancellation. The angular average of $q_2^2(q_1^2+q_3^2)$ is $2|q|^4/15$, and the radial integral is $5!$. By the two-variable Gaussian integral in each of three colors, with $d=1+2aV$,
$$
 \boxed{\quad
 E F(0)F(t)-(E F)^2=(d^2-4a^2 c(t)^2)^{-3/2}-d^{-3}
          \sim \frac{96 a^2 b^{12}}{\pi^4 d^5}\,|t|^{-12} .\quad}            \tag{7}
$$
This is a physical large-time limit **after** taking the continuum law. No coefficient depends on a growing detector support. A buffer of fixed duration on each side adds a fixed amount to $t$. The test excludes exponential decay for this fixed bounded observable at every one of these tunings.

Even the original pair of [PH174i §1](phase174i.md) at **one** fixed scale suffices. For a nonconstant bounded radial function of a three-dimensional normal vector, center it, divide the inputs by $\sqrt V$ to use standard-normal coordinates and expand in orthonormal Hermite polynomials. The covariance is $\sum_{n\ge2}w_n (c(t)/V)^n$, where $w_n\ge0$ is the sum of squared coefficients at total degree $n$, odd weights vanish and some even weight is positive. This follows by multiplying the Gaussian exponential generating functions for the two vectors. Thus the first occupied degree gives a nonzero inverse power. Both radial functions in PH are nonconstant since $V>0$. Their exact first occupied degree is unnecessary.

## 4. Phases of this law

The joint raw Gaussian system is mixing under time translations. Each cross covariance goes to zero because the integrand of (1) is integrable by Cauchy, so the Fourier transform vanishes at infinity. The Gaussian characteristic functions factor in the limit, and finite linear combinations of their exponentials are dense in raw second norm by Fourier uniqueness on finite lists and cylinder approximation. This also proves mixing on the generated invariant subalgebras. In particular time disintegration of the PH reading system leaves one law, and the time-reflected vacuum on this system is simple by raw Cesàro convergence and contraction of the reflected norm. In any stationary extension, the conditional law of these readings given the time-invariant field is the same almost surely, by applying the same averages to the factor. This last statement fixes the factor only. It proves no simplicity assertion about the extension.

Neither the positive matching estimate in the lane contract nor identification of this factor with the full Wilson limit is supplied by these results. A longer running with $m$ exponentially large in $\beta$ is outside every estimate here.
