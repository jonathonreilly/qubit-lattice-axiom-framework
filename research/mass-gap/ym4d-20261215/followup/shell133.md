# SH133. Removing the interior crossings in the thick-patch estimate

21 December 2026 UTC. Same-family working argument. Use the pure isotropic Wilson SU(2) law, probability Haar, plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$ and exactly the phase, locality, conditional reflection and transfer inputs of [SP132](single132.md), in particular [AP80 (1), first line](adjacent80.md) and [MA63 (1)](match63.md). No empirical assumption. The new estimate concerns prediction of an entire local reading under the actual Gibbs law. It does not establish the exponential heat upper.

## 1. Statement

In SP132 (3), with $M=\log R\to\infty$, integer width $w\ge2$ and $\beta\ge1$, it suffices that
$$
                 [(1+\beta)w^6+\log(1+\beta)w^7]\log^3(2+M)=o(M).                 \tag{1}
$$
More explicitly, let $Y_R$ be all links except those internal to the four-cube of radius $R$ about zero. For every centered gauge-invariant real reading $F$ in $[0,w]\times[-w,w]^3$ with raw second norm at most one,
$$
                     \|E(F\mid Y_R)\|_2\le e^{-cM}             \tag{2}
$$
eventually with an absolute $c>0$. There is no bound on the height. The change from SP132 is to divide out every internal weight at once, use product Haar on earlier rows and put just one spatial weight at the exit in the squared norm. The inverse comparison then only pays for the boundary links. The terminal estimate still pays for the volume of a thick strip.

## 2. A single choice of densities

Use the same exterior and its actual probability for both orientations at a site plane at distance at most $R/3$ from zero. Work inside the common free region. For width $j$ and spatial cube $[-r,r]^3$, take all internal links of the strip. Put it in temporal gauge rooted at its first slice. More precisely, keep the time links and transform the spatial links in each row by the vertex transports along vertical paths back to the first slice. For fixed time links this preserves Haar. These transformations restrict identically when the spatial radius or forward duration decreases. Under either conditional law, given the transported spatial links and $Y_R$, the time links are independent Haar. Indeed independent vertex gauges at all strip vertices above the first slice are allowed, fix the transported rows and act transitively on the time links with Haar orbit law. In the reflected law the gauges are taken at the reflected vertices. All incident links of the vertices used here are disjoint from the fixed exterior. This argument does not change an exterior record when comparing orientations.

Write $x_0,\ldots,x_j$ for the transported rows, $W_r(x)$ for the product of internal spatial plaquette weights on one row, and $C_r(x,y)$ for the product of $\exp[-\beta(1-x_e\cdot y_e)]$ over its spatial links in quaternion coordinates. The same letter $C_r$ denotes the self-adjoint Haar integral operator. Let
$$
 A_j^r=\prod_{k=0}^j W_r(x_k)\prod_{k=1}^j C_r(x_{k-1},x_k),
 \qquad S_j^r=\Delta_j^r/A_j^r,\qquad
 D_j(r)=\|\sqrt{W_r(x_j)}S_j^r\|_2 ,
$$
where $\Delta_j^r$ is the signed difference of the two conditional densities. All norms include the exterior probability and product probability Haar on all rows in the expression. In particular the earlier rows carry no Gibbs weight in this norm. Since $A_j^r\le\sqrt{W_r(x_j)}$, the ordinary density error of SP132 is bounded by $D_j(r)$.

Three identities or inequalities will be used.

* Projecting in radius gives $S_j^r=\int (A_j^{r+1}/A_j^r)S_j^{r+1}$ over the omitted rows of shell links. The quotient contains the final factor $W_{r+1}/W_r$, and all its factors lie in $(0,1]$. Consequently $D_j(r)\le D_j(r+1)$ by Jensen.
* Projecting in duration gives
$$
 S_{j-1}^r=\int C_r(x_{j-1},y)W_r(y)S_j^r(\ldots,y)\,dy .
