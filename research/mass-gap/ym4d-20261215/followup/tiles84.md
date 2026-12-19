# TL84. Spatial approximation of the opposite-pin force at every coupling

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof. Independent check outstanding. Compare [SC81](scores81.md) for the two-step divergence with a different exterior and [FL64](flow64.md) for the row flow.

## 1. Uniform estimate

Use the ordinary unrestricted four-dimensional isotropic SU(2) Wilson circle at fixed $0<\beta<\infty$, even spatial side $s\ge8$, $N=3s^3$ starting links and period $2B=4d$, $d\ge2$. Take probability Haar, exponent $\beta$ times the sum of plaquette half traces and the symmetric transfer $T$ with half spatial weights. Write $X=X_0$, $Y=X_d$, $Z=X_B$, $W=X_{3d}$ for spatial rows, and $D=\nabla_X/\sqrt\beta$ in fixed invariant frames. Put
$$
 m=D\log T^B(X,Z),\qquad m_y=D\log T^d(X,y),\qquad p=m_Y-m .
$$
The squared norm of $p$ per link in expectation is $j(0)/(2\beta)$. All constants below can depend on $\beta$.

Partition the spatial torus into rectangular tiles of side lengths in $[R,2R]$ for integer $4\le R\le s$, using one tile if $s<R$ (also allow $R>s$ in the estimates). Store the three positive links at a vertex with its tile, and do the same for outgoing temporal links. Delete the plaquettes involving links based in different tiles. Write $T_0$ for this product transfer and $\psi_0$ for its positive Perron function. Then
$$
 \boxed{\quad \frac1N E|m-b|^2\le C_\beta
 \begin{cases}
    (d/R)^{1/2} & b=D\log T_0^B(X,Z),\\
    (R^{-1}+d^{-1})^{1/2} & b=D\log\psi_0(X).
 \end{cases} \quad}                                                \tag{1}
$$
Each component of $b$ depends only on its own tile, including at most the same tile of $Z$. Choose the first for $d\le\sqrt R$, the second otherwise. This gives error $C_\beta R^{-1/4}$ uniformly over *both* unbounded sizes. The row used for this estimate is the **opposite** one. Replacing $B$ by $d$ without changing the circle length would invalidate the proof.

## 2. Relative entropy with the earlier row held fixed

Read the circle forward from time $-1$. Let $C$ consist of that row and the incident temporal links to $X$. In the actual marginal of $(C,X,Z)$ keep $(C,Z)$, and compare the conditional law of $X$ with one of these two references.

1. Draw the first step of a cut bridge of length $B+1$ from the earlier row to $Z$, conditioning also on its first temporal links.
2. Use the cut Perron transition from the earlier row, again conditioning on the first temporal links.

The average divergences in this direction are at most
$$
             C_\beta N d/R,\qquad C_\beta N(R^{-1}+d^{-1}),         \tag{2}
$$
respectively. It suffices to prove these bounds before conditioning on the temporal links, by the chain rule. In the first case compare the entire conditional bridge. The other arc cancels. There are at most $CN/R$ deleted terms per step by bounded incidence and face counting, zero if there is only one tile. The log ratio including normalization is bounded by twice the resulting oscillation bound. Project to one step.

For the second comparison let $\lambda,\lambda_0$ denote the two Perron values. The smooth, strictly positive symmetric kernels on the compact row spaces have simple positive tops. For example take the maximum Rayleigh quotient using compactness and absolute values. Strict positivity improves any sign-changing maximizer, and integration gives a strictly positive continuous representative. This also gives simplicity by orthogonality, domination of the absolute spectrum by the top, and factorization of the cut top. Comparing kernels on nonnegative tests gives $|\log(\lambda/\lambda_0)|\le C_\beta N/R$.

Let $U=T/\lambda$. At every integer $j\ge1$, $|\log U^j(x,z)|\le C_\beta N$ pointwise for the kernel of the power. Indeed the one-step kernel lies between $e^{-C_\beta N}$ and $e^{C_\beta N}$ by the action bounds and the constant test on the top. The ratio of maximum to minimum of a Perron function has the same type of bound by its eigen-equation. Integrating the kernel of any power against that function gives this function back, so each row integral has both bounds. Use one more step to pass to pointwise bounds. The same estimates hold for the cut kernels and $\psi_0$.

