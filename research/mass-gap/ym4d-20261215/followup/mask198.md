# MA198. A high-probability heat test on one Wilson circle

26 December 2026 UTC. Working proof on the ordinary four-dimensional isotropic pure SU(2) Wilson model with probability Haar and action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$, $0<\beta<\infty$. Keep both spatial half weights, average temporal links and divide by the Perron value at the actual spatial size and coupling. This replaces an exponential integral in [RR197 (2)](ratio197.md) by a quantile on its two actual rows. It also removes every rate requirement on the probability discarded. The quantile estimate at interacting scaling is open.

## 1. The two-row cost

Use $H=2j$, $1\le r<j$, $t=j-r$, $X=X_0$, $U=X_r$, $Y=X_j$. As in RR197 let $K_l$ be the normalized transition kernel in stationary coordinates against the stationary probability $\pi$, $Z_l=\operatorname{Tr}K_l$, $G_l=\log Z_l$. Define
$$
 v_l(x)=K_l(x,\cdot)/\sqrt{K_{2l}(x,x)},\qquad
 a(x,u)=-2\log\langle v_j(x),v_t(u)\rangle .
$$
Sample $(X,U)$ against $\pi^2$ with density $K_r(x,u)K_{H-r}(u,x)/Z_H$. In particular the $X$ marginal is $K_H(x,x)\pi(dx)/Z_H$. With all laws below taken on this same circle, put
$$
 d(x,u)=D_{\rm KL}(P_{Y\mid x,u}\Vert P_{Y\mid x}).
$$
Then
$$
 0\le d(x,u)\le a(x,u),\qquad
 E a\le 3\log E\!\left[(E[e^{a/2}\mid X])^{2/3}\right]
      =W_*\le G_{H-2r}-G_H .                                      \tag{1}
$$
Indeed $P_{Y\mid x}$ has density $v_j(x)^2$ and $P_{Y\mid x,u}$ has density $v_j(x)v_t(u)/\langle v_j(x),v_t(u)\rangle$. Their likelihood ratio $\Lambda$ satisfies $E[\Lambda\mid X,U]=e^a$ under the latter law. Log Jensen gives the first comparison. The middle inequality uses Jensen twice. In the inner expectation the denominator $K_{H-r}(u,x)$ cancels, leaving $K_r\sqrt{K_{2t}(\cdot,\cdot)_{\rm diag}}(x)/\sqrt{K_H(x,x)}$. This gives exactly RR197 (2), with its last inequality. All kernels are strictly positive at finite cutoff.

## 2. Delete on the first arm, before reflection

Use $n$ real gauge-invariant marks $|F_i|\le1$ supported in $[0,r]$, all with final face $r$. Generate signs $S_i$ of conditional means $F_i$ by independent private coins given the field. In a fixed order let
$$
 p_i=E[S_i\mid X,S_{<i}],\qquad D_i=F_i-E[p_i\mid\text{field}],
 \qquad e^2=n^{-1}\sum_i E(E[p_i\mid\text{field}])^2.
$$
Write $B$ for the reflected return with this face, as in [IP191 (4)](offset191.md). Let $G$ be **one common event** in $(X,U)$, $\epsilon=P(G^c)$. For any probability kernel $\gamma_x$ on the opposite row, set
$$
 c_\gamma(x,u)=D_{\rm KL}(P_{Y\mid x,u}\Vert\gamma_x),
 \quad A=E[1_G c_\gamma(X,U)]+h_2(\epsilon),
$$
where $h_2$ is binary entropy in nats. Then
$$
 \sum_i B_{1_G D_i}(2t)\le 2 A,\qquad
 \sqrt{B_F(l)}
 \le e+\sqrt\epsilon+
           \min(1,2 A/n)^{l/(4t)},\qquad 0<l\le 2t,                 \tag{2}
$$
the second assertion for spatial translates of one mark $F$.

**Proof.** Reflect about $Y$ and $X$ with new coins. Conditional independence of the two arms gives $B_{1_G D_i}(2t)=E|E[1_G(S_i-p_i)\mid X,Y]|^2$. Put $p=P(G\mid X,Y)$. Conditional Jensen and binary Pinsker along the original prefix bound the sum by
$$
 2 E\!\left[p^2 D_{\rm KL}(P_{S\mid X,Y,G}\Vert P_{S\mid X})\right].
$$
This argument even permits a gauge-dependent selection on the full rows. In the reflected spectral sum of IP191 (4) the marked slab then acts on all row functions, with kernel pointwise dominated in absolute value by twice the unmarked kernel. The unmarked transfer is positive semidefinite there, including its null space. At exponent zero use the full identity, since the two copies share that row. This proves the same positivity and log convexity for these marks.