$$
* In $S_j^{r+1}$ all spatial links of radius $r$ at each strictly intermediate time are absent as variables. Before transport every incident plaquette of these links is internal, so the conditional Gibbs rule cancels all their dependence after division by $A_j^{r+1}$. With time links fixed the change in each spatial link is separate, and the preceding independence of time links permits their removal. The statement holds for each of the two densities divided by the weight, hence for their difference.

Put $h=2w$, $L=\log(2+M)$, $r_*=w+\lceil C_0 h^2 L\rceil+4$ for an absolute constant chosen below. For $1\le j\le2h$ and $w\le r\le r_*$ the local partition estimate gives
$$
 D_j(r)\le 2\exp\{C\log(1+\beta)(j+1)(1+r)^3+C\beta[(1+r)^3+(j+1)(1+r)^2]\}\le e^{o(M)}.
$$
Indeed first fix every noninternal link. The conditional density divided by $A_j^r$ has numerator at most one and denominator the partition integral on internal links. Restrict every internal link to a ball of radius $c/\sqrt\beta$ about the identity. The Haar cost per link is at most $C\log(1+\beta)$ in negative log, and every wholly internal square costs $O(1)$ by the triangle inequality in the group. Only $O((1+r)^3+(j+1)(1+r)^2)$ additional squares meet both sets of links, each costing at most $2\beta$. This bound survives mixing over the unprescribed exterior and changing to the transported variables. Apply it to both orientations.

At width one the proof of SP132 §2 using AP80, Pinsker and the two orientations gives the ordinary second norm at most $C e^{C\beta(1+r)^3}R^{-1/32}$. Dividing by $A_1^r$ only changes $C$. Thus $D_1(r)\le e^{-M/32+o(M)}$ uniformly. Both estimates use (1).

## 3. The shell comparison

Fix $2\le j\le2h-2$ and $w\le r<r_*$. Split the radius $r+1$ row into the links of radius $r$ and the remaining links. Write $x,y,u$ for the inner rows at $j-1,j,j+1$ and $z,\zeta,\xi$ for their shell links. Put $W=W_r$, $C=C_r$, $W_{r+1}(y,\zeta)=W(y)V(y,\zeta)$ and $C_{r+1}=C C_s$ with $C_s$ the product on the shell. Keep all earlier data through $j-1$ at radius $r+1$ as parameters except $x$. Define
$$
 p(y)=\int C_s(z,\zeta)V(y,\zeta) S_j^{r+1}(\ldots,y,\zeta)\,d\zeta .
$$
This is independent of $x$. In the radial projection first integrate $\zeta$. The remaining ratio through time $j-1$ is at most one. The duration projection reconstructs $S_{j-1}^{r+1}$ exactly. Therefore
$$
 D_j(r)\le\|\sqrt W p\|_2,\qquad
 \|\sqrt{W(x)V(x,z)}\,C(Wp)(x)\|_2=D_{j-1}(r+1).                         \tag{3}
$$
For the first bound Jensen integrates the retained earlier shell data in the norm on the right, and the missing $x$ has Haar mass one. For the second formula $x$ is the output variable of $C$.

Use the duration projection once more, now with $S_{j+1}^{r+1}$ independent of both $x$ and $y$. Then
$$
 S_j^{r+1}(\ldots,y,\zeta)=C(W Q_\zeta)(y),\quad
 Q_\zeta(u)=\int C_s(\zeta,\xi)V(u,\xi)S_{j+1}^{r+1}(\ldots,\zeta,u,\xi)\,d\xi ,
 \qquad \|\sqrt W Q_\zeta\|_2\le D_{j+1}(r+1).                 \tag{4}
$$
The norm includes $\zeta$ with Haar law. Jensen and $C_s^2 V^2\le V$ give the bound. All formulas use the same parameters at each step.

