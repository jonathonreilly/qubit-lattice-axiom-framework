# RS75. A flat clean spectrum can acquire an extensive noisy moment difference

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on the supplied Wilson action. No framework axiom, empirical input, independent check or standing claim.

This is a test of the restart in [CP75 (4)](period75.md). It uses **a different transfer**, with positive gauge-invariant kernels and independent round heat on SU(2) links. The interactions through a common label are nonlocal in space. It does not refute a Wilson estimate.

## 1. What a restart must exclude

Write $z_k(u)=(\log Z_k(u))/N$ as in CP75, heating just the second pin. Thus $\xi_2(u)=z_3(u)-2z_2(u)$, and $-z_2(0)=D_B/N$. For the Wilson transfer itself, CP75 (4) and the last part of [FR62 §2](force62.md) imply, at $\beta\ge2$ and $T\ge t_0$,
$$
 \frac{D_B}N\le
 C\beta\left(\sqrt{T\int_0^T\xi_2(u)\,du}+\int_0^T\xi_2(u)\,du\right)
       +C e^{-24T}(\beta^{-2}+e^{-cs}).                          \tag{1}
$$
Use Cauchy–Schwarz in the derivative estimate and integrate the FR62 tail. Thus at fixed such coupling any positive volume-first residual forces a positive integrated noisy difference for all sufficiently large fixed $T$, even though $\xi_2(0)$ tends to zero. One cannot use just convexity of the clean log trace to rule this out.

Here is a family with $N$ growing and, at **every fixed** even $B\ge4$,
$$
 -z_2(0)\longrightarrow r/m>0,\qquad \xi_2(0)\longrightarrow0,
 \qquad \liminf_{N\to\infty}\inf_{u\in I}\xi_2(u)>0               \tag{2}
$$
on a nondegenerate interval $I$ independent of $B,N$. The constants $r>0$ and even loop length $m\ge4$ are fixed in the spatial limit. The interval can be placed inside $(0,\tau)$ for any prescribed $\tau>0$ by choosing $m$ large enough. The same phenomenon holds with independent marked erasures. All log likelihood moment bounds used to obtain CP75 (4) hold with absolute constants for the hidden channels in this family. Thus these inputs alone do not give a vanishing first increment at every new starting time in a short interval.

## 2. A positive transfer and the sharp side

**Prior construction.** The product of loop amplitudes and sum over a common label below use the same construction as [FL64 §4](flow64.md), which credits [SM35 §5](smoothing35.md). FL64 used disjoint squares to separate the endpoint from the later four-row integral. Here the additional features are a two-sided distance window, varying loop length with amplitude scaled to preserve the moment constants, and explicit control of the **second and third** noisy cyclic moments after smoothing only one side. In particular the log affinity gain at $u\asymp1/m$ in §3 is at least a constant times $r/m=10^{-5}/m^2$ per link after taking the spatial limit. This rules out a uniform $o(u^2)$ small-noise bound from just those inputs as $m$ increases.

Use $n$ disjoint loops of length $m$, $N=mn$ independent Haar links as the reference on a row. Let $w=\tfrac12\operatorname{ReTr}$ of one loop holonomy. Its Haar mean is zero, $|w|\le1$, and its distribution is symmetric. Take $\alpha=m^{-1/2}\le1/2$, put $f_\pm=\sqrt{1\pm\alpha w}$ and
$$
              a_0=\int f_+ f_- \in(0,1).
$$
Under Haar the product is Haar and $\int w^2=1/4$ by the sphere representation. Thus $1/(8m)\le1-a_0\le1/(4m)$ by $v/2\le1-\sqrt{1-v}\le v$ for $0\le v\le1$. Choose $M=\lfloor e^{rn}\rfloor$ strings of $n$ signs with every two distinct strings at Hamming distance between $0.49 n$ and $0.51 n$. This is possible for all sufficiently large $n$ and $r=10^{-5}/m$. For independent strings the two tails together are bounded by $2\exp[-2(0.01)^2 n]$ from the exponential moment of a fair sign and $\cosh v\le e^{v^2/2}$. Apply the union bound over pairs, also excluding repetitions. This choice also gives $0.49|\log a_0|>20r$.

For string $i$ let $F_i$ be the product of its $n$ functions $f_{\pm}$ on the loops. Take as one-step kernel
$$
               T(x,y)=\sum_{i=1}^M F_i(x)F_i(y).
$$
It is smooth, strictly positive pointwise, symmetric positive semidefinite and gauge invariant at either end. The Gram matrix $G$ of these unit vectors has diagonal one, off-diagonal $a_0^{d_{il}}$ with $d_{il}$ the distance, so $\|G-I\|\le e^{-19rn}$. Its eigenvalues are the nonzero spectrum of $T$. In particular for fixed $B$,
$\operatorname{Tr} T^B=M(1+O_B(e^{-19rn}))$ and all the clean moment limits in (2) follow immediately. One takes the spatial limit before increasing $B$.

