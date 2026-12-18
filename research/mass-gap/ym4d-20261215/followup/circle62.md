# CI62. Remove the geometric tilt by observing four rows

18 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-lead62. Working argument extending [FR62](force62.md). Same Wilson action, sides, even periods, normalized full transfer, noise and hypotheses. No independent or formal verification or empirical input.

The observations can be made on **one ordinary doubled Wilson circle**. This eliminates the square-root rejection in FR62 §4. The price is a comparison of posteriors with different physical periods.

## 1. A change of interpolation

Write $K=T^{B/2}$ and use rows $x_0,x_1,x_2,x_3$ in that order with $K_{ij}=K(x_i,x_j)$. Write $Z_j=\operatorname{Tr}T^j$. Two probability densities are
$$
 U_0=K_{01}K_{12}K_{23}K_{30}/Z_{2B},\qquad
 P_0=K_{01}^2 K_{23}^2/Z_B^2.
$$
The second uses two independent ordinary circles of period $B$. In the first, all four adjacent pairs have the same distribution by cyclicity. Hence
$$
 L(0)=D_{\rm KL}(U_0\Vert P_0)=2\log Z_B-\log Z_{2B}=D_B .
$$
This uses the cancellation of the four expected log kernels. Reversing relative entropy would lose it.

Apply independent unit-sphere heat of time $t$ to **all four** rows in both laws, obtaining $U_t,P_t$, and let $L(t)=D_{\rm KL}(U_t\Vert P_t)$. For a uniform spatial link $e$ in row zero, let $b_2$ be the posterior mean of its original six-plaquette force given all four displays under the doubled law. Let $b_1$ use just displays zero and one on a single period-$B$ circle. Define
$$
 j(t)=E_{U_t,e}|b_2-b_1|^2,\qquad
 \boxed{\quad -L'(t)=4N j(t),\quad D_B=4N\int_0^\infty j(t)\,dt.\quad}     \tag{1}
$$
Indeed these are the two row-zero scores by Haar change of variables as in FR62. Differentiate the relative entropy. The two terms are the integrals of $(\Delta U_t)\log(U_t/P_t)$ and $-(U_t/P_t)\Delta P_t$. Integration by parts gives minus the $U_t$ mean of the full squared score difference. Reflection exchanging rows zero and one while exchanging two and three, and rotation by two rows, act transitively and preserve both laws. Both densities approach one uniformly on each fixed finite lattice. This proves (1), including the factor four. The noisy $U_t$ need not be a geometric mean at positive time.

## 2. Bounds with the changed posterior

For $\beta\ge2$ one has
$$
 j(t)\le C\beta(1+\log\beta),\qquad
 j(t)\le C e^{-24t}(\beta^{-2}+e^{-cs})\quad(t\ge t_0).             \tag{2}
$$
For the first bound use $|L_e|^2\le12\beta^2\sum_{p\ni e} H_p$ by Cauchy and $1-x^2\le2(1-x)$ for the half trace. Summing over the selected row counts a face at most four times. Thus under either ordinary circle
$$
 \log E\exp\bigg(\sum_{e\text{ in row zero}}|L_e|^2/(576\beta)\bigg)\le CN
$$
by the subset bound in FR62 §2. The doubled posterior averaged over its own displays gives the ordinary doubled law. Completing instead by the $P_t$ posterior at $U_t$ displays costs exactly $L(t)$ in relative entropy against the shorter independent circles with displays, by the chain rule. Thus Jensen and entropy duality give $j(t)\le C\beta(1+L(t)/N)$. By (1) and the integral of FR62 (2)–(3), $L(t)\le D_B\le CN(1+\log\beta)$.

For the second bound, independent vertex gauge symmetry of row zero holds even with the other three rows displayed. Apply FR62 (4) to both posterior mixtures, subtracting the same flat orbit score. Weighted Cauchy and the bounded sum of the exponential distance weights cost a constant. The exponential moment of the sum of squared spatial actions on that row in FR62 §2 applies to each ordinary period. The same posterior entropy comparison therefore gives
$$
 j(t)\le Ce^{-24t}(\beta^{-2}+e^{-cs}+L(t)/N).
$$
Integrate from $t$ to infinity using (1) and $L(v)\le L(t)$ at $v\ge t$. Absorb the coefficient of $L(t)/N$ by increasing $t_0$ and substitute. That proves (2). Without the curvature estimate the bound $144\beta^2$ holds directly at every time.

## 3. Replication and next test

Draw $t$ uniformly on $[0,aB]$, $a>0$, then the ordinary doubled circle with independent display noises and the uniform edge. Draw two independent pairs of posterior histories at those displays, each with the long and short pins above. Half of the information is unnecessary for the short draw. The dot product of the two force differences is unbiased for the squared difference of conditional means and bounded by $144\beta^2$ in absolute value. Under the primitives of FR62 §4, the mean number of full weight tests is at most $3e^{24\beta V}+2e^{12\beta V}$, by Haar proposals with the displayed rows proposed from their inverse heat kernels, using shifted weights $e^{-\beta\sum H_p}$. This counts one long outer draw, two long and two short posterior draws. Each costs $O(V)$ operations per proposal. Independent trials numbering at least $(144\beta^2)^2/(\eta\epsilon^2)$ suffice at absolute tolerance $\epsilon$ and failure probability $\eta$ by Chebyshev. No polynomial cost or uniform precision is inferred.

Let $J^\circ_{s,B}$ be this mean before sampling error. Then
$$
 0\le D_B/s^3-12aB J^\circ_{s,B}\le C e^{-24aB}(\beta^{-2}+e^{-cs})
 \quad(aB\ge t_0).                                                  \tag{3}
$$
Use the order of [FR62 (5)–(7)](force62.md) with $J^\circ$ in place of $J$. The massless pressure lower there still violates the resulting exponential target and a nonlocal static bit can still escape the density. Next try to bound the change in the row-zero posterior force when the two remote half paths are closed differently, at **ordinary doubled** displays. Retain FR62 for its stronger short-noise bound. Neither estimate supplies physical decay, simplicity on arbitrary completions or nontrivial matching.

[Diagnostic](circle62.py) and [output](CIRCLE62.txt) use the single square in FR62. At each row the noise sends the fundamental trace $x$ to $e^{-12t}x$ and its square to $1+e^{-32t}(x^2-1)$. The integrated relative Fisher calculation uses four links on each of four rows and the per-link squared gradient $4-x^2$. These are floating quadratures without certified errors.
