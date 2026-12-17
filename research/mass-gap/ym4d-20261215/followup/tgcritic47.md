# GC47. A stronger first interval and a static test for the two-slice drift

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, tgcritic47. Same-family exploration of [TG47](tensor47.md), using the [round prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round47.md), [SG34](score34.md), [H17](heat17.md), [EL45 §3](external45.md) and [MC35 §4](matching35.md). Use TG47's exact raw stationary Wilson pair $q$, two independent orbit lifts for the opposite-endpoint kernel, and all of TG47's $A,B,D,N,s,u$ conventions. No empirical inputs or independent verification. The upper on the full drift at the crossing stays open.

## 1. The first precision interval for every tilt

Observe the two copies at precisions $t_0,t_1$, constant over links within each copy. Let $B[t_0,t_1]$ be the remaining entropy as in TG47. For $\beta\ge2$, $t=\max t_i$ sufficiently small, put
$$
 \Delta=(t_0t_1+t^4)(N/\beta^2+1/\beta)+N(Ct)^n .
$$
With absolute constants and sufficiently small $\Delta$,
$$
                 \log\frac{B(0)}{B[t_0,t_1]}\le C'\Delta .            \tag{1}
$$
Use zero for a vanishing initial entropy. This holds for **any** nonnegative simultaneous gauge-invariant tilt with finite entropy, including an arbitrarily rare one. In particular the simultaneous integral of TG47 (5) is at most $\log 2$ up to $t=c\min(1,\beta/\sqrt N)$. Reading just one copy gives the same budget up to $c\min(1,\sqrt{\beta/\sqrt N})$. Here $N=3n^3$, $n\ge4$, so both winding tails are small by choosing $c$ small. This improves the $c/\sqrt N$ interval at large $\beta$. The observations at the end of this interval must be retained.

