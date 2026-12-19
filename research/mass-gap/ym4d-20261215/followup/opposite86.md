# OP86. The information between the two opposite pairs on one circle

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof after d28a4b6. Uses a same-family exploratory observation from the reading of [HM86](moments86.md). Independent verification open.

Use the ordinary isotropic SU(2) Wilson torus of [CI62](circle62.md), probability Haar and log weight $\beta$ times the sum of real plaquette half traces. Use even spatial side $s\ge8$, $N=3s^3$, $B=2d\ge4$ even, actual period $2B=4d$. Take the spatial rows $X,Y,Z,W$ at $0,d,2d,3d$. Write $R$ for the norm-one positive symmetric transfer, $G_k=\log\operatorname{Tr} R^k$, $D_B=2G_B-G_{2B}$ and $\Delta_B=G_B-G_{2B}$. Use heat of time $t$ with the unit-sphere generator on each link of $X,Z$ independently to give $U,V$. Retain $Y,W$ exactly. Define
$$
 Q(t)=I((U,V);(Y,W)),\qquad
 f(t)=\frac1N E\left|E[F_X\mid U,Y,W]-E[F_X\mid U,V]\right|^2
$$
where $F_X$ is the whole original Wilson force at $X$ in invariant orthonormal frames. Both predictors use the **same ordinary circle**, and the expectation is in that law. The second posterior sees the noisy opposite row. The first has no need of it since $X,Z$ and their incident steps lie in independent bridges given $Y,W$.

## 1. The size at the two endpoints

We have
$$
 \boxed{\quad
 G_{2B}\ \le\ Q(0)=2N\int_0^\infty f(t)\,dt
                \ \le\ G_{2B}+4\Delta_B,\qquad
   |Q(0)-D_B|\le 2\Delta_B .\quad}                                 \tag{1}
$$
Thus this alternating experiment sees the entire possible residual. In the experiment of [AP75](alternate75.md) the comparison is to a different law and the total loss is bounded by $2\Delta_B$.

Indeed let $I_o=I(X;Z)$. The conditional independence of $X,Z$ given $Y,W$ gives
$$
 Q(0)=2I(X;Y,W)-I_o=I_o+2I(X;Y,W\mid Z).
$$
The opposite marginal is $R^B(x,z)^2 e^{-G_{2B}}$, with a pointwise square. Its affinity to the product of its marginals is at most $e^{-G_{2B}/2}$ by the operator bound on $R^B$. Thus $I_o\ge G_{2B}$. In the notation of AP75, $\mu_B(x)=R^B(x,x)e^{-G_B}$. With $\Lambda_B$ as in AP75 (1)–(3), the chain rule there gives
$$
 I_o+2D(\mu_{2B}\Vert\mu_B)+\Lambda_B=D_B.
$$
Moreover $I(X;Y\mid Z)\le\Lambda_B/2$. Indeed the conditional density of $Y$ given $X,Z$ is proportional to $R^d(X,Y)R^d(Y,Z)$. Compare to the squared length-$d$ kernel normalized at $Z$, which uses $Z$ alone. The expected log ratio is $\Lambda_B/2$ by exchange of the two endpoints, so projecting to the true conditional given $Z$ proves the inequality. Since $Y,W$ are themselves independent given $X,Z$, $I(X;Y,W\mid Z)\le 2I(X;Y\mid Z)$. This gives $Q(0)\le D_B+\Lambda_B\le G_{2B}+4\Delta_B$.

By relative heat differentiation with or without $Y,W$ as labels, $-Q'(t)=2N f(t)$, since the two rows have equal costs and invariant derivatives commute with the convolution. At fixed size $Q(t)$ tends to zero. In fact at fixed $\beta>0$ one has the uniform late bounds
$$
 f(t)\le C_\beta e^{-24t},\qquad Q(t)\le C_\beta N e^{-24t}
                                      \qquad(t\ge t_0).           \tag{2}
$$
For this use the orbit estimate [FR62 (4)](force62.md) as in CI62 §2. Each displayed score is a mixture of the gauge-orbit scores at the selected row, since the other observed rows preserve its independent vertex symmetry. Subtract the same flat orbit score from both. The squared plaquette deficits are bounded by four and the exponential distance weights in the orbit estimate have a uniformly bounded sum. No posterior is evaluated on data from another period. Even a single-link heat density estimate without orbit averaging suffices for a weaker late exponent.

