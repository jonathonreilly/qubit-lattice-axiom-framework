# AP75. The whole alternating noise integral sees every local positive energy

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on the supplied Wilson action. No framework axiom, empirical input, independent check or standing claim.

Use the ordinary Wilson tori in [CP75](period75.md), $N=3s^3$, $B=2d\ge4$, period $2B$ versus two periods $B$, $R=T/\|T\|$, $K=R^d$ and $G_b=\log\operatorname{Tr} R^b$. Keep **two opposite rows exact** throughout and heat both intervening rows independently. The full loss in this experiment is bounded by a trace **decrease**. It can therefore be summed over doubling scales even if the spatial-first heat density has a persistent part. We give a lower test for the same loss with the full lattice exponent on positive energies. It uses the odd observables of [DE64](detect64.md) and the local integral changes of [PA66](pair66.md), now on a single symmetric bridge.

## 1. An exact positive cost

Call the four successive rows $x,y,z,w$. At fixed $x,z$ put
$$
 f_x(y)=\frac{K(x,y)}{\sqrt{R^B(x,x)}},\qquad
 h(x,z)=\int f_x f_z,\qquad
 q(x,z)=R^B(x,z)^2 e^{-G_{2B}},\qquad
             \Lambda_B=E_q[-2\log h(x,z)] .
$$
The rows $x,z$ have law $q$ on the long circle. The positive functions $f_x,f_z$ have unit norm, and $0<h\le1$. Let $j_{\rm alt}(t)$ be the mean squared posterior difference of the six-plaquette force at a uniform link of $y$. Use the long posterior given $x,z$ and the noisy $y,w$, versus the short posterior given $x$ and the noisy $y$. The noise is round independent heat at duration $t$ on $y,w$. Then
$$
 \boxed{2N\int_0^\infty j_{\rm alt}(t)\,dt=\Lambda_B
                      \le 2(G_B-G_{2B}).}                          \tag{1}
$$
The same upper bound holds for the loss in the long-to-short relative entropy under **any** common channel on $y,w$ retaining $x,z$. At any fixed even side,
$$
          \sum_{l=0}^\infty \int_0^\infty
                 j_{{\rm alt},2^l B}(t)\,dt\le G_B/N .            \tag{2}
$$
The bound on the right is uniform in the spatial side at fixed $\beta,B$ by the bounded action. In particular the full integral per link vanishes in the spatial-first and then long-period limit by CP75 §1's pressure argument. Neither this limit nor summability supplies an exponential bound.

Indeed let $\mu_b(x)=R^b(x,x)e^{-G_b}$. On the two short circles the $x,z$ marginal is $\mu_B^{\otimes2}$ and the conditional laws for $y,w$ are independent with densities $f_x^2,f_z^2$. On the long circle the two intervening rows are iid with density $f_x f_z/h$. Thus the **sum** of the conditional divergences is $-2\log h$, since the log ratio terms cancel. By the chain rule
$$
 2G_B-G_{2B}=D_{\rm KL}(q\Vert\mu_B^{\otimes2})+\Lambda_B .         \tag{3}
$$
The left side follows from cyclicity on the long law as in CI62. The first term survives complete noise on the alternating rows, and is a lower bound on every processed divergence that retains these rows $x,z$ exactly. The heat derivative is $-2N j_{\rm alt}(t)$ by integration by parts as in [CI62 (1)](circle62.md), since only $y,w$ vary. Indeed the $y$ score is the conditional force by translating the initial link in the heat convolution. The two heated pins give equal terms. At fixed finite geometry the noisy conditional densities converge uniformly to one. This proves the equality in (1).

For the upper bound, $D_{\rm KL}(q\Vert\mu_B^{\otimes2})\ge G_{2B}$ by the affinity estimate of [two-slab][two] (343). Directly, the affinity is
$e^{-G_{2B}/2}\langle\sqrt{\mu_B},R^B\sqrt{\mu_B}\rangle\le e^{-G_{2B}/2}$.
Use Jensen under $q$. Summation gives (2). For a more precise accounting let $\psi$ be the normalized strictly positive Perron vector of $R$ and $P_B(x,dz)=R^B(x,z)\psi(z)\,dz/\psi(x)$. Then
$$
 G_B-G_{2B}=\tfrac12\Lambda_B+
 D_{\rm KL}(\mu_{2B}\Vert\mu_B)+
 D_{\rm KL}(q\Vert\mu_{2B}P_B).                                   \tag{4}
$$
In fact the last divergence is half the mutual information under $q$ less $G_{2B}/2$, by expanding the square and canceling the expected logs of $\psi$ by stationarity. This is the opposite-pair case of the arc accounting in [two-slab][two] (727). Expand (3) at the two true marginals to get (4). The last two terms cannot be presumed negligible.

## 2. One bridge, many odd tests

At $y$ use a real odd one-step mark $O$ from DE64 §2. Write $A,C$ for the adjacent steps toward $x,z$ with time links oriented toward a common convention. Use the sign with $O=H(y,A)-H(y,C)$. With $k_A(y)$ the Wilson step factor including the spatial half weight at $y$, consider
$$
             H(y,A)=(L k_A)(y)/k_A(y).
