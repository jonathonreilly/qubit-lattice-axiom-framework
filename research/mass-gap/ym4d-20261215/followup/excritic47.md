# XC47. A shorter precision interval and a sharp heat coefficient

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, excritic47. Same family, separate context. Research probe on the frozen [EX47](external47.md) (SHA-256 24c362a9c4839339e3052a0d0558bff2deafbff1af9d5d4171b57f4b6b75ad6f), with the [round input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/1bcd8b1f2d7d5a0b5f8510e30a4fcc939939d12c). No independent or formal verification.

## 1. Precision polynomial in the coupling and in the logarithm of the link count

Use the actual normalized flat-neutral isotropic Wilson SU(2) circle of EX47 §§1–2, half trace, probability Haar, $n\ge4$ even, $\beta\ge1$, $j=2s$, $1\le l<s$ and $Z=(W_{-l},W_l)$. Write $N=3n^3$, $R=-\log b_j$ and $R_T$ for the truncated sum in EX47 (2). For nontrivial heat,
$$
 0\le R-R_T\le \frac{C\beta^2\log^2(2N)}{T}(R+N^{-1}),
 \qquad T\ge C_0\beta^2.                                               \tag{1}
$$
Thus $R_T\le\log m+C_1$ suffices for $R\le\log m+O(1)$ already at precision $T=C_2\beta^2\log^2(2N)\log(2m)$ for large absolute $C_2$, by absorption. For the constant target with $l=m$, omit the last logarithm. One may always use the smaller sufficient precision from this and EX47. This controls the omitted part of the drift on the true law, including very weak signals.

**Averaged angular error.** Fix a raw prefix and $Y=y$. Let $q_*,p_*$ be the laws of $Z$ given the prefix with and without $y$, and $q,p$ their corresponding densities of the next central link relative to Haar on $S^3$. They use the *same* channel $k_z$ by conditional independence. Each $k_z$ is a probability mixture of normalized $e^{a\cdot x}$ with $|a|\le6\beta$. Indeed after expanding the two incident gauge and flat averages, condition further on all other links including intermediate slices for $l>1$. The two Perron factors cancel against $\pi$. Each of the four distinct spatial and two temporal terms at that link is linear in its quaternion with coefficient norm $\beta$. Integrate the conditional probabilities with their actual mixing weights. Thus every density here is between $e^{\pm12\beta}$ and has log Lipschitz constant $6\beta$.

Write $F=q/p$. Send the link through $w=Tx+\sqrt T\,G$ with standard Gaussian $G$, and denote the resulting distributions by $q_T,p_T$. We first show
$$
 D(q\Vert p)-D(q_T\Vert p_T)\le (C/T)\int p|\nabla\sqrt F|^2.           \tag{2}
