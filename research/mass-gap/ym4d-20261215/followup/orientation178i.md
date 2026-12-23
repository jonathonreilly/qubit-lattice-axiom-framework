# RO178i. The information lost by forgetting temporal orientation

23 December 2026 UTC. OpenAI Codex. Working argument, independent verification open. This answers the orientation question of [TR177i (4)](transport177i.md) with a relative contraction, a converse and a heat comparison. The projection still carries the physical question.

## 1. Statements

Use pure isotropic Wilson SU(2), weight $\exp(\beta\sum_p \operatorname{ReTr} U_p/2)$ against product probability Haar, even spatial side $s\ge8$, $V=s^3$, period $L\ge4$, $\beta>0$, $b=\max(1,\beta)$. In unit quaternions let
$$
 H(x,y)=D(x)\exp(\beta\sum_e x_e\cdot y_e)D(y),\qquad T=H\Pi ,
$$
with $D$ the spatial half weight, $\Pi$ the vertex gauge average. $H$ commutes with $\Pi$. Both are positive semidefinite trace class by the exponential feature series with integrable squared norm. The positive simple top of $H$ is gauge invariant, so the two Perron normalizations agree. Write $X_i$ for raw spatial rows, $U_i$ for those transported to $X_0=U_0$ along the positive time links, and $[x]$ for the vertex orbit. Define
$$
 D_j=I(U_0;U_j)-I(X_0;X_j),\qquad q_j=I(X_1;X_j\mid X_0)
$$
on this **one** circle. $D_j$ is an entropy, distinct from the multiplier $D$ and from FR62's doubled pressure. For $2\le j<L$ set $F_j=I(U_1;U_j\mid U_0)-q_j$. With absolute constants,
$$
 \boxed{\quad D_j\le (1+c/b)^{-1}D_{j-1},\qquad
 F_j=D_{j-1}-D_j\ge(c/b) D_j .\quad}                         \tag{1}
$$
For $L=4d$, $2\le j\le d$, $J=(X_0,X_{2d})$, this **same** $F_j$ is the excess of $I(U_1;U_j\mid J)$ over $I(X_1;X_j\mid J)=q_j-q_{2d}$. In particular the extra information can be bounded before summing the decrements.

For $1\le j<L$ and $\beta\ge4$ the lower below holds. The upper only needs $j\ge C_0 b$ and allows all $\beta>0$.
$$
 \boxed{\qquad c e^{-Cj/\beta}\le D_j/V\le C e^{-cj/b}.\qquad}   \tag{2}
$$
With $L=2j$ in the entropy and the same ranges, also
$$
 \boxed{\qquad D_j/V\le V^{-1}\log
 \frac{\operatorname{Tr} H^{2j}}{\operatorname{Tr} T^{2j}}
 \le C e^{-cj/b} .\qquad}                                       \tag{3}
$$
In particular the lowest energy on $\ker\Pi$ in Perron units is between $c/\beta$ and $C/\beta$ for $\beta\ge4$, uniformly in $s$. This space consists of non-invariant vertex representations. A spatial winding trace is gauge invariant and does **not** belong to this space.

## 2. The two endpoint laws

At fixed spatial endpoints $x,y$ of an arc of length $j$, the density of the vector of ordered temporal products $g$ relative to Haar on $\mathcal G={\rm SU}(2)^V$ is
$$
                p_j(g\mid x,y)=H^j(x,g y)/T^j(x,y).                \tag{4}
$$
Here $g y$ acts by $y_{uv}\mapsto g_u y_{uv}g_v^{-1}$. Fix the time links, change the interior spatial rows by their successive products and use the resulting identity time links on this arc. The reference time products are Haar. Integrating gives (4), also for a bridge with prescribed endpoints. A nonempty complementary arc integrated with its projection depends only on the endpoint orbits.

The transported pair has density $H^j(x,u)T^{L-j}(u,x)/\operatorname{Tr}T^L$. The raw pair has $T^j$ in the first factor. Marginals coincide by commutation and the projection on the remainder. Projecting the transported terminal to its orbit preserves the entire raw orbit law. Consequently
$$
 D_j=E\log\frac{H^j(U_0,U_j)}{T^j(U_0,U_j)}
     = E\,D_{\rm KL}(\mathcal L(U_j\mid U_0,[U_j])\Vert
                                  {\rm unif}([U_j])) .             \tag{5}
