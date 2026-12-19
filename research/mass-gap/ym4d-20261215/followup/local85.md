# LP85. Finite spatial polynomials recover the weak-coupling pin scores

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof, independent review open.

Use [CT85](transport85.md) on the ordinary torus, $u=4d$. Use [WT85](winding85.md) for notation and estimates, including the normalized spatial integral. Let $s,\beta\to\infty$ jointly **without a relative size restriction**. First keep $d\ge2$ fixed. Put
$$
 a_k=\frac{\sinh((k-1)\omega)}{\sinh(k\omega)},\qquad
 b_k=\frac{\sinh\omega}{\sinh(k\omega)},\qquad
 P_d=\lambda+2-a_d-a_{2d}=\sinh\omega(\coth(d\omega)+\coth(2d\omega)).
$$
Use continuous values at zero. For $S=m_Y+m$ the scaled score given $Y,Z$,
$$
 \boxed{\quad \frac{E|S|^2}N\longrightarrow 2\int P_d,\qquad
      \frac{j(0)}\beta\longrightarrow 4\int(a_{2d}-a_d).\quad}      \tag{1}
$$
For $p=m_Y-m$ and $r=m_Y-m_W$ let $\Pi_{L,0},\Pi_L$ be precisely [DP84](display84.md) and [DG83](degree83.md) on the whole starting row. Then
$$
 \boxed{\quad
 \lim_{L\to\infty}\limsup_{s,\beta\to\infty}\sup_{d\ge2}
 \frac{\|(1-\Pi_{L,0})p\|_2^2+\|(1-\Pi_L)r\|_2^2}{N}=0 .
 \quad}                                                          \tag{2}
$$
The order in (2) allows the degree threshold to depend on tolerance alone. There is no factor $d^4$ in this assertion. The approximants for fixed $d$ below use bounded spatial neighbourhoods in **all** their row arguments. We also give the version needed for a noisy starting row.

## 1. Gaussian predictions and the true conditional expectation

In the WT85 coordinates write $P$ for the true law. Use a reference with **the true marginal** of the tree frames, temporal roots and unused links, denoted collectively by $H$, and the WT85 Gaussian on the internal coordinates conditionally on $H$. Its divergence from the true experiment, in the direction true to reference, is $o(N)$ by (4) there and the chain rule. Moreover
$$
 \frac1N E_P\sum_{\rm boxes}V\|\Omega-I\|_{\rm F}^2=o(1).            \tag{3}
$$
The constant here can depend on $d$.