Let $B$ consist of inner links occurring in any spatial plaquette of $V$, and $I$ the other inner links. There are $O((1+r)^2)$ links in $B$. Factor $C=C_I C_B$ as commuting operators and $W=W_I W_b$ where $W_I$ uses only plaquettes avoiding $B$. With $b=(1+\beta)(1+r_*)^2$ one has $e^{-C' b}\le W_b,V\le1$. In particular $W_I$ is independent of $B$. Each extra spatial square uses at most one inner link, since a unit square with two edges internal to a coordinate cube has all its vertices there. Hence at fixed $\zeta$, $\log V$ is affine in the quaternion coordinates of $B$ with absolute value at most $C'b$.

Put $f_j(r)=\log\max(D_j(r),e^{-M})$, $\sigma=f_j(r+1)-f_j(r)\ge0$. We claim
$$
 2 f_j(r)\le f_{j-1}(r+1)+f_{j+1}(r+1)+C L(b+\sigma).          \tag{5}
$$
It suffices to consider $D_j(r)>e^{-M}$. Approximate $V$ by the exponential Taylor polynomial $P_\zeta$ of degree $\ell=\lceil C_1(b+\sigma)\rceil$. Its uniform error is at most $e^{-C'b/2-\sigma}/16$ for large enough $C_1$, by the factorial bound. In $p$ this costs at most $D_j(r)/16$ in the norm weighted by $W_I$ since $W_I\le e^{C'b}W$ and the norm of $S_j^{r+1}$ with weight $WV$ is $D_j(r+1)$. Here and below $C'$ can be increased to bound the product of all the omitted inverse shell weights.

Let $\Pi$ project in $B$ onto total spherical harmonic degree at most $k=\lceil M\rceil$. In the exact expression for $p$ from (4), the product $V C_B$ is the exponential of an affine function of the $B$ variables of absolute value $O(b)$ with input and shell fixed. Its degree-$k$ Taylor error is at most $e^{-3M}$ eventually since $b=o(M)$. Integrating the remaining factors of modulus at most one against $W Q_\zeta$ costs at most $D_{j+1}(r+1)=e^{o(M)}$ by (4) and Cauchy. Thus $\|(1-\Pi)p\|_2\le e^{-2M}$. Since $W_I$ commutes with $\Pi$, projecting the first approximation gives
$$
 p_*=\int C_s(z,\zeta)\Pi P_\zeta C(W Q_\zeta)\,d\zeta=C f,
 \qquad \|\sqrt W(p-p_*)\|_2\le D_j(r)/4 ,
$$
where multiplication by $P_\zeta$ is understood and
$$
 f=\int C_s(z,\zeta)\big[C_B^{-1}\Pi P_\zeta C_B\big](W Q_\zeta)\,d\zeta .
$$
The operator on $I$ moved to the far left exactly. It was never inverted. This is essential because its dimension is of volume order.

The bracket has norm at most $\exp[C L(b+\sigma)]$. Indeed $\ell=O(M)$ by the terminal bound, multiplication has norm $\le e^{C b}$ and connects multi-degrees only at sum of absolute differences $\le\ell$ by polynomial degree and orthogonality in each variable. The number of input and output degree blocks is at most $(k+\ell+1)^{2|B|}$. On each block the ratios of successive eigenvalues of a link convolution and their reciprocals are bounded by a polynomial in $2+M$. As in SP132, use the ratios of $I_{a+1}(\beta)$ for degrees $a$, the positive series bound $I_{a+2}/I_{a+1}\le\beta/(2a+4)$ and the recurrence $I_{a+1}-I_{a+3}=2(a+2)I_{a+2}/\beta$. Here $1\le\beta\le M$ eventually. This proves the norm estimate without any multiplicity factor inside a harmonic block.

Since the bracket commutes with $W_I^{-1/2}$, one gets
$$
 \|f/\sqrt W\|_2
 \le e^{C L(b+\sigma)}\|(W Q_\zeta)/\sqrt{W_I}\|_2
 \le e^{C L(b+\sigma)}D_{j+1}(r+1).
$$
Use $W_b^{-1/2}\le e^{C b}$ only on the output. Now $\langle Wp,p_*\rangle=\langle C(Wp),f\rangle$. Its absolute value is at least $3\|\sqrt W p\|_2^2/4$ by (3) and the approximation error. By (3) the norm $\|\sqrt W C(Wp)\|_2$ is at most $e^{C b} D_{j-1}(r+1)$, since the previous endpoint also carries $V(x,z)$. Cauchy with these opposite endpoint weights proves (5).

## 4. Exit and scope

Move the difference term in (5) to the left. As in SP132, start at $(h,w)$, increase the radius by one at each step, and move in width by $\pm1$ with probability $1/(2+a)$ each, otherwise staying, $a=C L$. Each step costs at most $C b$. Stop at width $1$ or $2h-1$ or after $\lceil 2(2+a)h^2\rceil$ steps, with $C_0$ chosen to allow all these steps. The untruncated mean exit time is $(h-1)^2(2+a)/2$, so by symmetry the probability of a lower exit before truncation is at least $1/4$. The total step cost is $O((1+\beta)h^6 L^3)$. The terminal bound costs $O([(1+\beta)h^6+\log(1+\beta)h^7]L^3)$, which explains the seventh power. Consequently $D_h(w)\le e^{-c_1 M}$.

To obtain (2), reflect a mark starting at $i$ first about $i$ then about $i+w$. Both tests are within width $2w$ and have Haar second norms bounded by $e^{C\beta w^4}$ by the local Gibbs rule. Thus the two conditional means displaced by $2w$ differ in second norm by $e^{-c_2M}$ or less. Telescope over $\lfloor e^{c_3M}\rfloor$ strides for $0<c_3<\min(1/2,c_2/2)$. MA63 (1) with stride $2w$ bounds the raw second norm of the average by $C e^{-c_3M/2}$ since the three remaining angles make the inverse-square bound integrable. Conditional expectation is contractive. This proves (2).

## 5. The physical period and a hidden signal

Take $m\to\infty$, $\beta=\beta_m\ge1$ and the selected phases of [MP112](match112.md), using common fixed-window refinement and the centered buffered raw-second-norm completion of MA63 §4. Define $B_m=(1+\beta)m^6+\log(1+\beta)m^7$. Take one even period $n=n_m$, $t=n/m\to\infty$ with $B_m\log^3(2+t)=o(t)$. For instance $t\sim B_m\log^4(2+m+\beta)$ works. Let $a_\beta(n)$ be the ordinary spatial-limit normalized log trace per site, keeping both spatial half weights, all temporal integrations and the full gauge projection. Each periodic spatial transfer is divided by its own Perron value.

On [TL124 (1)](lifts124.md) and the other inputs of SP132 §§3–4 the conclusion is
$$
 H_{\rm centered}\ge \liminf_m\frac{-\log a_{\beta_m}(n_m)}{t}.           \tag{6}
$$
Indeed put $R=\lfloor e^{\eta t}\rfloor$ with $\eta>0$ fixed. For each $w=O(m)$ condition (1) holds. At each cutoff keep $R,n$ fixed and send the spatial side to infinity. In SP132 (5) the norm projected through physical energy $E$ is then bounded by
$$
 e^{-cM}+C\big[e^{C\beta w^4}R^3 e^{tE} a_\beta(n)\big]^{1/4}.
$$
The entropy chain there uses one field for the whole array and conditions on predecessors disjoint from the current reading, with the reflected innovation computed using the same predictor. Its second moment comparison costs $e^{C\beta w^4}$ and uses no common fourth moment. Take $3\eta$ below the strict margin between $E$ and the proposed rate. Then $\beta w^4=o(t)$ and both terms vanish. Pass the norm inequality at each fixed physical window to the completion, then increase $E$ to the threshold. A positive lower $g$ excludes every positive limiting spectral weight below $g$ there, however small. Every centered vector after any prior wait in that space has norm ratio at most $e^{-gu}$ over each further time $u>0$ if its entering norm is nonzero. This does not normalize a cutoff-dependent vector disappearing before the limit. The motion test SP132 (6) still caps the possible rate on its premises.

An independent binary level of physical energy $g$ per site gives $a(n)=\log(1+e^{-gt})$. A uniform massless lower $a(n)\ge c n^{-3}$ forces the rate in (6) to be at most zero. Adding one arbitrarily slow binary mode per entire torus changes total log heat by at most $\log 2$ and can violate a finite-volume norm bound. Local visibility on the chosen phase and the order of limits are substantive here.

There is no assumption of independent Wilson samples at different grid positions or waits. For comparison, for a return estimated by a real variable in $[-1,1]$ at waits $s$ and $s+u$, fresh independent draws and Hoeffding give simultaneous absolute tolerance $\epsilon$ with failure at most $\delta$ using $\lceil 2\epsilon^{-2}\log(4/\delta)\rceil$ samples per time. For relative tolerance $q$ one can use $\epsilon=qa$ if both means are at least $a>0$. A component of squared norm $p$ and energy $e$ contributes only $p e^{-es}$ at time $s$. The raw units in (2) need not give bounded products. There is no uniform finite sample conclusion for all waits.

## 6. Targeted comparison with primary arguments

After the saved [OpenAI record](reading-openai.md) and [GA30](activation30.md), read the following primary build sources at openai/math revision d8a83e95f2784780115951f4e26343f0de305676. This is a targeted reading only.

* [Euclidean geometry, intro.tex 12–115](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L12-L115) assigns a common label the mean width times the base-two log of its alphabet on a real Hilbert placement over an arbitrary coefficient field. Restrictions at sites give equal values after invertible changes. This alone cannot account for the Wilson weights.
* [Arithmetic tensor geometry, main.tex 442–533](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L442-L533) chooses an identity block of a product of shared indices by a relative Frobenius error below one, then compares the size and divisibility of a surviving minor for a dyadic approximation plus an integer multiple of $2^q$. [Lines 2085–2117](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2085-L2117) repeat binary wires for simultaneous distance control. Here the two errors are a Taylor error relative to a specific norm and a degree tail relative to a common floor. There is no divisibility bound.
* [Adelic comparison, main.tex 368–483](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L368-L483) bounds the sum of expected local gaps by the height of one nonzero number-field tensor times the scale. [Simultaneous comparison, main.tex 682–723](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L682-L723) uses common field limits at scale one. [Lines 957–1042](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L957-L1042) halve off-diagonal coefficients after the copy limit, then use common laws in the first-order loss bound for integral tensors. The useful step here was to choose a single density division for all radii and widths before comparing the two shifted norms. In (3)–(5) this leaves only the shell multiplication between the crossings.
* [Dedekind zeta application, main.tex 5813–5876](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L5813-L5876) charges the locations of rare signals in powers and fixes the list of sensors before the scale limit. [Lines 6069–6138](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6069-L6138) select the minimizing clause after lowering, the maximizing facet before lowering and a common characteristic-zero sector. Here choosing unrelated favorable exterior records for different steps would destroy (3).

No zeta assertion or comparison with Alpöge's separate theta-lift argument enters the proof. The next target is $a_{\beta_m}(n_m)\le e^{-gt+o(t)}$ at this shorter single period, for a common $g>0$ compatible with the motion witness. The heat upper, interacting matching, totality and independent checks remain open.

[Exact checks](shell133.py) verify the endpoint weights, a nontrivial interior crossing, the shell conjugation and the two signed pairings on finite tables. They detect omission of the previous shell multiplier. They do not certify the analytic bounds.
