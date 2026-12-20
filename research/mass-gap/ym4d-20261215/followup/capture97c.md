# CP97c. Exponentially small escape from the common Wilson rows

20 December 2026 UTC. Working argument from [18996ad](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/18996ad551f28bc908628a6925c0d64f74cc857c). It uses the deterministic geometry, Gaussian comparison and cost absorption of [TW97b §§1–5, 8–9](improved97b.md). Independent verification open. No empirical or framework input.

Use the ordinary isotropic four-dimensional pure SU(2) Wilson model with probability Haar, spacing $a$ arbitrary, action $\beta\sum_p|1-U_p|^2/2$. Write $V=s^3$, $N=3V$, $\beta$ sufficiently large, $V\ge\beta$, $K=\lfloor c_0\beta^{1/3}\rfloor$ with $c_0$ small as in TW97b. On a spatial row let $Y$ be the spatial action without $\beta$, $M=e^{-\beta Y/2}$ and
$$
 A(x,y)=M(x)e^{-\beta|x-y|^2/2}M(y),\qquad R=PA/\lambda,
 \quad \lambda=\|A\|.
$$
The norm in the exponent uses all real quaternion coordinates. $P$ is the vertex gauge projection, commuting with $A$. The strictly positive simple Perron vector $\psi$ of $A$ is invariant. Both transfers are positive semidefinite. Put $Z_B=\operatorname{Tr}R^B$, $D_B=Z_B-1$ and $r_1=\|R|_{\psi^\perp}\|$.

Use the [TG97b](thermal97b.md) set $G$ with absolute constants enlarged once. A row belongs to $G$ if some path in temporal gauge of length at most $K$ has scaled action at most $CV$, including half spatial weights at its ends, and ends at $Y\le CV/K^4$. The set is closed and gauge-invariant. With $Q=1_{G^c}$ the estimates are
$$
 \boxed{\|Q R^K\|\le e^{-VK/\beta}.}                                  \tag{1}
$$
For sufficiently large absolute $C_1$, $V\ge C_1\beta$, and **all** integers $B\ge C_1\beta$,
$$
 \boxed{\operatorname{Tr}(Q R^B)\le e^{-VK/\beta} Z_B,\qquad
 \operatorname{Tr}(Q(R^B-|\psi\rangle\langle\psi|))
       \le e^{-VK/\beta}D_B.}                                         \tag{2}
$$
In particular the second error is relative even for arbitrarily small excited heat. Neither estimate is a loss of correlation on the good rows themselves.

## 1. A normalized path with arbitrary extremizing ends

Suppose $I=\|Q R^K\|>e^{-t}$ with $t=VK/\beta$. By compactness and positivity of the kernel take nonnegative invariant Haar-unit left and right singular vectors $f,g$, so $Q R^K g=I f$ and $R^K f=I g$. On paths $X_0,\dots,X_K$ use the probability density
$$
 p=\frac{f(X_0)g(X_K)}{I\lambda^K}\prod_{j=1}^K A(X_{j-1},X_j).
$$
The absence of intermediate gauge projections is exact on invariant ends. The endpoint marginals are $f^2,g^2$. Write $H$ for the scaled path action and $\mathcal H$ for entropy relative to product Haar, negative divergence. Direct substitution gives
$$
 \mathcal H(X_{1:K}\mid X_0)-E H
 = K\log\lambda+\log I
       +\tfrac12\left(\int f^2\log f^2-\int g^2\log g^2\right)
 \ge K\log\lambda-CV.                                                 \tag{3}
$$

Here is the cancellation in the last bound. Put $b=(2\pi^2)^{-1}\beta^{-3/2}$. As in TW97b §8.4,
$$
 R^2(x,x)\le e^{CV} b^{-(N-V+1)}e^{-\beta Y(x)}.