We use two consequences. For a Gaussian conditional prediction with residual covariance bounded by $c I$, the squared difference between the true and reference conditional means of the same linear variable, averaged under $P$, is at most $2c$ times the divergence. Apply the conditional entropy inequality to linear tests, optimize their coefficients and use the chain rule. Also we may couple actual and Gaussian linear face arrays, retaining $H$, with expected squared Euclidean error $o(N)$ in total. Indeed the map to all faces from whitened Gaussian coordinates is an isometry since its squared norm is $2Q_O$. For completeness transport independent standard normals successively by increasing conditional quantiles to the true whitened vector. In one dimension the entropy cost for $T(g)$ from standard normal $g$ is
$$
 E[(T(g)^2-g^2)/2-\log T'(g)]
   =\tfrac12 E|T(g)-g|^2+E[T'(g)-1-\log T'(g)] .
$$
This follows by substitution and Gaussian integration by parts. At fixed size and fixed $H$ the whitened law has bounded convex support and a continuous positive density in its interior, by the product exponential charts and an invertible linear change. Almost every successive scalar conditional density is positive and continuous inside its interval by integration, and the quantile is bounded, so integration by parts follows by truncation. Sum the bounds by the chain rule. This argument uses the conditional divergence only once per complete array. In particular any $H$-dependent bounded-operator linear map of the faces incurs $o(N)$ mean square cost. We distinguish the Gaussian copy by a superscript $g$ when necessary.

At row zero express tangent vectors in the spatial tree frame, rotating each by the adjoint of the path to its tail. It is determined by $X$. The forward half score before projection onto pins is, up to $o(N)$ squared error,
$$
             -\tfrac12 C^*M_0-F_0 ,
$$
and the backward half has $+O_{u-1}^*F_{u-1}$ in place of $-F_0$. Extend by zero across cuts. For the temporal signs see [PN65 §2](pin65.md). For a spatial face the derivative in each left multiplication direction pairs with minus the scaled imaginary part transported by the preceding factors, with the oriented incidence sign and the half weight. In the gauged box the short prefixes differ from identity by $O(l/\sqrt\beta)$ in every fixed moment. Use WT85 §1 for the linearizations and H17.3 for the unexpanded derivatives. Links touching a crossing face have fraction $O(1/l)$ and bounded second moment. Tree links also carry scores. The frame change is made **after** differentiating.

For $k=d,2d$ take as displays $X,X_k$ for a forward prediction, or $X,X_{u-k}$ for a backward one. Enlarge them by $H$. In this enlarged experiment take the specified internal $x$ rows as Euclidean coordinates under both laws, equivalently $q$ rows by invertibility of $\Pi R$ there. With $H$ they carry exactly the raw displayed information plus $H$ under the true law by the principal chart. The Gaussian coordinates can exceed that chart, so do not exponentiate them before conditioning under the reference (compare PN65 §2). Write $R_{+k}=O_0\cdots O_{k-1}$, $R_{-k}=(O_{u-k}\cdots O_{u-1})^*$. The reference prediction of the half score on a transverse mode is
$$
 L_{\pm k}=-(\lambda/2+1-a_k)q_0+b_k R_{\pm k}q_{\pm k}            \tag{4}
$$
with indices modulo $u$, and is zero longitudinally. This follows by integrating longitudinal variables and solving the length $k$ bridge with diagonal $2\cosh\omega$ and neighbours $-1$ as in PN65 §2. Given $H$, the longitudinal mixed faces are independent standard normals. The first transverse bridge residual has scalar variance $a_k$. The conditional mean comparison above applies to the linearized force since the covariance of the whole face vector is a projection and $\|C\|\le\sqrt{12}$. Hence the true prediction with the enlarged data differs from (4) on the true coordinates by $o(N)$ in mean square.

The same error order permits changing (4) to its Gaussian copy. In fact its temporal term up to sign is
$$
 (1-a_k-b_k)q_0+b_k(q_0-R_{\pm k}q_{\pm k}).
$$
The first coefficient vanishes to order $\lambda$ and $C^* M_0=\lambda q_0$ on a mode. The difference telescopes through at most $k$ projected mixed faces with orthogonal transports and orientation signs. This proves the needed bounded operator estimate for fixed $d$. It also allows deletion of the modes $\lambda\le 2\epsilon^2$ at squared cost per link $O_d(\epsilon^3)+o(1)$ by the mode count and bounded Gaussian covariance. Setting $R_{\pm k}=I$ at this step without aligning frames would give a different prediction.

## 2. Reading relative rotations from spatial rows

We show visibility without revealing $H$. We allow the first displayed row to be $U$ instead of $X$ if $U_e$ is obtained by independent left rotations with
$$
 U_e X_e^{-1}=1+\eta_e/\sqrt\beta+o_{L^a}(\beta^{-1/2})
$$
in every fixed finite moment uniformly over links, where $\eta_e$ are independent isotropic imaginary Gaussians of fixed covariance $\sigma^2 I$ independent of the experiment. The clean case has $\sigma=0$. Work in the **original** tree frames for the proof, rotating the noises there too. The Gaussian coupling can be taken independently of the noises.

For each output tail $z$, take the spatial faces oriented in directions $1,2$ in a translated cube of side $R$ (one orientation, one face per site). In each displayed row take the imaginary parts multiplied by $\sqrt\beta$ and transport to $z$ by short spatial paths in that row. Denote these three-vectors by $m_{t,z}(v)$ for the face based at $z+v$. Use the matrix
$$
  B_{k,z}=\frac1{c_k R^3}\sum_{v\in\{0,\ldots,R-1\}^3}
           m_{0,z}(v)\,m_{k,z}(v)^*,\qquad
  c_k=\int(\hat p_1^2+\hat p_2^2)
       \frac{\cosh((u/2-k)\omega)}{2\sinh\omega\,\sinh(u\omega/2)},
 \quad \hat p_i=2\sin(p_i/2) .                                    \tag{5}
$$
Here $1\le k<u$ and $c_k>0$ is finite. As a map between the two tail frames, expressed in tree coordinates, $B_{k,z}$ estimates $R_{+k}$. More precisely the fourth moment of the error averaged over sites tends to zero, first in upper joint limit and then as $R\to\infty$. Ignore sites in a fixed width rim sufficient for the paths. For the backward direction use $k=u-j$ to estimate $R_{-j}$, which differs from $R_{+(u-j)}$ in norm by $\|\Omega-I\|$.

Here are details of the averaging claim.

1. With $R$ fixed, in tree frames $m$ can be replaced by $M_t^g$, adding $C\eta$ on row zero. Indeed all paths have fixed length and their gauged links differ from identity in fixed moments by $O_R(l/\sqrt\beta)$, including on the noisy row. Expanding the extra rotations to first order adds their oriented curl. WT85 §1 and the coupling give vanishing site-averaged squared error. All scaled magnetic entries and noises have bounded moments of every fixed order under both experiments. Interpolation on the uniform random site and Hölder give the replacements also in fourth norm of the products. Constants for this step may depend on $R$.
2. Conditionally on $H$, the resulting arrays are centered Gaussian with covariance operator norm at most $1+12\sigma^2$ for distinct face slots. Wick's formula bounds each entry variance of the average in (5) by $C_{\sigma,k}/R^3$ because each sum of products of covariances is bounded by the product of two Frobenius norms, each $O_\sigma(R^{3/2})$. No spatial independence is required.
3. The conditional cross mean is unaffected by the noise. Rotate the $q$ rows by $R_{+t}$ so the only twist is the last one. For each mode the temporal inverse is that of $\lambda I$ plus the twisted cycle Laplacian. On $\lambda\ge\epsilon^2$ it differs in operator norm from the untwisted inverse by $C_\epsilon\|\Omega-I\|$, by the resolvent identity. Return to face variables with $C$ on both sides. The omitted low band has trace norm per site $O(\epsilon^3)+o(1)$ for either face cross block by its rank and the covariance bound. The sum of absolute diagonal entries is bounded by the trace norm. These bounds and (3) justify the replacement in averaged absolute error.
4. In the identity case the scalar inverse entry is the hyperbolic quotient in (5), by summing the line kernel $e^{-|n|\omega}/(2\sinh\omega)$ over images. Cut it off continuously between $\epsilon^2$ and $2\epsilon^2$ in $\lambda$. Approximate this bounded continuous function on $[0,12]$ uniformly by polynomials. The operator $C f(C^* C) C^*$ for a polynomial agrees on the diagonal with the infinite spatial lattice away from a fixed rim, by finite range. Its $12$ diagonal is the Fourier average of $(\hat p_1^2+\hat p_2^2)f(\lambda)$ by the forward difference symbol. Removing the cutoff costs $O(\epsilon^3)$ in the integral and in the limiting site average. Undoing the time rotations gives $c_k R_{+k}$ in the cross block. This proves convergence of the local mean in averaged absolute error, also after fixed translations. Means are uniformly bounded.

Combining these steps gives convergence in averaged second norm. Uniform higher moments of the averages follow by Jensen with constants independent of $R$ since the transports are isometries. This proves the fourth moment assertion.

## 3. Projection back to the actual pins

Cut (4) off smoothly near zero as in §2. Replace each coefficient of a transported $q_t$ by a polynomial of $C^*C$ applied to $C^*M_t$, approximating the cutoff coefficient divided by $\lambda$ uniformly. This costs arbitrarily little in normalized second norm, since $M$ has bounded second moment per site. The result is a fixed finite spatial stencil. In original coordinates take the corresponding scaled plaquettes transported to the output tail separately in each displayed row, then use (5) to bring the distant row to the first row. Discard a rim large enough for the stencil and the averaging paths. For fixed cutoff and polynomial, §2 and Hölder give arbitrarily small normalized squared error as $R$ grows after taking the joint upper limit. The omitted rim of the stencil costs $o(1)$ by bounded moments for fixed coefficients. These operations are polynomials in quaternion entries, including inversions by conjugation and adjoint transports. Their maximum total degree for fixed accuracy is independent of $s,\beta$. Factors of $\sqrt\beta$ are coefficients.

With $\sigma=0$ this proves that (4) is approximable using only the raw pin pair. Specifically, the true enlarged prediction has distance $o(\sqrt N)$ to the closed subspace of functions of that pair by the arbitrary-accuracy bounds. Its projection onto that subspace is the desired score $m_Y,m$ or $m_W$ by differentiation of the bridge. Thus each of these actual scores in tree coordinates differs from the corresponding (4) by $o(\sqrt N)$ in second norm. For $m$ use just the opposite pin and $X$ throughout its own projection. This last restriction prevents inserting an extra middle pin into that longer bridge.

On the Gaussian copy $L_{+d}+L_{-2d}$ is the score of $q_0$ given $q_d,q_{2d}$, holding $H$ fixed. Its covariance per transverse colour is the conditional precision $P_d$, since the two adjacent arcs have lengths $d,2d$. Also $L_{+d}-L_{+2d}$ is the change of the forward prediction when adding $q_d$ to $q_0,q_{2d}$. Its variance is $a_{2d}-a_d$ by nested projection. The true opposite score can use either direction by reflection. There are three colours, two bulk transverse modes and $N=3s^3$ links. Riemann summation and CT85 give (1). A polynomial of total degree $m$ costs at most $12m+m(m+2)$ for $\beta\ge1$. Apply the clean approximations to $p,r$ for finitely many $d$, and use the zero predictor with CT85 (1) for the remaining $d$. This proves (2).

For later use, with $\sigma>0$ the very same construction for the **sum** $L_{+d}+L_{-2d}$ approximates in tree frames
$$
 f(C^* C)\big[L_{+d}+L_{-2d}-P_d(C^* C)\Pi\eta\big]              \tag{6}
$$
for any continuous $f$ on $[0,12]$, to arbitrary normalized accuracy from $U,Y,Z$. Here the first two terms use clean coordinates, and one can use their Gaussian copies. Indeed replacing $M_0$ by $M_0+C\eta$ adds precisely the displayed filtered term on the retained modes. Noise deleted at low frequencies costs $O_{d,\sigma,f}(\epsilon^3)+o(1)$. Output frames in (6) are for analysis only. The estimator in (5) and the local stencil use the displayed links throughout.