Compare the initial $d$ steps of the true $(B+1)$-bridge with $d$ cut Perron transitions. Include the temporal links. If $x'$ denotes the earlier row and $x''$ the last row of this segment, the log ratio is the sum of $d$ one-step log ratios of the **weights** in the respective Perron units, plus
$$
     \log U^{B+1-d}(x'',Z)-\log U^{B+1}(x',Z)
                            +\log\psi_0(x')-\log\psi_0(x'').
$$
It costs at most $C_\beta N(d/R+1)$. Each successive conditional KL term in expectation is at least the first. Indeed the reference transition is the same at every position. The true law there is the one-step conditional given its current row and a pin at remaining distance $h=B+1-i$, $0\le i<d$. By stationarity the price equals the common unconditioned transition divergence given the current row, plus $I(X_1;X_h\mid X_0)$ in the ordinary circle. The temporal links add no information once both incident rows are given. With the current row fixed the rest is an open chain, so this information increases as $h$ decreases. Divide by $d$ to prove (2).

## 3. Cancellation giving a square

Write $\ell_C$ for the uncut half spatial exponent at $X$ plus the temporal exponent toward $C$. Use $\ell_C^0$ for the cut version. Write $g(X)$ for $T_0^B(X,Z)$ or $\psi_0(X)$ as appropriate at fixed $Z$. In both references the conditional density on $X$ is proportional to $e^{\ell_C^0}g(X)$.

Under both trial and reference append an independent outgoing step $A$ from the cut bridge or cut Perron transition given $X,Z$. Its density in the variables of $A$ has $X$ dependence $e^{\ell_A^0}/g(X)$ times a factor independent of $X$. This costs no divergence. The extended reference conditional on $C,Z,A$ has log density $\ell_C^0+\ell_A^0$ up to a constant. Call the extended **actual** law $P$ and this extended reference $Q$.

Keep only starting links $I$ none of whose incident plaquettes were deleted. There are at most $CN/R$ others. On $I$ put $a=D_I\ell_A^0$, $c=D_I\ell_C^0=D_I\ell_C$ and use $\operatorname{div}_D=\operatorname{div}/\sqrt\beta$. The opposite arcs given $X,Z$ in the original circle are identically distributed. Thus under $P$
$$
 E(c\mid X,Z)=m_I,\qquad E(a\mid X,Z)=b_I,\qquad
                       D_I\log P(X\mid Z)=2m_I .
$$
The conditional log derivatives of $A,C$ are $a-b_I,c-m_I$ respectively. Differentiate their conditional means, then integrate by parts in $X$. For $L(v)=\operatorname{div}_D v+|v|^2$ this gives
$$
 E_P L(a)=E_P(|b_I|^2-2b_I\cdot m_I),\qquad
 E_P L(c)=-E_P|m_I|^2,\qquad E_P[L(a)-L(c)]=E_P|b_I-m_I|^2.
$$
In particular it is important that $C$ is still the original step in this last expectation.

Flow $X_I$ by $(a-c)/\sqrt\beta$ for duration $u\in[0,1]$ at fixed other variables. The change $H$ of the reference log density plus the log Haar Jacobian has $E_Q e^H=1$ by substitution. Its derivative along the flow is $L(a)-L(c)$ since the cross terms cancel. The derivative of that last quantity has absolute value at most $C_\beta N$. Each score component and its first two derivatives are bounded at fixed coupling, each uses only boundedly many incident variables, and each component of the velocity is bounded. Thus
$$
 u E_P|b_I-m_I|^2\le D_{\rm KL}(P\Vert Q)+C_\beta N u^2 .
$$
Use $u$ equal to the square root of the corresponding cost per link in (2), capped at one, and the deterministic component bounds for larger costs and the omitted links. Zero cost on $I$ is handled by $u\downarrow0$. This proves (1).

## 4. The labelled calculation

For a label at $Y$ the starting log gradient given $Y,Z$ is $m_Y+m$. Retaining the **same** incoming step with conditional mean $m$, the difference calculation against a trial mean $b_Y$ now gives
$$
                     E[(b_Y-m)\cdot(b_Y-m_Y)]
$$
on the retained links. This may vanish when $b_Y=m$ irrespective of the size of $p$. Even a perfect estimate of this cross term does not prove the clean tail bound for $p$.