$$
Indeed bound the one-step kernel by $(Cb)^{V-1}M(x)$ by integrating the terminal gauges along a spanning tree, and its row integral by $(Cb)^N M(x)$ by dropping the terminal magnetic term. Use $\lambda\ge(cb)^N e^{-CV}$. The two singular equations and contraction give $f^2,g^2\le e^{2t}R^2(x,x)$. In particular the last entropy integral in (3) is at most $-(N-V+1)\log b+CV$. Also
$$
 \int e^{\beta Y/2}f^2\le e^{CV}b^{-(N-V+1)}(Cb)^{2V-2}\le e^{C'V}.
$$
For the spatial integral retain $2V-2$ triangular plaquettes of [H17](heat17.md) in dimension three, each integrated against independent Haar reference. The three unmatched powers of $b$ cost $O(\log\beta)$. Hence $\beta E Y(X_0)\le CV$. Nonnegative divergence of $f^2$ from normalized $e^{-\beta Y/2}$ gives the lower $-(2V-2)\log b-CV$ for the first entropy integral. This proves (3). Boundedness at fixed geometry suffices at zeros by $0\log0=0$.

## 2. Simultaneous displacement control without a stationary chain

For any deterministic array of real vectors $u_j$,
$$
 E_p\exp\bigg(\sqrt\beta\sum_j u_j\cdot(X_j-X_{j-1})\bigg)
       \le \exp\bigg(t+\frac12\sum_j |u_j|^2\bigg).                  \tag{4}
$$
Complete each temporal square. The shifted kernel with displacement $u_j/\sqrt\beta$ has norm at most $\lambda$. In fact $A=L^* L$ for the ambient Gaussian kernel $L(z,x)=c M(x)e^{-\beta |z-x|^2}$ with $c$ chosen by Gaussian integration. A shift inserts a unitary translation between $L^*$ and $L$. Multiply the operator norms and divide by the true path integral. The shifts need not preserve gauge invariance. Inserting an independent normalization at each step would lose (4).

For each $1\le j\le K$ set $a_e=\beta|X_{j,e}-X_{0,e}|^2$ and sort in decreasing order $a_{(m)}$. With probability at least $1-e^{-v}$, $v\ge0$, simultaneously in $1\le m\le N$ at this $j$,
$$
 a_{(m)}\le \min\{4\beta,\ C K [\log(eN/m)+(t+v)/m]\}.
$$
Indeed for an $m$-set use a half-net of its real $4m$-sphere of size $\le5^{4m}$ by volume packing. A projected length $l$ in the scaled displacement has upper tail $e^{t-l^2/(2j)}$ by using the same coefficient up to $j$ in (4). A norm at least $\sqrt{m a_{(m)}}$ has some projection at least half as large. Union over $\binom Nm$ sets, reserving a summable $e^{-2m}$ for the last union. Squaring and summing the bounds costs
$$
 C V K^2+C\sum_m \min(\beta^2,K^2t^2/m^2)+C K^2v^2
 \le C(V K^2+\beta K t+K^2v^2).
$$
Split the sum at $Kt/\beta$ and use $\sum_{m\le N}\log^2(eN/m)\le CN$. Integrating the tail and using the value of $t$ gives
$$
                  E\sum_e a_e^2\le CVK^2.                            \tag{5}
$$
This tolerates concentrated exceptional displacements. A separate bound with the prefactor $e^t$ on each link would not.

## 3. Use of the path estimate

Apply TW97b §§4–5 at length $K$, with the initial gauge chosen using only $X_0$. The bounds in that proof need only the **sum** in (5). To spell out the substitution, let $z$ be the principal scaled logarithms relative to $X_0$, $m=E[z\mid X_0]$, $y=z-m$, $B_j=X_0$, and $D$ the averaged conditional divergence of $y$ from the free-terminal Gaussian of precision $L_B^*L_B$ there. Use $Q_B$ for the squared affine face action there. Simultaneous vertex rotations preserve every chord. The fourth powers of $z,m,y$ sum in expectation to $O(VK^3)$ over the block by (5), Jensen and angle versus chord. This includes any bounded multiplicity of links from incident faces. All conditional entropies are finite in the averaged identities since exponential-chart log Jacobians are Haar-integrable and the original density is bounded at each fixed geometry.

The entropy upper and (3) give
$$
 K\log\lambda-CV\le E F(B)-D-E Q_B(m)+E[Q_B(z)-H].
$$
The fourth-power errors in TW97b (11) now cost $CVK^3/\beta$. In the three-column and two-column rotations the squared norm of each bilinear face vector is at most $CVK^3$ in expectation by the same sum and the Gaussian variance bound $K$. Thus each divergence term costs $C\sqrt{DVK^3/\beta}$. The mixed Gaussian contraction (6) there costs at most $C\beta^{-1/2}E\sum|m_{j,e}|\le CV\sqrt{K^3/\beta}$. The affine mean cross term uses half $E Q_B(m)$ and the squared remainder. After absorption,
$$
 H_*:= E H(\exp(m/\sqrt\beta) X_0)
       \le CV+C K^2 E w(X_0).
$$
Here the initial row is unchanged, $w$ is the minimum squared link distance to identity over gauges, and we used TW97b (5), (8), (18). The pathwise middle-row and gauge bound TW97b (9.1) gives
$$
 K^2 E w(X_0)\le CV+C\sqrt{(K^3/\beta)V H_*}+C(K^3/\beta)H_*.
$$
For small fixed $c_0$ this gives $H_*\le CV$. Markov's inequality and averaging over middle times give positive probability for a prefix of action $\le C'V$ reaching $Y\le C'V/(\beta K)\le C'V/K^4$. This contradicts $X_0$ supported on $G^c$ once the absolute constants defining $G$ are fixed large enough. This proves (1).

## 4. A polynomial insertion and the full excited trace

We need a lower bound on $r_1$ uniform in the side and large coupling. The following direct calculation avoids a restriction $V\gg\beta^2$. For any invariant restriction of a real ambient polynomial $F$ let $u=F\psi$, and write $q(x,y)=\psi(x)A(x,y)\psi(y)/\lambda$. Then
$$
 \|u\|^4\le \langle u,Ru\rangle
 \sum_{\alpha}\frac{\beta^{-|\alpha|}}{\alpha!}
       E_q[\partial^\alpha F(x)\partial^\alpha F(y)].                \tag{6}
$$
Indeed take the real Hilbert space feature
$\Phi(x)=e^{-\beta N/2}\bigoplus_{n\ge0}\beta^{n/2} x^{\otimes n}/\sqrt{n!}$.
Its kernel $e^{\beta x\cdot y-\beta N}$ is the temporal kernel on rows. Use this bilinear-exponent extension when differentiating off the spheres. All differentiated series converge on compact sets. Put
$$
 b_u=\int M(x)u(x)\Phi(x)\,dx,\qquad
 v_F=\int M(y)\psi(y) F(\beta^{-1}\partial_y)\Phi(y)\,dy.
$$
We have $\|b_u\|^2=\lambda\langle u,Ru\rangle$ and $\langle b_u,v_F\rangle=\lambda\|u\|^2$ by the eigenvector equation. Acting first on $y$ inserts $F(x)$, and applying the other copy on $x$ by Leibniz gives exactly the sum in (6) for $\|v_F\|^2/\lambda$. This proves (6) by Cauchy. The multi-index corrections are paid even for a polynomial whose restriction is constant.

Take $F=|1-U_p|^2/2$ centered under $\psi^2$, for one elementary spatial plaquette, using quaternion conjugation for all reversals. For this **squared chord extension**, the sum of squares of first derivatives is at most $C |1-U_p|^2$ on the row manifold. All higher derivatives are bounded with only absolutely many nonzero entries. By [H17.3](heat17.md), $E_{\psi^2}|1-U_p|^4\le C/\beta^2$ by first letting the circle period tend to infinity at fixed side. Thus the sum in (6) is at most $C/\beta^2$ by Cauchy and the equal marginals of $q$.

Also $\|u\|^2\ge c/\beta^2$. In a finite circle condition one of the four links on all others. The uncentered chord action on the sphere is one minus a unit linear functional of this link, whose conditional density is proportional to $e^{\kappa x_1}$ in suitable axes with $0\le\kappa\le6\beta$. Each unit linear functional has variance at least $c/(1+\kappa)^2$. For $\kappa\le4$ compare to Haar. Otherwise $w=\kappa(1-x_1)$ has density proportional to $e^{-w}\sqrt{w(2-w/\kappa)}$ on $[0,2\kappa]$, giving constant positive mass to each of $[1/4,1/2]$ and $[1,3/2]$. This bounds the axial variance below, and each transverse variance is $E(1-x_1^2)/3$. Covariances vanish by symmetry. Average the conditional variance and take the same period limit. Now (6) implies $r_1\ge c>0$. This is a lower on a transfer eigenvalue, hence an **upper** on its lattice energy.

For the trace estimate, $Z_2\le e^{CV}$ by integrating the diagonal bound and triangular comparison of §1. By (1), summing over the excited orthonormal eigenvectors,
$$
 \operatorname{Tr}(Q(R^B-|\psi\rangle\langle\psi|))
       \le e^{-2t}D_{B-2K}
       \le e^{-2t} D_B (D_2/D_B)^{2K/(B-2)}.
$$
The second inequality is log convexity. Since $D_B\ge c^B$, the last power costs at most $\exp(CVK/B+CK)\le e^t$ under the hypotheses of (2). The vacuum leaks at most $e^{-2t}$. This proves (2) at the original period for every multiplicity.

## 5. Restrict both ends before exchanging independent arcs

For $B$ even as in (2), write $H=R^{B/2}$, $L=1_G$, $U=LHL$, $S=\operatorname{Tr}U^2$, $p=\operatorname{Tr}H^4/Z_B^2$ and $p_G=\operatorname{Tr}U^4/S^2$. These last two numbers are affinities for exchanging the second endpoints in two independent opposite-pair records, respectively with no conditioning and with **each pair** conditioned to lie in $G\times G$. For example the latter uses density $U(x,y)^2/S$ and the square root of the swapped-to-original likelihood ratio. Its mean is $p_G$ by cyclic integration. Equivalently, sample the equal mixture of original and swapped assignments and average the bounded score $2\sqrt{ab}/(a+b)$ for their two joint densities $a,b$. Computing this score needs integrated kernels. Conditional on the two records it does not involve four independent arcs with unrelated pins.

With $\epsilon=e^{-t}$, we have
$$
 S\ge(1-2\epsilon)Z_B,\qquad
 \frac{p_G}p=1+O(\epsilon),\qquad
 \boxed{\frac{1-p_G}{1-p}=1+O(\epsilon).}                          \tag{7}
$$
Indeed the squared norm loses at most twice the single-end trace in (2). For the fourth power, $U$ has the positive eigenvalues of $H^{1/2}L H^{1/2}$. On an eigenbasis of $H$, the diagonal entries of this latter operator are $r_i^{B/2}(1-q_i)$, with $q_i=\|Qv_i\|^2$. Sum Jensen's fourth-power inequality over that basis and use (2) at $2B$ to get at least $(1-4\epsilon)Z_{2B}$. The matching upper follows by contraction or min-max.

To check tiny defects use the exterior square. Put $w_i=r_i^B$, $w_0=1$, $W=\sum_{i<j}w_i w_j$. Then
$$
 \tfrac12 S^2(1-p_G)=\|\wedge^2 U\|_{HS}^2
 \ge\sum_{i<j}w_iw_j\|Lv_i\wedge Lv_j\|^4 .
$$
Expand in positive rank-one terms for $\wedge^2 U$, dropping nonnegative cross terms. The fourth power is at least $1-2(q_i+q_j)$ by the two-dimensional Gram determinant, with the bound trivial when negative. The resulting loss is at most
$$
 2 q_0 D_B+2 Z_B\sum_{i>0}q_iw_i\le 4\epsilon Z_B D_B\le 8\epsilon W
$$
since $2W=Z_B^2-Z_{2B}\ge Z_B D_B$. The upper on the same exterior norm squared is $W$ by contraction. Dividing proves (7).

Thus $-\log p_G=(1+O(\epsilon))(-\log p)$, using the defect estimate for $p$ near one, and $G_B:=\log Z_B\le-\log p\le2G_B$. Independent rejection to generate a retained pair from exact circles costs at most $(1-2\epsilon)^{-1}$ trials on average. For $m$ independent pairs the probability of retaining the entire batch in one attempt is at least $(1-2\epsilon)^m$. To estimate a defect $d=1-p_G>0$ by the bounded mixture score, $1/(\eta\delta^2d)$ independent trials rounded up suffice for relative tolerance $\delta$ and failure probability $\eta$ by Chebyshev. The same statement holds for the affinity itself replacing $d$ by $p_G$. No polynomial bound on exact generation, membership in $G$ or evaluation of the score follows.

## 6. Decision and tests

In a joint limit with $a\to0$, $L_{\rm phys}=as\to\infty$, $aB\sim C_*\log L_{\rm phys}$ and the two lower size conditions in (2), the escape error tends to zero. It does so also relative to a defect exponentially small in $aB$, without an additional inequality between $aB$ and $V K/\beta$. A bound $1-p_G\le C e^{-g aB}$ with fixed $g>0$ would give $r_1^B\le D_B\le (1-p)/p$ and hence physical energy at least $g-o(1)$ for **every** normalized survivor at every wait. A bound $-\log p_G\le L_{\rm phys}^{\eta+o(1)}$, $0\le\eta<1$, would give [GA30.5](activation30.md#limits-and-discrimination) with its separate matching hypotheses.

The projection can itself be perfect in a gapped or gapless comparison. With $G$ all rows and one excited energy $m$, $p=(1+e^{-2maB})/(1+e^{-maB})^2$. A fixed positive $m$ passes the small-defect test, $m=L_{\rm phys}^{-2}$ fails it but passes the weaker log test, and the nonzero massless Bose cube of GA30 fails both. No vacuum simplicity in a limiting construction follows from (1). The edge and nontrivial matching remain open. Keep both-end conditioning for comparisons of the two kernels. A proposed lower must preserve an arithmetic mean over independently drawn pairs and the same pins through the local substitutions. The open estimate is on those retained pairs, even though arbitrarily rare support outside them can now be controlled. Further improvements of the escape exponent alone would not address it.

Searches on main and open PRs for “Gaussian domination Wilson transfer” and “thermal endpoint concentration” returned no hits. Searched the working handoff and compared [CR59](critic59.md), [RT76](rate76.md), [BR27](bridge27.md) and TW97b. For background compare Marek Biskup, [Reflection positivity and phase transitions in lattice spin models](https://www.math.ucla.edu/~biskup/PDFs/papers/Prague-School.pdf#page=41), §4.2 Theorem 4.6 and (4.16)–(4.25), with shifted differences for its stated interactions. Here (4) is proved for the temporal Wilson factors by an ambient translation between Gaussian maps. No spin-system infrared bound is assumed. [Finite checks](capture97c.py) and [output](CAPTURE97C.txt) test the algebra only. Same-family critical readings include a separate convolution derivation of the polynomial test, without independent or formal standing.