$$
Here $L$ is an integral operator on a fixed finite set of row links with real bounded kernel depending also on a fixed surrounding set of untouched links. This includes the averaged replacement marks in DE64 (2). The ratio of spatial half weights from changing the active row entries is canceled by a bounded local multiplier in the kernel, exactly as in PA66 §2. Use finite sums by treating summands separately. At the two fixed ends the conditional expectation of $O$ across this bridge is
$$
 b(x,z)=\frac{\langle f_z,(L-L^*)f_x\rangle}{h(x,z)} .             \tag{5}
$$
Indeed conditioning first on $y$ replaces the two ratios by $(L f_x)/f_x$ and $(L f_z)/f_z$. Integrate against $f_x f_z/h$ and take the real adjoint. The two different adjoint signs are essential.

Take translates indexed by $i$ with disjoint supporting collars and no spatial plaquette meeting two active sets. Pack at least $c_O N$ of them for sufficiently large sides. At **each** $x,z$,
$$
           \sum_i |b_i(x,z)|^2\le C_{\beta,O}[-\log h(x,z)] .      \tag{6}
$$
Here is a norm argument that charges the logarithm even for very small affinity. Set $J_i=L_i-L_i^*$, and at fixed endpoints use
$U=\prod_i\exp(\tau b_i J_i)$ on the central row. Each exponential is orthogonal on real row $L^2$ since $J_i$ is bounded and skew. They act on disjoint variable sets with their other arguments fixed. Therefore $\langle f_z,U f_x\rangle\le1$.

To get a **lower** bound on the same pairing, represent $f_x$ as a positive mixture of $k_A$ by fixing all variables in the arc apart from $y$. At fixed untouched links each $k_A$ factors on the active sets. On any one set the maximum divided by the minimum is at most $e^{C_O\beta}$ by the bounded number of touching plaquettes, uniformly over the mixture. The $J_i$ are also uniformly bounded in sup norm by their kernel bound and that of the transpose. In particular $|H_i|$ and hence $|b_i|$ are uniformly bounded. Expanding the exponential on the one factor gives a positive ratio for sufficiently small fixed $\tau>0$, with
$$
 \log\frac{\exp(\tau b_i J_i)k_A}{k_A}
       \ge \tau b_i\frac{J_i k_A}{k_A}-C_{\beta,O}\tau^2 b_i^2 .
$$
This follows by the sup norm series remainder and the log expansion within $1/2$ of one. The ratios multiply exactly before mixing. Divide the pairing by $h$ and use log Jensen in the normalized positive integral with weight $f_z k_A$ and the mixture measure. The average of $(J_i k_A)/k_A$ there is precisely (5). Consequently
$$
          -\log h\ge \log(\langle f_z,U f_x\rangle/h)
                    \ge (\tau-C_{\beta,O}\tau^2)\sum_i b_i^2 .
$$
This proves (6). The bound permits endpoint-dependent coefficients and has no inverse affinity prefactor.

## 3. Full exponent

The odd mark at the opposite heated pin $w$ is on an independent arc given $x,z$, with conditional mean $-b(x,z)$ in the same time orientation. By stationarity, (6), and Cauchy for a fixed finite sum of marks,
$$
       0\le -E(O\,\tau_B O)=E_q |b|^2
                          \le C_{\beta,O}\Lambda_B/N .             \tag{7}
$$
This argument prices the actual opposite correlation, with no square root of the normalized divergence.

For clarity use exactly the hypothesis of DE64 §1. At fixed coupling let even sides and even $B$ go to infinity along a common sequence on which the period-$2B$ law has a local weak limit. In its local gauge-invariant reflected completion, spectral mass in $(0,E]$ for any finite $E$ implies
$$
                \boxed{\liminf(\Lambda_B/N)^{1/B}\ge e^{-E}.}      \tag{8}
$$
Indeed the odd spanning argument of DE64 §§2–4 gives a fixed averaged mark or a finite sum with $[\tau_1 O]$ having squared mass $b_*>0$ in this interval. Its total squared norm is $a_*>0$. Write $c(t)=-E(O\,\tau_t O)$. By the skew two-step insertion of DE64 §3, $c$ is log convex between 2 and $2B-2$ by the positive transfer eigenbasis. At every fixed integer $l\ge1$, $c(l+2)/c(2)$ has limit at least $b_* e^{-l E}/a_*$. Thus eventually
$c(B)\ge c(2)[c(l+2)/c(2)]^{(B-2)/l}$.
Apply (7), take $B$-th roots, pass first along the sequence and then send $l$ to infinity. This proves (8) with the stated input from DE64.

Even a persistent density of clean heat does not appear on the right of (1) in the long-period limit. Conversely a permanent label can be invisible to this test, just as it can to an odd observable. Equation (8) is a positive-energy test. A physical exponential upper on (1), a nontrivial total matching and vacuum uniqueness remain open. In particular replacing the two untouched pins by noisy ones throughout would invalidate (3) as a bound on the remaining divergence.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/cac8fc6829e6a8bf0dc9929aea9c0e37255af07a/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