Terms with $p=0$ are zero. Replace $p^2$ by $p$. The expectation then splits into $P(G)I(S;Y\mid X,G=1)$ and the $G=1$ contribution to $I(S;1_G\mid X)$, at most $h_2(\epsilon)$ for the second term. The Markov property still screens $S$ from $Y$ given $(X,U)$ after this selection. Thus the first term is at most $P(G)I(U;Y\mid X,G=1)\le E[1_G c_\gamma]$, by the chain rule comparing the selected $Y$ law to $\gamma_X$. This proves the sum bound without integrating an inverse kernel over the erased rows.

At gap zero, $B_{1_G D_i}(0)\le E[1_G D_i^2]\le E(S_i-p_i)^2\le1$. Log convexity between the two gaps and concavity of the common power give the last term of (2) for the root mean return. To replace the marked residual by $F_i$, use
$F_i-1_G D_i=1_{G^c}F_i+1_G E[p_i\mid\text{field}]$.
The return seminorm at any intervening gap is at most the raw second norm by reflection and Cauchy. The direct-sum triangle inequality gives (2). An event also reading $Y$ need not be a mark of width $r$. Paying its probability inside the fractional power would generally require a power rate.

**Pairs.** With the original conditional signs $A_i$ and field averages $J_{ik}$ of [PA197 §2](pairs197.md), for $G\subset\{a\le b\}$ and $b\ge0$ one also has
$$
 \sum_{i<k} B_{1_G J_{ik}}(2t)\le
       \tfrac14(z^2+2z),\qquad z=\log(1+e^b).                      \tag{3}
$$
Indeed let $D$ be the divergence inside the last Pinsker display. Bessel and the drift estimate of PA197 apply under the selected sign law, giving at most $E[p^2(D^2+D)]/4$ here. Given $X,Y$, the selected law of $U$ against its law given $X$ has density $1_G\Lambda/p$. Data processing to $S$ and log Jensen give $p^2 e^D\le E[1_G\Lambda\mid X,Y]$ when $p>0$. Hence $E[p^2 e^D+1-p^2]\le1+e^b$. Apply concavity of $\log^2 x+2\log x$ on $x\ge1$ to a draw equal to $e^D$ with conditional probability $p^2$, else one. This bounds the **masked** pair sum only. The original sum may still pay for the discarded events.

## 3. One final face with vanishing prediction error

In [TS196 §1](stack196.md) take the same coupling, $m\to\infty$, $L=s/m\to\infty$, even $s$, $j/m\sim C_*\log L$, and assume TS196 (1). Use $D,u,W$ and the spatial grid there. Write $n=\lfloor s/(2D)\rfloor^3=L^{3+o(1)}$. Take any integer $r$ with $r-W-D\gg m$ and $j-r\asymp j$, where $\gg$ means the ratio tends to infinity. Use **only one temporal layer** at $r$ in (2), with $F=(J-\tau_{-\lceil m\rceil}J)/2$ for any real invariant $|J|\le1$ of bounded physical widths. Then
$$
 e^2\le C\left(m/u+(\theta u/m)H/W\right)=o(1).                    \tag{4}
$$

For the proof use all the auxiliary layers of TS196 ending at $r_k=r-4ku$ for $0\le k\le\lfloor W/(4u)\rfloor$. Use the same spatial order within each layer. The pin of each individual layer is now $X_{-4ku}$, at exactly the same distance $r$ from that layer. Put **all** these pins in a single group in the unused arc $[-W,0]$. The two gaps from this group to the whole list exceed $D$ eventually, including the word widths. The two-group bound in TS196 (5) therefore still costs at most $2G_D(s,s,s)$. The splitting in each spatial axis is on the unconditional law of the signs alone, unchanged by these pins. Hence TS196 (5) holds with this whole group replacing the single pin. With all pins and all earlier signs in chronological order, the estimate of TS196 (6) follows unchanged. Indeed the earlier signs at a single spatial site used there are compared **without** the pins, and their separations remain $4u$. Discarding all but the layer's own pin and its own earlier signs decreases each predictor's second moment by conditional Jensen. The resulting average per layer is the same on every layer by exact time translation. This bounds the single-layer average of $E p_i^2$, hence (4). This use of auxiliary layers costs no power of $L$ and avoids shifting the final face of a masked return.

## 4. Limit and falsification

Suppose $r/j\to\alpha<1$ with (4), or with $e=o(1)$ and $n=L^{3+o(1)}$ directly at the same limiting ratio. Suppose for some $0\le\delta<3$ along the same sequence
$$
             P\{d(X,U)>L^{\delta+o(1)}\}\longrightarrow0.           \tag{5}