$$
The log of the raw pair density divided by its marginal product is orbit measurable in each variable. This proves the first equality by subtraction. The conditional law in (5) is the pushforward of (4) for any representative $y$ of the terminal orbit. Its density pulls back to (4) itself, so the divergences agree even with stabilizers.

By the chain rule the decrease of the transported pair information from $j-1$ to $j$ is $I(U_1;U_j\mid U_0)-I(U_0;U_j\mid U_1)$. Trimming an end preserves the shorter law. In the reverse term the conditional density at fixed $u_1$ is proportional to
$H(u_0,u_1)H^{j-1}(u_1,u_j)T^{L-j}(u_j,u_0)$.
Given the two orbits the orientations are independent with each kernel depending only on its own orbit and $u_1$. Orbit averaging gives exactly the raw reverse term. Subtract the raw decrement to obtain the equality in (1). For the opposite pin statement, given $U_0$, $U_j$ separates $U_1$ from $X_{2d}$. The information of $U_1$ with $X_{2d}$ given $U_0$ is $q_{2d}$ since their connecting factor is projected. The same subtraction applies on the raw chain. This recovers TR (4) with the forward excess isolated.

## 3. Relative contraction at every step

Write $\mathcal H(f)=\int f\log f$ against probability Haar for any probability density. First consider one site, and convolution by
$k_A(w)\propto\exp(A\cdot w)$, $r=|A|\le6\beta$.
For an input density $f$ and output $h$, we claim
$$
             \mathcal H(h)\le Cb\,(\mathcal H(f)-\mathcal H(h)).    \tag{6}
$$
At output $v$ let $\nu_v(du)=k_A(u^{-1}v)\,du$ be the backward law for uniform input. The true backward law tilts by $f(u)/h(v)$. The log kernel derivative in any unit tangent direction at $v$ has under $\nu_v$ moment generating function bounded by $\exp(rt^2/2)$ at argument $t$. Indeed $w=u^{-1}v$ and its derivative is $w$ times a fixed unit imaginary quaternion. The two linear forms in $w$ have orthogonal coefficient vectors of length $r$. The resulting log normalizer changes from radius $r$ to $r\sqrt{1+t^2}$ with derivative at most one. The same argument works for left convolution.

The mean score under the true backward law is the derivative of $\log h$. The entropy inequality optimized in the gradient direction therefore bounds $|\nabla\log h|^2$ by $2r$ times the backward divergence. The case $r=0$ is uniform. Average against $h$, and the backward divergence averages to $\mathcal H(f)-\mathcal H(h)$. On the unit three-sphere $\mathcal H(h)\le\int h|\nabla\log h|^2/4$. Indeed along probability heat flow the entropy derivative is minus this Fisher integral and the integral's derivative by integration by parts and Bochner is
$-2\int h(\|\nabla^2\log h\|^2+2|\nabla\log h|^2)$.
Heat converges to the constant by the spherical expansion. This proves (6).

For independent noises on a set of sites the contraction factor $\rho=Cb/(1+Cb)$ holds jointly relative to product Haar. In a chain rule order each output divergence given earlier outputs contracts from the corresponding input divergence given those outputs. Replacing those earlier outputs by earlier inputs only increases the latter in mean by convexity. This also works with passive variables held fixed.

Given the raw spatial history of **one** step, the temporal variables have a nearest-neighbor vertex density. Condition on the odd vertices. The even vertices are independent with factors $k_A$, since each time link meets six linear face terms. For an input group element independent of this noise, multiplication by the fixed odd components preserves the odd marginal entropy. Apply (6) to the even conditional divergence, then mix the odd components using convexity. If $f_o,f_e$ denote the input marginals and $h$ the full output, this proves
$$
 \mathcal H(h)\le\rho\mathcal H(f)+(1-\rho)\mathcal H(f_o).
$$
Interchange parities and average. Since $\mathcal H(f_o)+\mathcal H(f_e)\le\mathcal H(f)$, the factor is $(1+\rho)/2$ on the full input, with no volume dependence.

Now fix $X_0,X_{j-1},X_j$ on the raw circle. The first $j-1$ rail products have density (4) with those first two endpoints. They are independent of the final step's rails by the bridge decomposition. Multiply, use the preceding contraction, then average out the intermediate row at fixed $X_0,X_j$ by convexity. Integrating the endpoints gives (1) by (5). The last factor $(1+\rho)/2$ is at most $(1+c/b)^{-1}$ for an absolute $c>0$.