For clarity the likelihood bounds are uniform even as $m$ changes. Expanding the pointwise square of $T^{B/2}$ shows the pin density is a positive mixture of products of normalized loop densities proportional to $f_\sigma f_{\sigma'}$ on either side. This uses entrywise nonnegativity of $G^{B/2-1}$. In each such component the heat derivative on one loop is $m$ times the one-holonomy Laplacian, since multiplication by fixed group elements and inversion are isometries. The one-holonomy density has all derivatives of orders one and two bounded by $C\alpha$ and is bounded away from zero by an absolute constant. The sum of heat generators on one loop divided by its density is therefore bounded by $Cm\alpha=C\sqrt m$ with mean zero. For hidden replacement each jump contributes at most $C\alpha$ by the density oscillation, giving the same total. The centered bounded-variable estimate and independence of loops give (2) of [NS75](noise75.md) with cost $C n m\lambda^2=C N\lambda^2$ for all real $\lambda$. Its proof of the finite moment and projection then gives $C N q(q-1)t^2$ even after forgetting the component label. This gives CP75 (4) with absolute $b$ and no cap on $qt$ for either hidden channel.

## 3. Heat and erasure on the other side

Apply the channel only to $y$. Let $Q_i$ be the resulting density from $F_i^2$, with the independent mask included in the reference in the erasure experiment. Each $Q_i$ is still a product. In the heat experiment a single factor is $1\pm\alpha e^{-3mu}w$, since each link contributes eigenvalue $-3$. In the erasure experiment a missing link makes the surviving marginal on its loop uniform, and with probability $(1-\epsilon)^m$ all are kept. Hence the Gram matrix $B_u$ of $\sqrt{Q_i}$ has entries $a(u)^{d_{il}}$, with
$$
 a(u)=\int\sqrt{1-\alpha^2 e^{-6mu}w^2}
 \quad\text{or}\quad
 a(u)=1-e^{-mu}(1-a_0),\qquad u=-\log(1-\epsilon)
$$
in the respective experiments. Both affinities increase continuously and strictly from $a_0$ to one as $mu$ goes from zero to infinity.

The noisy square root $H_u$ can be replaced, for these moments, by the kernel
$$
                J_u(x,y)=M^{-1/2}\sum_i F_i(x)\sqrt{Q_i(y)} .
$$
Here is an error estimate that accounts for the small sizes of the moments. Before noise the numerator of the pair density contains $\sum_i F_i^2(x)F_i^2(y)$ as a nonnegative subsum, since the diagonal of $G^{B/2-1}$ is at least one. The integrated excess relative to $M$ is $O_B(e^{-19rn})$ by the trace estimate. Thus after normalization and processing the pair density differs in $L^1$ by $O_B(e^{-19rn})$ from $M^{-1}\sum_i F_i^2 Q_i$. The square $J_u^2$ differs from the latter by nonnegative cross terms of integral at most $M^{-1}\sum_{i\ne l}G_{il}\le e^{-19rn}$, using sharp-side overlaps only. Consequently $\|H_u-J_u\|_{\rm HS}=O_B(e^{-19rn/2})$, uniformly in $u$. Replacing the $2k$ factors in the trace one by one costs $O_{B,k}(e^{-19rn/2})$ by the Hilbert–Schmidt inequality and bounded norms. For $J_u$ the trace equals
$M^{-k}\operatorname{Tr}(B_u^{1/2}G B_u^{1/2})^k$. The positive matrix lies between $(1\pm e^{-19rn})B_u$ in the order of quadratic forms. Eigenvalue comparison gives the corresponding trace bounds with factors raised to $k$. In particular, for $k=2,3$,
$$
           Z_k(u)=(1+o(1)) M^{-k}\operatorname{Tr} B_u^k,          \tag{3}
$$
uniformly, since the diagonal terms alone on the right give $M^{1-k}$.

Set $h=-\tfrac12\log a(u)$ and use the interval $I$ on which $0.38r\le h\le0.42r$. The endpoints are between positive absolute multiples of $1/m$. Indeed $1-a(u)$ lies between $e^{-6mu}/(8m)$ and $e^{-6mu}/(4m)$ for heat and between $e^{-mu}/(8m)$ and $e^{-mu}/(4m)$ for erasure, and $1-a\le-\log a\le2(1-a)$ here. Every off-diagonal entry lies between $e^{-1.02hn}$ and $e^{-0.98hn}$. For $k=2$ the normalized log per **loop** of (3) lies between $-2(1.02)h-o(1)$ and $-2(0.98)h+o(1)$, by summing distinct pairs and bounding the diagonal by $1/M$. For $k=3$ it lies between $-3(1.02)h-o(1)$ and $-3(0.98)h+o(1)$. Indeed all distinct triples give the lower bound, while the repeated-index contributions are at most $M^{-2}+3M^{-1}e^{-2(0.98)hn}$, negligible throughout $I$. Thus
$$
   m\xi_2(u)\ge [4(0.98)-3(1.02)]h-o(1)=0.86 h-o(1).
$$
This proves (2). Also $-m z_2(u)\le 2(1.02)(0.42)r+o(1)<0.86r$ on $I$. A strictly positive fraction of the initial log cost has already been lost there. The derivative estimate alone permits such a loss.

The model uses many nonlocal choices of the whole pattern on every transfer step. Neither the local four-dimensional Gibbs rule nor the absence of a detectable persistent local label has been shown for it. It tests a spectral substitution and the use of the likelihood moment alone. The small-noise estimates on the actual Wilson measure stand separately.
