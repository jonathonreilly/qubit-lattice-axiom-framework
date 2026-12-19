# SP81. An independent exterior costs surface order in a Wilson transition

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof. Use [TS73 (5)–(6)](seam73.md), [PL75 (2)](plane75.md), and the plane reflection property and positive transfer in [(708), (710)][two]. No assumption of uniqueness or vanishing residual. Independent check pending.

## 1. The two states may differ

Fix $0<\beta<\infty$. Take any two translation-invariant infinite Gibbs laws $\xi,\eta$ for four-dimensional isotropic pure SU(2) Wilson theory at that coupling. Read the spatial links and intervening normal links by positive base on a single time step. In the spatial cube of side $L\ge4$ put $X=(x,u,y)$ for the two spatial readings and the normal links between them. Write $\theta$ for the remaining step variables, including the two exterior spatial readings $b,c$. Use $V=L^3$. Under $F$ take the whole step from $\eta$. Under $H$ take $X$ from $\xi$ and independently $\theta$ from $\eta$.

We obtain, in either time direction,
$$
 \boxed{\quad E_H D\big(H(\cdot\mid y,c)\Vert F(\cdot\mid y,c)\big)
                       \le C\beta L^2 .\quad}                    \tag{1}
$$
Thus even after attaching an independent infinite exterior the **conditional** divergence for the rest of the step has surface order. The two starting laws may have a volume cost. More generally take any interior step law $h$ with common endpoint density $\rho$ and finite bounded log densities. With $dW$ the symmetric periodic-in-space Wilson step in Perron units, write
$$
 K(h)=D(h\Vert\sqrt{\rho(x)\rho(y)}\,dW).
$$
The reference is a subprobability by contraction. For $H=h\otimes\eta_\theta$ the right side of (1) may be replaced by $K(h)+C\beta L^2$.

An important second choice of $h$ is one full step on the **ordinary periodic torus** of spatial side $L$, time circumference $2j$, $j\ge2$. With $P$ the spatially periodic transfer divided by its Perron value, $G_k=\log\operatorname{Tr}P^k$,
$$
                   \boxed{\quad K(h)\le(G_j-G_{2j})/j.\quad}      \tag{2}
$$
The factor $1/j$ comes from the conditional entropy of a path. The bound is independent of the choice of exterior state.

## 2. The cancellation

Write $\mu$ for the common exterior row law of $\eta$ and $f_b^2$ for the conditional density of its cube given $b$. By TS73 (5), **before** projecting to the two rows,
$$
 F=f_b(x)f_c(y)e^{U(X,\theta)}\,dW(X)\,dM_*(\theta),
                         \qquad |U|\le B=C\beta L^2 .
$$
All finite densities use probability Haar. Let $\lambda=\eta_\theta$. Then
$$
    \frac{d\lambda}{dM_*}
       =\int f_b(x)f_c(y)e^U dW\le e^B
$$
since the two amplitudes have unit second norm and $P$ is a contraction. The derivative is strictly positive with a positive lower bound at fixed size by the finite Gibbs bounds on $f$ and positivity of $P$. All formulas are therefore finite. In particular $H$ and $F$ have equivalent entire-row marginals despite the infinite exterior.

Expand the density ratio on the entire step. Using independence and the equal one-row marginals in each law gives
$$
 D(H\Vert F)
   = K(h)+D(\lambda\Vert M_*)-E_H U
                  +D(\rho(x)\,dx\,\mu(db)\Vert f_b(x)^2\,dx\,\mu(db)).
                                                                    \tag{3}
$$
Each endpoint contributes **half** of the last term, even though $b,c$ are correlated. The last term is exactly the cost subtracted on conditioning on either full row. Here $D(\lambda\Vert M_*)$ is the mean log ratio against a finite measure and need not be positive. Its upper bound $B$ suffices. This proves the general version of (1). For the restriction of $\xi$ to $X$, $K(h)\le C\beta L^2$ by the entropy and action calculation in PL75 (2) with one step, also given in [EL79 (1)](likelihood79.md). The coupling and normalization must agree across the seam.

## 3. A step of an ordinary closed path

Let $\rho(z)=e^{-G_{2j}}P^{2j}(z,z)$ and let $h_j$ be the entire first $j$ steps of this path. Compare with the $j$-step product of $dW$ carrying $\sqrt{\rho}$ at its ends. Intermediate spatial Haar measures enter only once. Call the divergence $K_j$. The conditional law of this path given both ends is identical for the two measures. The endpoint density in $h_j$ is $e^{-G_{2j}}P^j(x,z)^2$. Consequently
$$
 K_j=E_{h_j}\log\frac{P^j(x,z)}{\sqrt{\rho(x)\rho(z)}}-G_{2j}
 \le G_j-G_{2j}-D(\rho\Vert e^{-G_j}P^j(\cdot,\cdot)_{\rm diag}).
$$
The inequality uses the two-point Gram bound on $P^j$ and identical endpoint laws. For $K_j\ge j K(h)$, form a Markov path law from initial density $\rho$ and the one-step conditional in $h$, keeping the normal links. Its ratio to the $j$-step reference is the product of the corresponding one-step ratios to the single-step references, by cancellation of the intermediate row densities. Taking the log under $h_j$ gives $jK(h)$ by stationarity. The remaining divergence to the Markov path law is nonnegative. This proves (2) without a Markov assumption on the circle.

## 4. Other uses and limitation

For $h$ from $\xi$, (1) also applies to $m$ consecutive steps with right side $C\beta mL^2$. Apply the separated step formula successively, using the Markov property at full rows under $\eta$ and the ordinary conditional rule of the intervening normal links. The factors $f$ at internal joins cancel against the full row densities, leaving only the two endpoint amplitudes. The measure on exterior strips is made by composing $M_*$ disintegrated with respect to $\mu$ at the entering end, including the marginal derivative. This is finite by TS73 (6) and composition on nonnegative tests. Its marginal comparison costs at most $mB$ by contraction of $P^m$. The interior divergence is at most $C\beta mL^2$ by EL79 (1). The same proof of (3) gives the assertion.

For $\xi=\eta$ the subtracted term in (3) is the divergence from independent readings to the actual joint law. Its reverse is the erasure information of (737). The cancellation proves no upper bound on either static cost. [The score test](scores81.md) uses the conditional cost before any such subtraction is reversed.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
