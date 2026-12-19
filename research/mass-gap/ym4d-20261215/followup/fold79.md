# FD79. The entropy cost of copying only a prefix

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Input fa6448cac2. Working argument using [OpenAI's two-slab draft][two] (708)–(710), (721)–(724) and (747)–(749), at the revision in the [prior search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round79.md). These inputs and the argument require independent checks. No framework premise.

Take any translation-invariant Gibbs probability $\eta$ for ordinary isotropic pure Wilson SU(2) on the four-dimensional infinite lattice. Probability Haar, log weight $\beta$ times the sum of plaquette half traces, $0<\beta<\infty$. In fine units let $X_i$ denote the full spatial plane and $W_i$ the closed strip from 0 to $i$, including all intervening time links. Write $K$ for the positive self-adjoint Markov contraction on one plane in (710), $J(j)=J_\eta(j)$ for the mutual information per spatial base of $X=X_0,Y=X_j$ and $a(n)$ for the spatial limit of log trace of the period-$n$ transfer normalized in leading powers, per spatial base. Write
$$
 d(j)=a(2j)-J(j),\qquad b_k(j)=J(j-k)-J(j),\qquad 1\le k<j.
$$
At $j\ge2$ the following test works for **both** $d(j)$ and $b_1(j)$. For every finite $E>0$,
$$
 \mathbf1_{[e^{-E},1)}(K)\ne0\quad\Longrightarrow\quad
 \liminf_{j\to\infty}\min\{d(j),b_1(j)\}^{1/(2j)}\ge e^{-E}.       \tag{1}
$$
No maximization over states, shrinking lattice spacing or assumption of simplicity. In particular an exponential upper on either quantity along a subsequence would control all strictly positive finite energies in that state. The prefactors below depend on the test and coupling.

## 1. Two relative entropies

Fix $j$. In a spatial cube $D$ of side $L$, take positive links according to their bases as in (721). Draw the endpoints jointly from $\eta$, then two conditionally independent interiors of $W_{j,D}$ from the actual law given these **finite** endpoints. Keep the first strip. Reverse the second in time, inverting normal links. Either keep it all and close the circle, or keep just the first $k$ steps from $X$ of the second draw, extending to negative time. The latter construction forgets its connection to $Y$ in the geometry only. Denote the trial laws by $R_c,R_k$.

Use as reference $Q_c$ the ordinary period-$2j$ law on the spatial torus. For the open trial use the spatially periodic open Wilson weight from $-k$ to $j$, with half spatial weights at its ends, divided by $\lambda_0(D)^{j+k}$ and multiplied by
$\sqrt{\pi_D(X_{-k})\pi_D(Y)}$, with $\lambda_0$ the leading transfer eigenvalue and $\pi_D$ the true marginal density of $X_D$. This $Q_k$ has mass at most one by the operator norm bound, as in (748). Use $D(R\Vert Q)=E_R\log(dR/dQ)$ also for this reference. Then
$$
 \lim_{L\to\infty} L^{-3} D(R_c\Vert Q_c)=d(j),\qquad
 \lim_{L\to\infty} L^{-3} D(R_k\Vert Q_k)=b_k(j).                  \tag{2}
$$
Indeed the closed computation is exactly the entropy and action calculation in (721), retaining the difference as in (749). For the open one the entropy relative to probability Haar is
$$
 H(W_{j,D})+H(W_{k,D})-H(X_D)
       - I(W_{k,D}\setminus X_D\,;Y_D\mid X_D).
$$
Here and below $H$ denotes negative divergence to product Haar. The conditional information divided by $L^3$ tends to $J(j-k)-J(j)$. To see this, write it as $I(W_{k,D};Y_D)-I(X_D;Y_D)$. In the first term condition $Y_D$ on the whole strip using (723) **after** passing to the entropy rate. By (708) the whole strip then reduces to $X_k$. This avoids assuming that the finite truncations are Markov.

Let $e$ denote the expected log score per site, $h_4$ the bulk entropy rate. By (724) the displayed entropy divided by $L^3$ tends to $h_3(X)+(j+k)h_4-b_k(j)$. The mean log reference density divided by $L^3$ tends to $-h_3(X)+(j+k)(e-f_{\beta,\infty})$. Each arc keeps its actual marginal, the two end factors contribute $-H(X_D)$ in sum, and only $O((j+k)L^2)$ plaquettes cross spatial seams. Use $f_{\beta,\infty}=h_4+e$ as there. This proves (2).

## 2. A local test that allows an arbitrarily large distant reading

Transport the adjacent spatial links into the frame of $X$ along the single time step on each side, writing $A,C$ for the future and past rows there. On the trial these are the two forward steps out of $X$. Fix a finite set $S$ of spatial links at zero. With all other variables fixed, the reference density in $x=X_S$ is proportional to
$$
 k_A(x) k_C(x),\qquad
 k_A(x)=D_S(x)\exp\{\beta\textstyle\sum_{e\in S}x_e\cdot A_e\},
$$
where $D_S$ is the exponential of half the spatial score meeting $S$. The dot is the real four-coordinate quaternion product pairing. This formula holds also under the infinite Gibbs law given the remaining links. For any bounded real continuous integral kernel $L(x,v)$ with product Haar integration, allowed to depend on finitely many other links of $X$, put
$$
 H_L(X,A)=\frac{(Lk_A)(x)}{k_A(x)},\qquad
 T=H_L(X,A)-H_{L^*}(X,C),\qquad O=H_L(X,A)-H_L(X,C).
$$
The transpose interchanges $x,v$ keeping the other links fixed. The conditional mean of $T$ vanishes by transposition. Finite sums are allowed. Under either trial and for any bounded local $g(Y)$, away from the seams,
$$
 E_R[Tg(Y)] = E_\eta[(H_L(X,A)-H_{L^*}(X,A))g(Y)]
            = E_\eta[O g(Y)].                                      \tag{3}
$$
The first equality uses the two marginal laws with the same $Y$. The second uses transposition in the true law with $A,C$ exchanged.

Pack copies at a fixed spacing so no spatial plaquette touches two active sets and no other starting links of one test are varied by another. Given the complement under $Q$, the active sets are independent. All $g_i(Y)$ are then fixed, even with overlapping supports. If $|T|\le M$, the exponential moment of
$\sum_i(tT_i g_i-t^2 M^2 g_i^2/2)$ is at most one by the conditional bounded-variable inequality (bound the second derivative of the log moment by $M^2$ before scaling). This holds for a subprobability too. Use the entropy inequality, (2) and (3), taking $L$ to infinity for each fixed support. The packing density $\rho>0$ is independent of $g$ since its support costs only a boundary layer. Taking $g$ to be the conditional mean of $O$ given successively larger boxes of $Y$, and optimizing in $t$, gives
$$
 \min\{d(j),b_k(j)\}\ \ge\
 \frac{\rho}{2M^2}\|E_\eta(O\mid Y)\|_2^2
 =\frac{\rho}{2M^2}\|K^{j-1}v\|_2^2,\qquad
 v=E_\eta(O\mid X_1).                                               \tag{4}
$$
Identify plane coordinates by translation. The last equality uses (708). In particular the exponent applies to the square of the prediction with no extra square-root loss.

## 3. Scope of the test

For $H(X,A)=f(A)$ with $f$ continuous local gauge invariant, $O=f(X_1)-f(X_{-1})$ and $v=(I-K^2)f$. Every nonzero projection in (1) sees some such $v$. Indeed continuous cylinders are dense, and the range of $K$ is invariant under local gauges of the output by the Gibbs rule, so one can average the cylinder over its vertices. The factor $1-K^2$ loses no projection strictly below one.

Approximate this $H$ uniformly by the $H_L$ as in [DE64 §2](detect64.md). In detail, absorb $D_S(x)/D_S(v)$ into the kernel. After extracting the common factor $\exp(-\beta x\cdot A_S)$ the exponentials $\exp(\beta v\cdot A_S)$ span a dense subspace in the $A_S$ variable. A signed measure annihilating them has zero quadratic form for that exponential kernel. Expanding in positive tensor powers forces all polynomial moments to vanish. Approximate point parameters by fixed continuous densities and take products with continuous coefficients in $X$. Conditional expectation contracts the error, hence one fixed finite sum has positive squared spectral weight on $[e^{-E},1)$. Insert that weight into (4) to get (1).

These changes do not price an invariant component. In fact the projection of every such $v$ onto $\ker(1-K)$ is zero. An invariant row function agrees on consecutive rows in second norm, so pair it at $X_0$ and use time reflection. This is the precise limitation of (4) for a possible constant residual. There is no lower bound on a fraction of $a(2j)$ here.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
