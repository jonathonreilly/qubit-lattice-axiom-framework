# LC224. What three lower bounds miss on a gapped ladder

27 December 2026 UTC. Same-family working argument. These finite sign models test the scalar prediction in [SP223](scalar223.md) with ordinary Gaussian crossings. They are outside Wilson SU(2). They show why even a sharp universal one-link coefficient can lose the physical rate.

## Passing to a single mode

Take independent copies of a fixed finite row, with symmetric transfer proportional to $B(x)e^{\beta x\cdot y} B(y)$ on signs, positive weights and true Perron division. Use the stationary process. Equivalently take both lengths to infinity at fixed cutoff and lag, since copies are independent and the finite transfer has a simple Perron root. Use the same full prefix, a fixed scalar pilot strength $0<s\le1$ and late unprocessed row. Other copies in the prefix do not affect a prediction. All the estimates below hold with either order in a two-sign copy.

Suppose the largest centered ratio $\lambda$ is positive and simple with centered real eigenfunction $f$. For the scalar prediction with baseline subtracted, the coefficient at lag $v$ is
$$
 M_v-m_0=\lambda^{v-1} c(C') f(Z_v)+o(\lambda^{v-1}),\qquad
 c(C')=\operatorname{Cov}(L,f(X_2)\mid C')/E f^2 .
$$
Indeed expand the transition density from $X_2$ relative to stationarity as in [FP223 §1](fraction223.md). The finite-state remainder is uniform, and averaging the density given the pilot context gives a denominator uniformly tending to one. The two terminal rows converge jointly with the context to a stationary pair independent of the context. The same expansion holds after conditional projection of the prediction onto any of the mixed records or the new Gaussian display used below. All such records come from the terminal pair by a fixed kernel, so the same uniform relative density error bounds the conditional integrals by taking ratios.

The average $E c^2$ over active indices and contexts is positive. Otherwise the posterior prediction of $f(X_2)$ given each prefix and the active display has derivative zero in that display, by differentiating the finite sum. The conditional prediction is then constant. Comparing the distinct exponentials in the numerator and denominator gives the same constancy at strength $\beta$. All full prefix increments vanish. But the full display separates $X_1,X_2$ given $X_0$ by Gaussian cancellation. Projecting the prediction with the full display down to $X_0,X_1$ would give both $\lambda^2 f(X_0)$ and $\lambda f(X_1)$, impossible by their squared norms.

It therefore suffices to calculate one-step losses on the stationary pair $(Y,W)$ for $a=f(Y)$ and $b=\lambda f(W)$. Write $D=E(a-b)^2=(1-\lambda^2)E f^2$. For either exact mixed or noise expression $U$ below, its sum over $h$ steps divided by the surviving pilot variance at wait $u$ tends, for $u\to\infty$ at fixed cutoff and $h$, to
$$
                     (1-\lambda^{2h})\,U/D .                         \tag{1}
$$
An upper bound using a predictor built from the terminal pair, as for the color loss below, gives the corresponding upper limit bound. The factor $E c^2$ cancels. The true fraction is $1-\lambda^{2h}$.

For the fresh crossing $G=\sqrt\beta(Y+W)+N$, set $\ell=E[a\mid G]$. The noise term is $U_N=4 E\operatorname{Var}_N(\ell)$, with the pair fixed inside the variance. The exact loss satisfies
$$
 D=U_N+4 E\left|E_N\ell-(a+b)/2\right|^2
$$
by expanding the square and using $E[a\ell]=E[\ell^2]$, $E[b\ell]=E[ab]=E[b^2]$. Given $G$ the rows are independent with identical probabilities proportional to $\Omega(x)B(x)e^{\sqrt\beta x\cdot G}$ for positive unit Perron vector $\Omega$.

## Two-sign ladder

Set $q=e^{-2\beta}$, $B=1$ on aligned signs, $B=e^{-H/2}$ on mixed signs. Scale the transfer by $e^{-2\beta}$. In the orthonormal even basis of the two types the matrix is
$$
 \begin{pmatrix}
 1+q^2&2q e^{-H/2}\\
 2q e^{-H/2}&(1+q^2)e^{-H}
 \end{pmatrix}.
$$
Let $\rho$ be its top eigenvalue and $r=2q e^{-H/2}/(\rho-(1+q^2)e^{-H})$ the mixed to aligned Perron amplitude ratio. Write $A=1/(1+r^2)$, $B_*=1-A$ for the stationary type probabilities. The odd functions $(x_1\pm x_2)/2$ have ratios $\lambda=(1-q^2)/\rho$, $\mu=e^{-H}\lambda$ respectively. Use $f=(x_1+x_2)/2$, so $E f^2=A$. In both regimes below the other two centered ratios lie strictly below $\lambda$ for large $\beta$, by the displayed matrix. In particular its smaller eigenvalue is at most $(1+q^2)e^{-H}$.

For the mixed crossing in order $1,2$, let $S$ be the sum of the two conditional variances before multiplying by $\operatorname{sech}^2\beta$. Then
$$
 t=E[Y_2 W_1]=\lambda A-\mu B_*,
 \qquad S=AB_*+A^2(1-\lambda t)^2/(1-t^2).                       \tag{2}
$$
Indeed the first term is $E\operatorname{Var}(f\mid Y_2)$. For the second, regress $f$ on the binary $Y_2$ given $W_1$. The conditional product mean is $A$ by sign symmetry, and the two conditional means are $\lambda A W_1$ and $t W_1$. Exchanging sites gives the same result. Interleaving independent copies changes nothing.

**Equal bonds.** Take $H=2\beta$, giving spatial coupling $\beta$. Then $r\sim 2e^{-3\beta}$, $1-\lambda\sim 2e^{-4\beta}$ and $S\sim D\sim 4e^{-4\beta}$. With $m=e^{4\beta}$ and $h=\lceil Tm\rceil$, (1) for the true loss tends to $1-e^{-4T}$, yet $\operatorname{sech}^2\beta\, S/D\to0$. The middle color bound in [GP223 (7)](pilot223.md) also loses the entire fraction. Each color leaves the opposite sign $Y_j$ on a rung, and $E|f(Y)-Y_j|^2=B_*=O(e^{-6\beta})$. The noise fraction here tends to one. Opposite aligned rows have total probability $A q^2/\rho\sim e^{-4\beta}$. On these pairs $G=N$ and $\ell$ tends almost surely to $\operatorname{sign}(N_1+N_2)$ by the displayed posterior law. Bounded convergence gives the lower and $U_N\le D$ gives the upper.

**Weaker rung.** Set $H=e^{-\beta}$. Now $r\sim 2e^{-\beta}$, $1-\lambda\sim4 e^{-3\beta}$ and $S\sim8e^{-2\beta}$ while $D\sim8e^{-3\beta}$. For $m=e^{3\beta}$ the true loss fraction tends to $1-e^{-8T}$, again with $\operatorname{sech}^2\beta\, S/D\to0$. This time $U_N/D\to0$ as well. Write $p,t',z$ for the posterior probabilities of $++$, $--$ and either mixed state. With $\ell=p-t'$ and $d=\operatorname{sign}(f(Y)+f(W))$ (zero at zero), independence given $G$ gives
$$
 E[(\ell-d)^2\mid G]=2 z^2(1-z)+(2+8z)pt'.
$$
Indeed $E[d\mid G]=\ell(1+z)$ and $E[d^2\mid G]=1-z^2-2pt'$. The left side averaged bounds $U_N/4$ from above. Here $Ept'=A q^2/(2\rho)$, and $E z^2(1-z)$ is the probability of a mixed first row and aligned second row, $O(e^{-3\beta})$, times the conditional mean of $z$ there. By symmetry consider the pair $++,+-$. Then $G=(2\sqrt\beta,0)+N$ and
$$
 z\le\min\{1,r e^{-H/2}(e^{-2\sqrt\beta N_2}
                         +e^{-4\beta-2\sqrt\beta N_1})\}.
$$
Take quarter powers and integrate. The mean is at most $2(r e^{-H/2})^{1/4}e^{\beta/8}=O(e^{-\beta/8})$, proving the claim. Both tunings retain the full limiting fair sign. Products of distinct limiting signs form an orthonormal basis on the completion of finite cylinders, with energies twice the number of signs in the first case and four times that number in the second. The vacuum is simple.

## A rare sign

For a shorter noise obstruction take the scaled transfer $\bigl(\begin{smallmatrix}e^h&q\\q&e^{-h}\end{smallmatrix}\bigr)$, $h=1/m$, $\beta=\log m$. Then $1-\lambda\sim 2/m$ and $w=e^{-h}\Omega_-/\Omega_+\sim 1/(2m)$ by diagonalization. For $p=\Pr(Y=-\mid G)=(1+w^{-1}e^{2\sqrt\beta G})^{-1}$ and the centered negative indicator, $D=(1+\lambda)J$, $J=\Pr(+,-)=E p(1-p)$. Thus
$$
 U_N/4\le E(p-\mathbf1_{\{Y=W=-\}})^2
       =2E p^2(1-p)=2J E p(N)
       \le 2J w^{1/4} e^{\beta/8}.
$$
This ratio vanishes even though the rescaled decay rate tends to two. The rare sign loses its unnormalized variance, which the weaker-rung example avoids.

**Decision.** Keep the actual mixed loss or the complete Gaussian square. Neither all orderings with the uniform single-link coefficient nor the Gaussian noise variance alone supplies a necessary physical fraction in these families. No Wilson physical upper follows. [Finite algebra checks](controls224.py).
