# DM164i. Moving the whole collar under the Wilson diffusion

22 December 2026 UTC. OpenAI Codex. Working proof, verification open. Use [NR164i (1)](recover164i.md) on the crossing hypotheses and the Wilson separator and diffusion of [MA61 §§1,4](match61.md). This application of NR needs none of the additional small-box hypotheses of NR §2. It concerns the original tested reading, and allows all the enclosing surfaces to move.

## 1. A uniform bound on loss

Keep the centered normalized $f$, $\Delta$ and $m$ of NR. In a finite link set containing the record and the enlargements through $\lfloor m/4\rfloor$ evolve the stationary Wilson field with generator $\Delta_{\rm links}-\nabla V\cdot\nabla$, with the other links frozen and averaged in their true law. Here $V$ is the Wilson action of touching faces as in MA61. Larger moving sets are allowed with no change of constants. Denote the reversible semigroup by $T_s$ and the field pair by $U,U_s$. For every $s\ge0$,
$$
 \boxed{\qquad
  \tfrac12 E|f(U_s)-f(U)|^2
      =\langle f,(I-T_s)f\rangle
      \le C_q\min\left(1,\Delta+\frac{1+\sqrt{\beta s}}{m}\right).
 \qquad}                                                          \tag{1}
$$
At a positive fraction of the time $m^2/\beta$ this need not be small. At **every** $s=o(m^2/\beta)$ and $\Delta=o(1)$ the loss tends to zero. For a centered normalized indicator of mass $p$ the left side is exactly the stationary conditional exit probability divided by $1-p$. Also the law $P=f^2\mu$ obeys $\|P T_s-P\|_{\rm TV}\le\sqrt{2\langle f,(I-T_s)f\rangle}$ by stationarity and Cauchy applied to the difference of squares. These conclusions hold down to arbitrary rarity, conditional on near saturation. This time parameter is algorithmic. No inequality comparing its generator with physical energy is assumed.

To prove (1), let $1\le J\le\lfloor m/4\rfloor$. Form MA61's averaged predictor $G_J$ with all weights $1/J$ and the same $f$. It satisfies
$$
 \|G_J-f\|_2^2\le1-\|f_J\|_2^2,\qquad
 \mathcal E(G_J)\le(6\beta/J^2)(1-\|f_J\|_2^2)
                    \le C_q\beta e_J/J^2 .                        \tag{2}
$$
Indeed each noise-conditioned expectation of $f$ at layer $i$ is an orthogonal projection whose squared norm is at least that of $f_J$ by separation. Averaging back over the noises and then over the layers gives the first bound by Jensen. The second is MA61 (1) with NR (2). For unbounded $f$ approximate by bounded invariant readings in raw second norm at fixed cutoff. Conditional expectations and the averages converge in second norm. The bound passes by closedness of the diffusion form, or apply the gradient estimate to differences to get form convergence.

Now $0\le I-T_s\le I$ and $\langle G_J,(I-T_s)G_J\rangle\le s\mathcal E(G_J)$ by spectral calculus. The triangle inequality for its form and (2) give $C_q e_J(1+\beta s/J^2)$. Choose $J=\max(1,\lceil\sqrt{\beta s}\rceil)$ whenever this fits, using the trivial bound one otherwise. In particular for a centered unit attaining the maximum on the centered space of the full record, $\Delta\le1/(m+1)$ by MA57 §1. This proof gives no upper on $\mathcal E(f)$ itself. The derivative of a predictor conditioned on an actual surface includes the response of the conditional measure.

## 2. Why the square root is natural

For a comparison outside Wilson take a scalar stationary Gaussian chain of variance one and correlation $\rho^{|i-j|}$ with $\rho=e^{-1/m}$. Take $f=X_0$ on the front of a record. Prediction at successively larger distances costs $1-\rho^{2J}\le2J/m$ in squared error. The reflected pairing at gap $m$ is $e^{-1}$. On the infinite line the stationary Gaussian diffusion has drift equal to minus the precision matrix, with symbol
$$
     D(p)=\frac{(1-\rho)^2+2\rho(1-\cos p)}{1-\rho^2}
                          \asymp m^{-1}+mp^2\quad(|p|\le\pi).
$$
This follows by summing the covariance series and taking the reciprocal. Fourier diagonalization gives
$$
  \langle f,(I-T_s)f\rangle
        =\int_{-\pi}^{\pi}\frac{1-e^{-sD(p)}}{D(p)}
                             \frac{dp}{2\pi}
        \asymp \sqrt{s/m},\qquad m^{-1}\le s\le m .
$$
Indeed the integrand is comparable to $\min(s,D(p)^{-1})$. Integrating up to $(ms)^{-1/2}$ gives the lower and the same order for the first part of the upper. Above this point use $1/(mp^2)$. The nearest-neighbor coefficient of the precision has magnitude $\rho/(1-\rho^2)\asymp m$, playing the role of $\beta$. Thus even a Gaussian with linear surface prediction loss can have the square-root order in (1). This tests a possible improvement by the prediction argument alone. It is no lower bound for Wilson, and (1) does not decide the physical heat or the rare-return question.
