# BX88. Opposite-pin approximation with a size budget

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof from 7e1008a270, independent verification open. This finite argument uses no infinite-volume input.

Use the [OP86](opposite86.md) Wilson circle, arbitrary fixed $\beta>0$, even side $s\ge8$, period $4d$, $N=3s^3$. Use unscaled unit-sphere frames as in [TZ88](tangent88.md). Write $a,c$ for the vectors of half forces at $X$, from the two open arcs $A,C$ running to $Z$, and $m=E[a\mid X,Z]$. Write $D$ for ordinary frame derivatives in $X$ alone, and $\|w\|^2=N^{-1}E|w|^2$, with Frobenius squares for matrices. Products inside this Hilbert norm are denoted by $(\cdot,\cdot)$.

For every $0<\epsilon\le1/2$ and $d\ge 4\epsilon^{-2}$ there are smooth vectors $g(X,A),v(X)$ with
$$
 E[g\mid X,Z]=m,\qquad
 \|g-m\|^2+\|v-m\|^2\le C_\beta\epsilon,\qquad
 \|Dg\|^2+\|Dv\|^2\le C_\beta,                                    \tag{1}
$$
$$
 0\preceq \Gamma:=\operatorname{Cov}(g,a\mid X,Z)
      \preceq \Sigma:=\operatorname{Cov}(a\mid X,Z).              \tag{2}
$$
For fixed $\beta$ each output component and its first three derivatives in individual starting coordinates are bounded by $C_\beta$. Each output uses starting links at distance at most $C\epsilon^{-4}$, and $g$ uses the forward arc only up to depth $\lceil\epsilon^{-2}\rceil$. The functions may depend on the geometry. Only the inputs named above are read when evaluating them. The constants do not depend on $s$.

## 1. The hidden approximation

Tile the spatial torus with side lengths in $[R,2R]$, $R=\lceil\epsilon^{-4}\rceil$, using a single tile for $s<R$. Let $k=\lceil\epsilon^{-2}\rceil$. In $A$ reveal the arc from row $k$ onwards, including that row. Through the preceding layers reveal all arc links based in a two-base inner rim of the tile walls. Use no rim for a single tile. Call the record $G$. All plane links of $X,Z$ are already supplied.

Apply [GP88 §1](gaussian88.md) to $f=a$ on the **entire** row with $(X,Z)$ as the clean pins. Its double centering proof applies verbatim by the two iid arcs. For the information hypothesis use $P$ for the whole first step in $A$, including its temporal links, and $X_i$ for the whole plane at time $i$. By [FL64 §1](flow64.md),
$$
                 I(P;X_k\mid X,Z)\le C_\beta N/(k-1).             \tag{3}
$$
Indeed set $q_i=I(X_1;X_i\mid X)$, $I_i=I(X;X_i)$. The left side is $q_k-q_{2d}$ by the open chain given $X$. For $2\le i\le k$, $I_{i-1}-I_i=q_i-q_{4d-i+1}\ge q_k-q_{2d}$ by reflection and monotonicity. Sum and use $I_1\le C_\beta N$. The rest beyond $X_k$ costs no more by screening.

At precision $4\epsilon$, the signal observations on the $O(N/R)$ starting links within four bases of walls cost at most $C_\beta N\epsilon/R$ by their Gaussian shift, even after the others. The remaining signals use no revealed first-step rim variables. After the cost (3) of the terminal observation, the added rim information about those interior signals is at most $C_\beta kN/R$. Indeed conditional on the pins and terminal and later links, use data processing to the **interior** first-step variables involved and bound the information by the expected divergence of the rim to Haar conditional even on all its complement. The bound per rim link is uniform by the Gibbs rule. These costs total $O_\beta(N\epsilon^2)$, so GP88 (2) holds. Counting mutual information between the entire first step and the entire rim could give infinite cost from shared continuous coordinates.

Choose the pair of precisions in GP88 (4). Average the posterior prediction of $a$ over its two Gaussian noises at the actual signals as in GP88 §3. This gives $g$ with (1) by that proof. Conditional on $X,Z,G$ the hidden blocks are independent. Each remaining measurement uses at most one block and a bounded neighborhood in the observed variables. Hence the posterior and the averaged function are local as stated. No factor involving $Z$ enters the block integrations. Finally, conditional on the pins,
$$
 \operatorname{Cov}(g,a\mid X,Z)
      =\operatorname{Cov}\big(E[a\mid X,Z,G,Y_u,W_v]\mid X,Z\big)
$$
by conditioning in both orders, with the two auxiliary observations of GP88. This gives both inequalities of (2).