**Orbit channel.** Randomize the pair $v=(x,x')$ by independent Haar gauges at all vertices, shared between copies, then add the independent observation noises. Call this channel $Q_v$. It acts on $q$ and on each normalized tilted law exactly as the original observation by invariance. Let $h_p=|1-U_p|^2/2$ on spatial faces of $x$ and $h_e=1-x_e\cdot x'_e$ on temporal faces. Write $W(v)=\sum_p h_p^2+\sum_e h_e^2$. I use
$$
 1+\chi^2(Q_v\Vert Q_w)\le \exp(Y(v)+Y(w)),\qquad
 Y(v)=C(t_0t_1+t^4)W(v)+N(Ct)^n .                                \tag{2}
$$
Here $\chi^2(P\Vert R)=\int(dP/dR-1)^2dR$.

To prove (2), adapt the noisy open-edge comparison of EL45 §3 (after Yury Polyanskiy and Yihong Wu). Divide each observation by the square root of its precision. Ignore zero precisions. Given all input links, the radii $r$ are independent with a law independent of the input since every link has unit norm. Conditional on these radii each direction density at link value $z$ is
$$
 L_z(d)\propto e^{b d\cdot z},\qquad b=\sqrt{t_i} r
$$
on the unit sphere. For small $b$ set $R_z=1+(L_z-1)/(A_0 b)$ with absolute $A_0$ large so $1/2\le R_z\le3/2$. For any two mixtures $a,c$, comparison of the squared differences and denominators gives
$\chi^2(L_a\Vert L_c)\le C b^2\chi^2(R_a\Vert R_c)$.
Replace by sending an independent flag with probability $p=C b^2\le1$ of a direction drawn from $R_z$, else a blank. For larger $b$ use $p=1,R=L$. Such replacements only increase $\chi^2$ for the whole channel. In fact the integral of the first density squared divided by the second factors into its marginal version on all other outputs times the conditional integral on this one, integrated over those outputs. Apply the comparison to the two respective conditional mixing laws. For all $b$, $p\le Cb^2$, and $R_z$, its first two derivatives in $|z|\le1$ and its reciprocal are at most $C e^{Cb}$ by the sphere normalizer formula.

For fixed radii and flags, distinct connected components of the open spatial multigraph have independent output laws given $v$, by the vertex Haar integral. An acyclic component has exactly product uniform output by leaf integration. On a component of $k<n$ edges, gauge the first-copy values on a spanning tree to identity, even if those particular copies were unobserved. Each remaining first-copy value on that component is a holonomy of a loop of length at most $k$, hence has chord distance at most the sum of at most $k^2$ elementary face chords. Indeed there is no winding, and sorting the lifted steps costs at most $k^2$ swaps. A second-copy value has the additional temporal chord. Let $W_C(v)$ sum the squared defects in $W$ within graph distance $3k$ of this component. For each density, also average the gauge-fixed signals under one common Haar conjugation absorbed in the vertex Haar integrations. In a Taylor expansion around all signals equal to identity the mean linear displacement of a unit quaternion $z$ under this conjugation has norm $|1-z|^2/2$. The quadratic remainder costs at most $C^k e^{C\sum b}$ times the square of the sum of signal chords, by the derivative bounds. Subtract the two expansions, square and divide by the second density using its lower bound. This gives the component estimate
$$
 \chi^2_C\le C^k e^{C\sum b}[W_C(v)+W_C(w)] .
$$
Polynomial factors in $k$ from the fourth power of the chord sum are absorbed into $C^k$. For $k\ge n$ use $C^k e^{C\sum b}$ directly.

Multiply $1+\chi_C^2$ and expand over collections of disjoint informative components. Drop each requirement on closed boundary edges. For each open edge the integrated factor $\mathbb E[p e^{Cb}]$ is at most $C' t_i$ by the bounded Gaussian shift. The resulting sum is at most the exponential of the sum of individual component bounds with these open-edge factors, by expanding that exponential with ordered lists. A two-edge cycle uses both copies. No three-edge connected component without a parallel pair has a cycle, by bipartiteness. For $k\ge4$ use $t^k$. The number of connected $k$-edge sets within distance $3k$ of a fixed face is at most $C^k$, by choosing the start and walking each edge twice. Summing the geometric tail gives (2), using $N C^k$ choices for the crude winding bound. This argument keeps the Gaussian observation noise on open edges.

**Exponential moments.** On the actual stationary pair, for any subset $D$ of faces of a single orientation,
$$
                   E_q e^{(\beta/2)\sum_{p\in D}h_p}\le e^{C |D|}.
$$
Here the indexing includes the temporal faces. On an ordinary finite time circle repeat the trace Hölder proof of H17.3. For period $b$ along one axis, partition the insertions into its $b$ layers. Each factor is a positive transfer with the selected crossing couplings halved if that axis belongs to the orientation. Otherwise it is $T^{1/2}M_iT^{1/2}$ for the positive layer multiplier $M_i$. The trace product is bounded by the geometric mean of the $b$ traces with one layer repeated. Apply in each axis in turn. Each final factor repeats a single original cell, using at most $Z(\beta/2)/Z(\beta)\le e^{C\,\mathrm{Vol}}$ from H17.1 when occupied and one otherwise. Each cell has weight $1/\mathrm{Vol}$. Pass to infinite time with the observed crossing away from the temporal-gauge seam. The remaining long transfer, with ordinary gauge projection, tends after normalization to the Perron projector, giving $q$ for these invariant face functions. Hölder over the six orientations now gives the same bound with $\beta/12$ for mixed sets. Thus for $0\le\lambda\le c\beta$,
$$
 E_q e^{\lambda W}\le \exp(C\lambda N/\beta^2).
$$
Indeed $0\le h\le2$ gives $e^{\lambda h^2}-1\le C\lambda\beta^{-2}e^{\beta h/12}$, and expand the product. Consequently $E_q e^{\eta Y/\Delta}\le C_0$ for small absolute $\eta>0$.

**From pair estimates to an arbitrary tilt.** Write $\mu=q$, $P=\mu Q$ and rescale $d=\Delta/\eta$ so $E e^{Y/d}\le C_0$, $d$ small. Convexity and (2) give
$$
 \chi^2(Q_v\Vert P)\le e^{Y(v)} E e^Y-1,\qquad
 D_{\rm KL}(Q_v\Vert P)\le Y(v)+E Y.
$$
The second uses convexity in the reference and $\mathrm{KL}\le\log(1+\chi^2)$. For a density $f$ write $D_f=E\phi(f)$, $\phi(x)=x\log x-x+1$. If $D_f\ge1/2$, convexity and $E fY\le d(D_f+\log C_0)$ give $D_{\rm KL}((f\mu)Q\Vert P)\le C d D_f$. Otherwise clip at $h=\min(f,\exp(2+Y/(4d)))$. On $r=f-h>0$ one has $\phi(f)\ge f(1+Y/(4d))$. Thus $E h\ge1/2$, and the normalized remainder weighted by its mass contributes at most $C d D_f$ by the second channel bound. For the clipped law use
$$
 \left\|\int h(v)(dQ_v/dP-1)\,d\mu(v)\right\|_{L^2(P)}^2
 \le E\frac{(h-1)^2}{h+1}\ E[(h+1)\chi^2(Q_v\Vert P)]\le C D_f d .
$$
Subtract one from $h$ inside the integral, use $(x-1)^2/(x+1)\le2\phi(x)$ and $\phi(h)\le\phi(f)$. The second factor is $O(d)$ by the exponential moment, $e^Y-1\le Y e^Y$ and the clipping threshold. Normalize by $E h$ and use convexity between the two parts. For $f=A/E_q A$ the divergence just bounded, multiplied by $E_q A$ and integrated over $y$, is exactly $B(0)-B[t_0,t_1]$ by the entropy chain rule. This proves (1).

**Which correlations enter first.** At fixed cutoff let $\delta$ denote expectation in $fq$ minus expectation in $q$. For unit-mass invariant tilts, the output divergences of the two experiments start as
$$
 \begin{aligned}
 D_{\rm both}(t)&=\frac{t^2}{8}\sum_e(\delta(x_e\cdot x'_e))^2+O(t^3),\\
 D_{\rm first}(t)&=\frac{t^4}{128}\sum_{p\subset X}(\delta\operatorname{Re}U_p)^2+O(t^5).
 \end{aligned}
$$
In the second line assume $n>4$ or simultaneous flat neutrality. To verify, divide the observation by $\sqrt t$ and write its likelihood against a standard Gaussian as $E\exp(\sqrt t G\cdot V-t|V|^2/2)$ for the observed subarray. The Taylor coefficients are Gaussian Hermite polynomials paired with input moments. Odd orders vanish by flipping all even vertices. At fixed cutoff Taylor expansion under the divergence integral is valid by compactness, Gaussian exponential moments and the lower likelihood bound $e^{-t|V|^2/2}$ by Jensen. The first nonzero likelihood difference contributes half its squared Gaussian norm at leading order by expanding $x\log x-x+1$.

For both copies, the degree-two difference has only parallel edges by the forest cancellation. Their mixed moment difference is $\delta(x_e\cdot x'_e)I_4/4$, by independent left and right rotations, yielding the first coefficient. With only the first copy, every degree through four supported on a forest cancels even with repetitions. At degree four only square cycles remain, as winding cycles of length four are odd under a flat sign. Orient each cycle consistently, conjugating reversed links. Its joint degree-one moment tensor on the four edges has entries
$$
 E(\operatorname{Re} U_p)\,\operatorname{Re}(e_i e_j e_k e_l)/64
$$
in the real quaternion basis. Indeed, given the half trace, the first three links are independent Haar and the loop product has conditional mean that trace times identity, even given the first three links. This follows by using the independent root gauge for conjugation and the other vertex gauges for the tree. Solve for the last link and integrate the three Haar second moments $I_4/4$. Exactly $64$ of the $4^4$ basis products are real, and distinct edge sets are Gaussian orthogonal. This gives the second coefficient. These fixed-volume expansions do not replace (1).

## 2. A static bound at every precision

For fixed $y$ set $\bar A=E_q A$, $f=A/\bar A$, $g_\theta=1+\theta(f-1)$, $\mu_\theta=g_\theta q$ and $U_\theta=(f-1)/g_\theta$ for $0\le\theta\le1$. Write $L_\theta=\nabla^*\nabla$ for the nonnegative weighted Laplacian of $\mu_\theta$ on the product of the $2N$ unit spheres, using round metrics and the adjoint in that measure. This is a static operator on the true pair. Its smooth density is strictly positive at fixed cutoff. Use the measure
$$
 dM(\lambda)=\int d\pi(y)\,\bar A\int_0^1(1-\theta)
       \langle U_\theta,{\bf1}_{d\lambda}(L_\theta)U_\theta\rangle_{\mu_\theta}\,d\theta .
$$
It uses only the simultaneous gauge and flat-neutral subspace, since each $U_\theta$ is invariant and both actions are isometries preserving $\mu_\theta$. The functions are centered there. For the simultaneous experiment and $l>0$,
$$
 B(0)=\int dM,\qquad
 B(l)\ge\int\frac{\lambda}{\lambda+l}\,dM,\qquad
 \int \lambda\,dM
     =2\int |\nabla_V\sqrt A|^2\,dq\,d\pi(y)
     \le 2(a^2+u^2)D .                                               \tag{3}
$$

Indeed interpolate the prior from $q$ to $fq$. The second derivative of $D_{\rm KL}(\mu_\theta\Vert q)$ is $\|U_\theta\|^2$. The second derivative for the corresponding observation laws is the squared norm of $E_{\mu_\theta}[U_\theta\mid O_l]$ under the output law, by differentiating the linear mixture. Subtract and integrate twice. Both first derivatives vanish at zero, so $B(l)$ is exactly the indicated integral with expected posterior variance in place of the spectral mass. At zero this gives the mass. The first moment follows from $\nabla U_\theta=\nabla f/g_\theta^2$ and $\int_0^1(1-\theta)g_\theta^{-3}d\theta=1/(2f)$. Differentiate the Gaussian average defining $A$ and apply Cauchy and tangent projection for the last inequality.

For the remaining inequality fix $\mu=\mu_\theta$, $U=U_\theta$. For any smooth tangent field $b$ the random variable
$$
          T_b=\nabla_\mu^* b-(O_l-lV)\cdot b
$$
has conditional mean zero given $O_l$. It is the adjoint divergence in the posterior, since $O_l-lV$ is the ambient gradient of the log likelihood. Its second moment is $\|\nabla_\mu^*b\|^2+l\|b\|^2$ by conditioning instead on $V$. Pairing with $U-E[U\mid O_l]$ gives $\langle\nabla U,b\rangle$. Subtract $T_b$ from that residual and expand its nonnegative square. Choosing $b=\nabla(L_\theta+l)^{-1}U$ yields the middle inequality in (3). One may use finite eigenfunction truncations first on this compact smooth manifold. This proof retains the actual tilted law at every interpolation parameter, including the projected directions. Replacing $q$ by a product Haar law changes both the adjoint and the spectrum.

For $M_0=B(0)>0$ this gives
$$
 e^{-K_{s,u}}\ge\frac1{M_0}\int\frac{\lambda}{\lambda+16\beta}\,dM .
                                                                    \tag{4}
$$
For example, a fixed positive fraction at $\lambda\ge c\beta/m$ suffices for TG47 (7) at that $s,u$. If $K_{s,u}-\log m\to+\infty$, then $\lambda m/\beta\to0$ in probability under $M/M_0$. The full sufficient test in (4) only needs a lower bound $c/m$ on the mean of $\min(\lambda/\beta,1)$ and allows a small amount of faster weight.

**Attack on the static test.** A direct uniform comparison has the wrong scale. At any link of either endpoint the derivative of $\log h$ has norm at most $5\beta$ since $h$ is proportional to $M^2 Kh$ in SG34's notation. There are four spatial faces and the convolution costs $\beta$. The crossing adds at most $\beta$. Differentiating the ratio $c_{u/\beta}/b_{u/\beta}$ in TG47 (1) bounds each ambient link derivative of $\log F$ by $2\beta/u$ by subtraction of two means of unit quaternions. Thus $\log g_\theta$ has link derivative at most $4\beta/u$ uniformly in $s,y,\theta$, even near a very rare tilt. Summing diameters gives $\operatorname{osc}\log(d\mu_\theta/dV)\le C\beta N$ on $1/4\le u\le3/4$, with $dV$ product Haar. Comparing variance by its infimum over constants and comparing the gradient integrals against Haar gives $\lambda_1(L_\theta)\ge3e^{-C\beta N}$ from the first nonzero round eigenvalue. This controls (4) only at exponential cost. Also, combining the first moment of (3) with a desired lower bound on the integral in (4) already forces $D\gtrsim(\beta/m)B(0)$. The latter derivative **upper** in (3) cannot establish the lower test. The required low spectral control remains missing.

## 3. A gapped failure of the proposed precision target

For a comparison outside Wilson use two scalar signs with $h$ constant and pair weight proportional to $e^{\beta XX'}$, $\tanh\beta=r=e^{-E/m}$. With the complete sign in both the bridge and the observations, $k=r^s$ and $y=\pm1$,
$$
 F(z,y)=1+ky\tanh(\beta z/u),\qquad
 A_y(v)=E_G F(aX+uX'+\sigma G,y)^2 .
$$
This follows by the same Gaussian splitting as TG47 (1). Uniformly over $s\ge1$, $1/4\le u\le3/4$ and $\beta$ large,
$$
    B(0)\ge c k^2,\qquad B(16\beta)\le C k^2(1+\beta)e^{-8\beta}.
                                                                    \tag{5}
$$
The difference of $A_y$ on $++$ and $--$ has magnitude $4k E\tanh(\beta(1+\sigma G)/u)\ge2k$, by the Gaussian tail and monotonicity. Both atoms have probability at least $1/4$. Use $(x\log x)''\ge1/4$ on $0<x\le4$ for the first bound. At the last precision, guessing each sign by the sign of its own field makes any error with probability $\epsilon\le2e^{-8\beta}$. For $k\le1/2$, $A_y\ge1/4$, so the residual entropy is bounded by twice the expected conditional variance. The guessed pair predicts $A_y$ with squared error at most $16 k^2$ on an error and zero otherwise. For $k>1/2$, conditional on fields with posterior probabilities $p_i$, the residual is bounded by $4\sum -p_i\log p_i$ since the posterior mean dominates $p_i A_i$. Its expectation costs at most four times the entropy of the error flag plus $4\epsilon\log 3$, by revealing the true label only on an error. This proves (5).

Thus even for fixed $E>0$, $K\ge4\log m-O(\log\log m)$, while the exact heat at $j/m\sim C_*\log L$ tends to one. The failure persists for the hidden level $E=L^{-2}$ with $m$ replaced in the lower bound by $m L^2$, and the heat tends to two. Independent products with common observation parameters have additive $B(l)/J$ as in TG47, so a small share can be masked at early times. Removing that factor from the observed variables invalidates a full-sector inference. These examples distinguish the strong sufficient test from a necessary condition. Their coupling scales and atomic support are distinct from the Wilson crossing.

## 4. Inference checks and limits

I found no failing algebraic step in TG47 (1)–(6) under its finite-cutoff hypotheses. In (1) the midpoint composition is $R^s P R^s$ on the projected space. In (2) the conditional cost includes the first marginal mismatch. In (3)–(4) the exponent at the start of the reverse Gaussian flow is $1-\alpha^2$, and the log derivative has the required sign because $p'=-2(1-p)$. The entropy estimate needs a fresh residual variance. In (5) the observation is of **both** ends, with $|V|^2=2N$. The proper prefixes of a preselected one-copy forest are free since all its links can be independently Haar rotated by successive new vertices, also after tilting. A second parallel copy carries the invariant relative trace. For example, conditional on that trace, the two independent noisy fields on the same edge have expected inner product $t_0t_1 x_e\cdot x_e'$. The trace is nonconstant by strict positivity. A forest's zero cost does not make its observations dispensable for subsequent conditioning.

In (6), the derivative of $\log\log J$ is $-D/(\beta J\log J)$ before using the entropy inequalities. At the stationary calibration MC35 (11) already gives $\beta_m\le C_q m^4\log^4(2m)$ on its stated inputs, enough to justify the $6\log L$ scale without the sharper chart. A successful strong cumulative test would control every normalized surviving neutral vector including after arbitrary waits. The Gaussian example in TG47 distinguishes a massive mode and a massless one with variance chosen for its crossing. Equation (5) here shows why that success need not hold in another gapped model. No proof of the interacting drift upper, continuum identification or vacuum simplicity follows.

[Finite controls](tgcritic47.py) · [output](TGCRITIC47.txt). The one-sphere control integrates the radial likelihood and a six-dimensional score lower bound by orders 80 and 128, testing agreement within $5\cdot10^{-12}$ and a violating omission of the precision term. A finite sign gauge graph tests the cycle orders. The two-state bounds use the explicit Gaussian tail, with the heat rounded to eight decimals. These are floating point diagnostics without certified rounding. No Wilson asymptotics are inferred from the computations.