$$
A deterministic threshold sequence is intended. The same hypothesis on $a$ suffices by (1). Conversely an $E d\le L^{\delta+o(1)}$ bound implies (5) by Markov with an extra subpower factor. Use $\gamma_X=P_{Y\mid X}$ and the sublevel event in (2). For $l/m\to v>0$, squaring the limiting bound gives
$$
 \limsup B_F(l)\le e^{-\gamma v},\qquad
           \gamma=\frac{3-\delta}{2(1-\alpha)C_*}.                 \tag{6}
$$
This uses only a vanishing probability, even when the erased part carries nearly the entire mean. The event is gauge invariant by invariance of the integrated kernels. A fixed-time match of the undifferenced $J$ return to a positive finite Laplace measure $\nu$ gives the limiting $F$ return $\int e^{-vE}(1-e^{-E})^2\,d\nu(E)/4$. Let $v\to\infty$ last. Any mass in $(0,\gamma)$ violates (6). On a total such match with the vacuum separately proved simple, the spectral theorem gives a norm factor at most $\exp(-\gamma h)$ on the whole vacuum complement for every physical increment $h>0$, after every wait. The bounded probe argument does not control a family normalized by diverging multipliers on events of vanishing probability. Totality on the intended Hilbert space remains essential. A static independent sector still passes the test.

**How the massless Wilson control fails.** On the [MW197 §1](maxwell197.md) sequence (including the stated chart hypotheses), (4) holds and its (3) has a positive inverse-tenth-power tail. For every deterministic $b=L^{\delta+o(1)}$, $0\le\delta<3$, the actual two-row event satisfies
$$
 \liminf P\{a>b\}\ \ge\ \liminf P\{d>b\}
 \ \ge\ \sup_{v>0}
     \big(\sqrt{b_F(v)}-e^{-\gamma v/2}\big)_+^2>0,                \tag{7}
$$
where $b_F$ is that limiting difference return. Apply (2) before taking the lower limit, without any smallness assumption on $\epsilon$. This excludes explanations relying entirely on rare rows. The same proof works with [EX197 (1)](exterior197.md) in lieu of (4) for separations diverging in physical units and $n=L^{3+o(1)}$ on its power trajectory. It makes no claim at the interacting tuning.

**Gapped and adverse controls.** For $L^3$ independent binary chains with one-step nonconstant eigenvalue $e^{-\mu/m}$, $\mu>0$, $\pi$ uniform, (1) costs at most $L^3 e^{-2\mu t/m}$ by the two eigenvalues. This passes (5) with any nonnegative exponent strictly above $3-2(1-\alpha)C_*\mu$. In the opposite direction, on a direct sum with a conserved sector label, choose thermal masses $1-\epsilon_L,\epsilon_L$ and put a constant state on the large sector and $N_L$ independent binary chains of eigenvalue $e^{-1/j}$ on the other. Take $r/j=1/2$ and $\epsilon_L=1/\log L$. Each chain contributes a fixed strictly positive $E d$ since $K_t$ has distinct nonproportional rows even after multiplication by the strictly positive pin factor. The conserved label is already read at $X$. For $N_L=\lceil L^3\log L\rceil$, the mean is of order $L^3$ but (5) holds at $\delta=0$. Realize the weights by giving the second block scalar transfer factor $(\epsilon_L/[(1-\epsilon_L)Z_{\rm bin}^{N_L}])^{1/H}$ with $Z_{\rm bin}=1+e^{-2}$. This argument uses the thermal law directly in counting coordinates. If strict positivity is required, add a positive multiple of the all-ones matrix and top-normalize. At each finite size the circle law and its conditional information are continuous by finite-alphabet entropy, and the conditional costs on the large block converge to zero. Choose the perturbation sufficiently small separately at each size. This separates the inputs for positive transfers. It does not realize this direct sum as Wilson dynamics or supply a total match.

[Finite checks](mask198.py) test the posterior, a nonconstant Perron vector, the common deletion, the strict triangle of pairs and the two-sector example. Independent and formal verification remain open.

## 5. Positive mass can suffice

Suppose in addition that each fixed reflected pair $T=F\theta_l F$ has vanishing fluctuations of its spatial average on the same circles, for $l/m\to v>0$. Here $\theta_l$ uses the ordered final face $r$ and gap $l$. Explicitly require
$$
 \sigma_l=E\left|s^{-3}\sum_{z\in(\mathbb Z/s)^3}\tau_z T-B_F(l)\right|\to0 .