## 4. Uniform late comparison and a converse

We use [CP110 (3a)](period110.md)'s convolution estimate. Here is the specific version. For a product of $m\ge C_1 b$ independent $k_A$ variables with arbitrary deterministic interposed translations, its density is within $C e^{-cm/b}$ of one in supremum. A central factor after translation has normalized character mean in dimension $l\ge2$ of absolute value at most $1-c\min(l^2/b,1)$. Indeed in angle coordinates with density proportional to $\sin^2\theta\,e^{r\cos\theta}$ the interval $[1,2]/(4\sqrt{1+r})$ has mass bounded below by the quadratic chord bound. For $l\theta\le2$ average the cosines of frequencies $l-1,l-3,\ldots,1-l$ there and use the mean square frequency $(l^2-1)/3$ and positivity of $\sin(l\theta)/(l\sin\theta)$. Above that range the absolute character ratio is at most $\pi/4$. Translations are unitary. In Fourier inversion sum $l^2 e^{-cml^2/b}$ up to $\sqrt b$. Above it save two factors for Plancherel and Cauchy, at cost $C b^{3/2}e^{-c(m-2)}$ since a normalized density is bounded by $C b^{3/2}$. This proves the estimate.

On the arc fix **all spatial rows** and every temporal link except those at vertices of parity alternating with the step. No two free links share a plaquette. Every vertex gets at least $\lfloor j/2\rfloor$ independent factors and products at distinct vertices use disjoint variables. Hence for $j\ge C_0 b$ the conditional product density lies between $(1-\eta)^V$ and $(1+\eta)^V$, $\eta=C e^{-cj/b}\le1/2$. Mixing at fixed endpoints preserves the bounds for (4) everywhere by continuity. The same proof for a subset of vertices permits revealing the other products first. The log bound gives the upper in (2). In fact the entropy chain rule and $\log x\le x-1$ cost at most $V\eta^2$.

For the lower, a single spatial link transported a distance $j$ has
$$
             w_j=E(U_{0,e}\cdot U_{j,e})\ge(1-2/\beta)^j .
$$
To see the first step bound, use the crossing $e^{-\beta|x-y|^2/2}$ in place of its constant multiple and shift its argument by a fixed ambient vector on one link. After the two half weights are absorbed, the remaining operator $D T^{L-1}D$ is positive. By the Euclidean Fourier representation the integral is a Fourier transform of a positive measure, since each frequency tests the operator against the corresponding plane wave. Its modulus is maximal at zero. Completing the square gives $E e^{v\cdot(U_{0,e}-U_{1,e})}\le e^{|v|^2/(2\beta)}$. Sum the four second moments. For $w_j$ sum the four traces with insertions of the corresponding coordinate multiplier $f$, namely $\operatorname{Tr}(T^{L-j} f H^j f)/\operatorname{Tr} T^L$. In a common eigenbasis these are sums of nonnegative exponentials for $0\le j<L$ with $w_0=1$, hence log convex. This proves the bound.

In the raw pair at fixed $x,[y]$, the terminal links on a fixed spatial spanning tree are independent Haar by successive vertex averaging from the root. Project (5) to those $V-1$ links and use superadditivity of divergence against a product. On each, the test $x_e\cdot u_e$ is bounded by one with Haar mean zero. Pinsker and Jensen give $D_j\ge(V-1)w_j^2/2$. This proves (2).

Finally at $L=2j$ the ratio of traces in (3) is the second moment of $H^j(x,y)/T^j(x,y)$ on the raw pair of density $T^j(x,y)^2/\operatorname{Tr}T^{2j}$. Its first moment is one and tilting once gives the transported pair. Jensen and (5) give the lower, the uniform bound on (4) at identity the upper. For each **fixed** finite side the trace difference is the heat on $\ker\Pi$ by commutation. Taking $2j$-th roots of the log ratio as $j\to\infty$ gives the top eigenvalue ratio there by compactness, trace class and simplicity of the Perron top. This proves the energy statement.

In particular the unprojected heat can pay an extensive price even though the price per site decays exponentially. Equations (1)–(3) do not give a contraction for $q_j-q_{2d}$ or the heat on $\operatorname{ran}\Pi$. Those retain the gauge-invariant modes.