For the component derivative bounds, use the original Gaussian integrals before averaging. The first three derivatives of the log of the unnormalized weight at fixed observation in any given starting directions involve only boundedly many incident terms, with size bounded by $C_\beta$ times one plus the sum of absolute values of boundedly many observation coordinates. This also holds for a derivative acting on the generated observation argument. More explicitly write the likelihood using the squared differences of the generated and candidate signals plus the Gaussian noise. A starting derivative of either signal has bounded incidence. The pure noise square has zero derivative. After at most three quotient rules the bounds on a posterior component are polynomials of bounded degree in boundedly many standard normal coordinates, independent of the block size. Integration proves the claimed bounds. We need no derivatives in the remote variables.

## 2. A local prediction from the displayed starting row alone

Let $U$ be $X$ after independent heat of duration $w\le1$. We first show
$$
 N^{-1} E|m-b(U)|^2\le C_\beta\big(w+\sqrt{R^{-1}+d^{-1}}\big)      \tag{4}
$$
where $b=D\log\psi_0$ is the concatenation of tile predictions from the positive Perron function of [TL84](tiles84.md), with no division by $\sqrt\beta$. In particular $b$ reads neither $Z$ nor its display. The derivative of a product log is understood as the concatenation over the tiles.

Keep the incoming step $C_1$ and $Z$. As in TL84 §2 compare their true joint law with $X$ to the law with the same marginal on $C_1,Z$ and starting density proportional to $e^{\ell_C^0(X)}\psi_0(X)$. Here $\ell_C^0$ is the incoming temporal log plus half the spatial exponent at $X$ with crossing plaquettes deleted. TL84 (2), second case, gives divergence at most $C_\beta N(R^{-1}+d^{-1})$. Extend **both** laws by the outgoing cut Perron transition given $X$. This preserves divergence and makes the comparison log dependence on $X$ exactly $\ell_C^0+\ell_A^0$. Heat $X$ in the extended true law while leaving the comparison fixed. As in TZ88 (4) its divergence derivative is bounded above by the mean of the comparison Laplacian ratio $S$. To bound this at time zero use the conditional exponential moment $\log E_{\rm comp} e^{\lambda S}\le C_\beta N\lambda^2$ from coloring, as in GP88 (5) before centering. The entropy inequality gives $|E_{\rm true}S|\le C_\beta N\sqrt{R^{-1}+d^{-1}}$. The change in this expectation up to $w$ is bounded by $C_\beta N w$ by locality. Integrate, forget the added step and reattach a new cut step at **$U$**. The divergence against the original comparison with its own step is at most
$$
                  C_\beta N(R^{-1}+d^{-1}+w^2).
$$

Use the flow of TL84 §3 at this new point on the links $I$ incident to no deleted plaquette. Its velocity is the outgoing cut score minus the incoming one, with both restricted to $I$. Write $a^0,c$ for these two scores and $L(r)=\operatorname{div}_I r+|r|^2$. On $I$ the incoming score is uncut. The first derivative of the log comparison change plus log Jacobian is $L(a^0)-L(c)$ and the second derivative costs at most $C_\beta N$ by locality. The entropy inequality at both signs and optimization bound the absolute mean difference by $C_\beta N(w+\sqrt{R^{-1}+d^{-1}})$.

For the newly drawn step, conditional averaging gives $L(b_I)$ because $D_I b_I$ includes the conditional covariance of the outgoing score. The marginal score of $U$ given $Z$ is $2E[m\mid U,Z]$ by heat commutation. Hence the mean of $L(a^0)$ is $E[|b_I(U)|^2-2 b_I(U)\cdot m_I(X,Z)]$. The mean of $L(c)$ at the original $X$ is $-E|m_I|^2$ by integration by parts with the other actual arc. Its change to $U$ is $O_\beta(Nw)$ by the bounded local Laplacian of this sum. This yields (4) on $I$. Both scores are componentwise bounded, so adding the omitted links costs $O_\beta(R^{-1})$. This proves (4).

## 3. Smooth the tile predictors

For each tile $T$ let $v_{w,T}=E[a_T\mid U_T]$ and concatenate these. They also predict $m_T$. By (4), for $0\le w\le\epsilon$ their combined squared prediction error for $m$ divided by $N$ is at most $C_\beta\epsilon$. The heat derivative of the summed squared prediction norms is
$$
           -2\sum_T E\|D v_{w,T}(U_T)\|_{\rm HS}^2 .
$$
Indeed the numerator density of each component and its denominator solve the same heat equation on that tile. Differentiate the integral of the squared numerator divided by the denominator and integrate by parts. The total decrease up to $\epsilon$ is at most $C_\beta N\epsilon$ by the error bound. Choose one common $w\in[\epsilon/2,\epsilon]$ at which the derivative square sum is at most $C'_\beta N$.

Finally put $v_T(X)=E[v_{w,T}(U_T)\mid X]$ at this time. Jensen and commutation of frame derivatives with heat give (1). Its first three individual derivatives have uniform component bounds. Indeed before convolution, any prescribed derivative up to order three of either the force-weighted or the ordinary marginal density is bounded by a constant times the ordinary density, by differentiating the original local Gibbs factors. Commute the derivatives with heat and use the quotient rule and the final averaging. This completes the construction.