$$
Start from a Haar input, sample $w$, then three conditionally iid points $x,x',z'$ from its posterior $\rho_w\propto e^{w\cdot x}$. The left side is the conditional entropy of $F$ under the $p$-posterior, averaged under $p_T$. Jensen on the log of the conditional mean, then symmetrization, bounds it by
$$
 \tfrac12 E\left[
 \frac{p(x)p(x')}{\rho_w(p)}
 (F(x)-F(x'))(\log F(x)-\log F(x'))\right].
$$
Use $1/\rho_w(p)\le\rho_w(1/p)$. Write $d$ for geodesic distance from $x$ to $x'$ and $\gamma_t$ for the constant-speed short arc, $0\le t\le1$. The bound becomes at most
$$
 C E\left[d^2 e^{C\beta(d+|x'-z'|)}
    \int_0^1 p(\gamma_t)|\nabla\sqrt F(\gamma_t)|^2dt\right].
$$
Indeed the product of differences costs at most $C e^{C\beta d}(\sqrt F(x)-\sqrt F(x'))^2$ by the log ratio bound. Apply Cauchy on the arc and move $p(x)$ to $\gamma_t$. Antipodes have zero probability. By simultaneous rotation invariance the scalar weight leaves $\gamma_t$ uniform after normalization. Its expectation is $O(1/T)$ since $d\le\pi|x-x'|/2$ and each point has distance to $w/|w|$ bounded in law by $2|G|/\sqrt T$ from the original experiment. Hölder suffices for the three dependent tails. This proves (2) including small fields.

**Weighted derivative.** Put $g=q-p$, $v=1/(q+p)$, $A=\beta\log(2N)$. Then
$$
 \int p|\nabla\sqrt F|^2
 \le C A^2\left[D(q\Vert p)+N^{-2}D(q_*\Vert p_*)\right].               \tag{3}
$$
On $q\ge p/2$ use $p|\nabla\sqrt F|^2=|\nabla g-g\nabla\log p|^2/(4q)$. Else use $C\beta^2q\le C'\beta^2vg^2$. Also $\int vg^2\le 2D(q\Vert p)$ by the square-root distance bound and Jensen. It remains to estimate $\int v|\nabla g|^2$.

Fix any coordinate-plane rotation $U_\theta$. On $|t|\le 2$ complex, $\phi_x(t)=g(U_{t/\beta}x)$ is analytic and bounded by $C h(x)$ with
$$
 h(x)=\int k_z(x)|dq_*-dp_*|(z),\qquad
 \int v h^2\le \int\frac{(dq_*-dp_*)^2}{dq_*+dp_*}\le2D(q_*\Vert p_*).
$$
Indeed $|U_{t/\beta}x-x|\le C/\beta$ in complex norm, so each exponential in the positive mixture is bounded in modulus by an absolute multiple of its value at $x$, using the bilinear extension in the exponent. The integral bound is Cauchy with weight $k_z(x)(dq_*+dp_*)$, followed by normalization. Let $P_x$ be the degree $d=\lceil C_3\log(2N)\rceil$ Taylor polynomial at zero. By Cauchy on radius two, the value and first derivative errors on $[-1,1]$ are bounded by $C(d+1)2^{-d}h(x)\le C'N^{-1}h(x)$.

Use Parseval on the trigonometric polynomial $P_x(\cos\theta)$ to get
$$
 \int_0^{2\pi}\sin^2\theta\,|\phi'_x(\cos\theta)|^2d\theta
 \le C d^2\left(\int_0^{2\pi}|\phi_x(\cos\theta)|^2d\theta +N^{-2} h(x)^2\right).
$$
Integrate in $v(x)dx$. Rotation by $\cos\theta/\beta$ changes the weight by at most $e^6$ in either direction. Since $\phi'_x$ is the rotated infinitesimal derivative divided by $\beta$, the left side dominates $c\beta^{-2}$ times the weighted squared norm of that derivative. Sum over the six planes whose squared derivatives add to $|\nabla g|^2$. This proves (3) without an exponential in $\beta$ or a dimension-dependent bound on posterior likelihood ratios.

**Small denominators.** Average (2)–(3) over the prefix and $Y$. Set $a=V_i(0)$, $b=V_i(\infty)>0$, $e=V_i(T)-b$ in EX47 notation. This gives $e\le(C A^2/T)(a-b+N^{-2}a)$. For $a/b\le2$ this bounds $\log(1+e/b)$ by $(C'A^2/T)(\log(a/b)+N^{-2})$. For $a/b>2$ use EX47 §2's single-channel bound $C\beta^2/T$ on the same logarithm, absorbed by $\log(a/b)\ge\log2$. Summing proves (1). In particular this argument never divides an absolute approximation error by an arbitrarily small final signal.

## 2. Both shorter arcs and the price of redundancy

With the $a$'s of EX47 §1 and $D=h_{j-2l}-h_j$, direct division of the four-point law gives
$$
 B_j=2(a_{s+l}-a_s)-(a_{2l}-a_0)
 =2D-2D_{\rm KL}(Q\Vert J_{j-2l})-2(a_s-a_{s-l})-(a_{2l}-a_0).        \tag{4}
$$
Here $Q$ is the marginal with arcs $s-l,s+l$ and $J_{j-2l}$ has the squared shorter kernel. Indeed the likelihood ratio for conditional information given $X$ is
$$
 \frac{K_{s-l}(Z_1,Y)K_{s-l}(Z_2,Y) K_j(X,X)}
 {K_s(X,Y)^2 K_{j-2l}(Z_1,Z_2)} .
$$
The subtracted $a_{2l}-a_0$ is the expected divergence of the two neighbors given $X$ from independent stationary $l$-step moves. It retains both one-sided row costs and their conditional mutual information. All three deductions in (4) are nonnegative. This recovers EX47's inequalities with the same powers and direction. Even the symmetric sign with $r=1/5$, $j=4$, $l=1$ gives $B_j/D>1.004$ by the exact rational log test below.

**Sharpness under the general kernel hypotheses.** The coefficient two in the first inequality of EX47 (1) cannot be decreased uniformly for strictly positive, reversible, positive semidefinite Markov kernels. The Wilson subclass requires separate investigation.

Take an odd prime $p\to\infty$, a nonsquare $b$ in its field and the additive group of four field coordinates, uniform measure. Let $F$ indicate $x_1x_2+x_3^2-bx_4^2=0$, and $\delta$ indicate the origin. With unnormalized Fourier sums,
$$
 \widehat F(\xi)=p^3{\bf1}_{\xi=0}+p-p^2{\bf1}_{Q^*(\xi)=0},\qquad
 Q^*(\xi)=\xi_1\xi_2+\xi_3^2/4-\xi_4^2/(4b).
$$
Indeed insert the average of additive characters over the multiplier $t$ of the quadratic form. At $t\ne0$ the first pair sums to $p$ times its completed-square phase and the last pair to $-p$ times its phase. For the latter, at zero frequency the sums over square and nonsquare multiples are opposite since their sum is two complete character sums. For a quadratic sum $G(t)$ over squares with multiplicities, $|G(t)|^2=p$ by the invertible change $(u,v)\mapsto(u-v,u+v)$, hence $G(t)G(-bt)=-p$. The combined phase is the character of $-Q^*(\xi)/t$. Sum over $t\ne0$ to get the formula.

Set $f=p^{-1}-p^{-2}+p^{-3}$, $c=(1-p^{-1})/(1-f+p^{-3})$ and take the transition density at difference $x$
$$
 K_1=1+c[f-F+p(\delta-p^{-4})].
$$
It has mean one, minimum $1/p$ and nonconstant eigenvalues either $\lambda=c/p^2$ or zero by the Fourier formula. Thus $K_t=1+\lambda^{t-1}(K_1-1)$ for integers $t\ge1$. At $j=4,l=1$, $H_2-1=\int(K_1-1)^2\sim p^{-1}$ by the three classes (nonzero null, origin, remaining), and $H_4-1=\lambda^2(H_2-1)=O(p^{-5})$. Consequently $D\sim p^{-1}$. Also
$$
 a_3=H_4^{-1}\int K_1 K_3\log K_1\sim p^{-1}.
$$
Indeed $K_3=1+O(p^{-3})$ uniformly, the nonzero null class contributes $O(p^{-2}\log p)$ in absolute value, the origin $O(p^{-3}\log p)$, and off the null set $K_1=1+p^{-1}+O(p^{-2})$. Finally $a_0=h_4$ by translation invariance and $a_2=O(p^{-5})$ by expanding $K_2^2\log K_2$ at one, since $\int (K_2-1)^2=H_4-1$ and $\|K_2-1\|_\infty=O(1/p)$. Hence (4) gives $B_4/D\to2$. There is no uniform saving from keeping both shorter arcs and the full redundancy alone.

**The second inequality is sharp at every prescribed interior fraction.** Tensor with an independent symmetric sign of eigenvalue $1-p^{-3}$. At period four it contributes $\log2+o(1)$ to both $h_4$ and $I(X;Y)$, but only $O(p^{-3})$ to $D$ and $B_4$ by EX47 (1). The quadric contributes $I(X;Y)=2a_2-h_4=O(p^{-5})$ since its marginal is uniform. Hence for one copy of each, $(1-h_4/h_2)/b_4\to1/2$. More generally take $\lfloor ap\rfloor$ independent quadric copies for fixed $a>0$ and one such sign. Log heat, mutual informations and conditional mutual informations all add. Thus
$$
 D\to a,\qquad B_4\to 2a,\qquad h_4,I(X;Y)\to\log2,\qquad
 b_4\to b=\frac{2a}{2a+\log2},\qquad \frac{h_4}{h_2}\to 1-\frac{b}{2-b}.
$$
This fills $0<b<1$. The examples have positive entries and can also have strictly positive spectrum by mixing the transition with an arbitrarily small identity fraction at each fixed $p$, using continuity of all four finite-law quantities and choosing the change below $p^{-4}$. They lie outside the Wilson model.

## 3. Late signals and scope

At $s\to\infty$ the *symmetric* sign of eigenvalue $r\in(0,1)$ has $B_j\sim(1-r^2)r^{j-2}$, $V_j\sim(1+r^2)r^{j-2}$ for $l=1$ by expanding EX47 §3. Viewed as a function of $(r,r^{s-1})$ near $(1,0)$, the expansion of $B_j/r^{j-2}$ has the factor $1-r^2$ by analytic cancellation. The sharpness family above tests the universal estimate at short times only.

For a separate adverse control take two independent symmetric signs with eigenvalues $r=1/2$, $u=1-1/m^3$, where $m$ is dyadic, $L=m^2$, $s=2m\log_2 m$. All periods here are integers. For the second sign $V_j\to\log 2$, while (4) bounds $B_j=O(m^{-3})$. For the first both quantities are exponentially small. The product therefore fails $m b_j\gtrsim1$. Even a bounded stationary mark consisting of the first sign plus $2^{-m}$ times the second, divided by $1+2^{-m}$, has normalized successive squared returns tending to one at this wait. Its absolute squared return tends to zero, whereas the first sign alone has successive ratio $1/4$. The finite check uses exact rational powers for these squared norms. Omitting the weak direction, or treating the true opposite law as a stationary pair, changes the question.

Read [round prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round47.md), [sources46 §§1–2](sources46.md), [L29 §§1–3](lift29.md), [XC46 §2](excritic46.md), [GA30 limits](activation30.md) and [MC35 §4](matching35.md). In L29 the affinity against the product of actual marginals is at most $1/\sqrt{H_j}$, so Jensen gives the information comparison without equating those marginals to $\pi$. EX47's exceptional-field event is independent of the latent array by unit link norm, and revealing its field only decreases averaged information on that event by the same conditional independence. The finite drift identity uses the half squared difference of posterior means. No failing step found in these inputs to (1) and (4). The derivations here use no external estimate on Wilson mixing. An upper on the **retained** drift through the indicated precision, on enough periods at the unretuned crossing, remains open. So do physical matching and the gap. [Finite tests](excritic47.py) · [output](EXCRITIC47.txt).