### Consequences for the contract

At fixed coupling, write $s_*=\lim_{B\to\infty}\lim_{s\to\infty}G_B/s^3$ along even sizes as in [CP75](period75.md). The spatial limits of the pressure differences exist, and $\Delta_B/s^3$ vanishes in that order. By (1), both upper and lower spatial limits of $Q(0)/s^3$ tend to $s_*$. Therefore
$$
 s_*=0\quad\Longleftrightarrow\quad
  \lim_{B\to\infty}\limsup_{s\to\infty}\int_0^h f(t)\,dt=0
                    \quad\text{for every fixed }h>0.              \tag{3}
$$
Use (2) and send $h$ to infinity last. In particular (3) has the same zero test as the all-four loss in the [round 85 handoff](sources85.md).

For a physical-rate test let $a>0$ be fixed. Directly,
$$
 \frac{D_{2B}}{s^3}\le\frac{2Q(0)}{s^3}
     \le 12\int_0^{aB} f(t)\,dt + C_\beta e^{-24aB}
                   \qquad (aB\ge t_0).                            \tag{4}
$$
If the spatial upper limit of that integral decays as $\exp[-(\gamma_\beta-o(1))B]$ along an unbounded sequence of even $B$, this yields $g_\beta\ge\min(\gamma_\beta,24a)/2$ in FR62 (5). The divisor two comes from using the bound at period **$2B$**. Conversely $Q(0)\le4G_B\le4D_B$. All ergodicity, vacuum, continuum matching, totality and physical-scale requirements of FR62 §3 still apply.

## 2. Initial interval without a period penalty

At every fixed $\beta>0$ for $0\le t\le1$,
$$
 \boxed{\displaystyle
 f(0)=j_{\rm CI}(0),\qquad
 f(t)\le C_\beta\min\left\{
          d^{-1/2}+t,\ d^{-1/2}
          \exp[C_\beta(t\sqrt{N\log(2d)}+Nt^2)]\right\}.}           \tag{5}
$$
In particular for $0<\epsilon<1/2$ and $Nt^2\le c_{\beta,\epsilon}\log(2d)$ the bound is $C_\beta d^{-1/2+\epsilon}$ independently of $G_B+G_{3B}-2G_{2B}$. There is no replacement of a short-circle posterior inside CI62.

In [FL64 (3)](flow64.md) the clean changes $m_Y-m$ and $m_W-m$ are conditionally iid centered given $X,Z$. The difference is the CI62 score mismatch. Their sum is the mismatch here since the clean opposite score is $2m$. Their expected squared lengths agree for sum and difference. By FL64 the initial value is at most $C_\beta d^{-1/2}$. For the exponential bound apply HM86 (7) to the heated opposite pair as reference with the extra labels $Y,W$ in the other experiment, $n=2N$, $r=d$ and $b=0$. Averaging over those labels restores the reference **exactly**, so (3) of HM86 suffices. Further heating $Y,W$ can only reduce the gain by conditional projection.

For the first bound in (5) write $P$ for the original opposite-pair score and $P'$ for the score with extra labels. Both include the components at $X,Z$. Then
$$
 2N f(t) = E|E[P'\mid U,V,Y,W]|^2-E|E[P\mid U,V]|^2
        \le 2N f(0)+ E|P-E[P\mid U,V]|^2.
$$
The last term is at most $C_\beta Nt$ by the direct substitution argument preceding EX86 (3) in [EX86](excess86.md). In this finite setting use the two iid paths given both opposite pins as in HM86 §2. The same double centering and entropy proof applies, using $P=2m$ for the combined pair gradient. Thus the small-time loss is at most $C_\beta N(t/\sqrt d+t^2)$.

The logarithmic interval of (5) shrinks to zero when space goes first. The other bound retains the linear term in $t$ even as $d$ increases. Hence (3) and the positive-rate upper required in (4) remain open. This experiment removes the short-circle likelihood penalty from the moment proof while retaining a pressure lower bound.