$$
It suffices that equal-size averages over finite patterns of **fixed physical** offsets, with integer rounding, have limiting variance tending to zero when the patterns grow. Indeed average any such pattern over all lattice translations and apply Jensen. No rate in the volume and no assertion at a gap growing in physical units is needed. One way to obtain this hypothesis is convergence of these fixed products and their spatial translates to a law ergodic under the sampled translations, using the mean ergodic theorem. We keep it explicit.

In (2) retain $1_G F_i$ as the comparison mark. Translate the **marks and ordering** through all spatial offsets, keeping $G$ unchanged as a function of the two full rows. Prediction errors stay the same by spatial stationarity. By (2) and the triangle inequality on each translated list, the average masked return is at most $(e+\min(1,2A/n)^{l/(4t)})^2$. On the other hand it is exactly $E[1_G(\theta_l1_G)s^{-3}\sum_z\tau_z T]$. The reflected form is positive semidefinite, so $B_{1_G}(l)\ge P(G)^2$ by Cauchy against the constant. Thus
$$
    P(G)\sqrt{B_F(l)}
       \le e+\sqrt{\sigma_l}+\min(1,2A/n)^{l/(4t)}.                 \tag{8}
$$
In §4 one can now replace (5) by $P\{d\le L^{\delta+o(1)}\}\ge p_0>0$ along a common subsequence. This costs a prefactor $p_0^{-2}$ in (6), which disappears in the spectral exclusion. Any common reference $\gamma_X$ works as well. The reference can depend on the cutoff. If two conserved phases give different limits of the pair, a mask can select just one. A positive fraction of low costs in that setting need not test the other phase.

## 6. All fixed quantiles on the power trajectory

Take [CI198 §1](critic198.md)'s hypotheses, with $H=2j$, $r+t=j$, $r/t$ bounded below by a positive constant, and $V=(s/t)^3\to\infty$. Then **for every deterministic $b\ge0$ with $b=o(V)$**,
$$
        \sup_{\gamma_X} P\{c_\gamma\le b\}\to0,\qquad
        P\{a\ge C V\}\le \exp(-c V)                                \tag{9}
$$
for sufficiently large $C$ and some $c>0$. The supremum allows any probability kernel from the first row to the opposite row. Thus all fixed interior quantiles of $d$ and $a$ have order $V$. This is stronger than an order estimate on the expectation.

For the lower-tail assertion choose $q\to\infty$ so slowly that $q\le\sqrt{t/\beta^{1/5}}$ and $(1+b)e^{C' q}/V\to0$ for every fixed $C'>0$. For example also cap $q$ by $\sqrt{\log(V/(1+b))}$. Set $M=t/q$, preserving $M^{2+\epsilon}\le\beta\le M^5$. Use the first-slot difference of MW197 at this resolution, with $n=\lfloor s/t\rfloor^3$ marks of pitch $t$ ending at $r$. Their widths $O(M)$ fit and $e=o(1)$ by EX197 exactly as in CI198 §4. For a sufficiently large fixed $v$, $l=\lfloor M v\rfloor$, the unmasked $B_F(l)$ has a strictly positive limit. Here $\sigma_l=o(1)$ follows directly. Each translated product is one fixed finite combination in EX197. For any fixed large physical radius $a_0$ in units of $M$, all but $O((a_0 M/s)^3)$ of the relative spatial translations give a second product entirely in the exterior. Their covariance is bounded uniformly by the centered first-norm conditional error, by conditioning the first product on that exterior. Take the cutoff limit then $a_0\to\infty$ to obtain vanishing variance.

Apply (8) to $G=\{c_\gamma\le b\}$ with $A\le b+\log2$. The last term vanishes since $l/t\sim v/q$, proving the assertion uniformly over the indicated references. For the upper tail, conditional Jensen in (1) gives $E e^{a/3}\le e^{W_*/3}$ and CI198 gives $W_*=O(V)$. This proves (9). The choice of resolution is for a **countertest** on a fixed family of probability laws, with no continuum matching asserted at moving times.

For every pin distance on the same half-circle, including $r/t\to0$, put $V'=\min(1,r/t)V$. Whenever $V'\to\infty$ one at least has $\inf_{\gamma_X}P\{c_\gamma\ge c_1 V'\}\ge c_2>0$ eventually. Indeed, for $G=\{c_\gamma<c_1 V'\}$ split conditional information on $1_G$ and use the comparison kernel $\gamma_X$ on $G$ and $P_{Y\mid X}$ elsewhere. This gives
$$
 E d\le h_2(\epsilon)+c_1 V'+\sqrt{\epsilon E a^2}.
$$
By concavity as in (3), $E a^2\le W_*^2+6W_*$, while $E d\asymp W_*\asymp V'$ by CI198. Choose $c_1$ sufficiently small. The proof of (9) used room for the marks before the cut and does not give the full quantile assertion in this last regime.
