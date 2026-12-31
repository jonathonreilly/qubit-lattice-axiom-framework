# TR319. A finite period for the product reference, with sharp leading cost

31 December 2026 UTC. Working mathematics on [PR318 §§1–3](product318.md), [CW318 §3](window318.md) and [UB318 (6)](unital318.md), with [exact finite tests](triangle319.py). A second ordinary period removes the extra leading marginal cost uniformly, without a mixing time input. At equal periods the worst-case cost of PR318 is sharp among positive reversible transfers. No absolute Wilson margin, empirical input or independent verification.

## 1. Reference length

Keep the actual four-dimensional isotropic pure SU(2) Wilson conventions of PR318, probability Haar, positive-face action, both spatial half weights and integrated temporal links. Set $R=T/\|T\|$ on the full invariant space, $Z_i=\operatorname{Tr}R^i$, $g(i)=\log Z_i$, all at the **same** finite side and coupling. Write $\pi,K,k_i$ for the Perron row probability, conjugate Markov operator and lag densities against $\pi$. Use even $p\ge b>8w$, integer $w\ge1$ and
$$
 u=b/2-2w,\quad d=p/2-w,\quad n=u+2d=p+b/2-4w,\quad
 1\le r<u-w,\quad j=b-6w-2r .
$$
Let $P$ be the two opposite width-$2w$ windows on a period-$b$ circle, $\mu_p$ the single-window law at period $p$, and $A=\mathcal A(P,\mu_p^{\otimes2})$. Then
$$
 \boxed{\quad \sqrt{Z_b}\, Z_p A\ \ge\ Z_n
                  (Z_n/Z_j)^{4w/(r+w)} .\quad}                           \tag{1}
$$
This affinity comparison itself needs only the positive reversible transfer with positive bounded densities bounded away from zero at these finite parameters, the nonnegative spectrum, finite traces and the stated common window fillings.

Use the full polynomial Gram, $h=V_-1$ and $C_p$ of PR318 on its embedding, logarithmic or faster coupling and polynomial side hypotheses, with $\epsilon=m^{-2M}$ for fixed $M>0$. Its upper and lower give $(1-\epsilon)^2 A\le C_p\le1/\sqrt{Z_b}$. Thus
$$
 \begin{split}
 \tfrac12 g(b)\le -\log C_p\le {}&
 -2\log(1-\epsilon)+\tfrac12 g(b)\\
 &+\left(\frac{b/2-4w}{p-b/2+2w+2r}+\frac{4w}{r+w}\right)
                   [g(j)-g(n)] .                                         \tag{2}
 \end{split}
$$
Indeed $j<p<n$ and convexity of $g$ by spectral Hölder gives $g(p)-g(n)\le(n-p)[g(j)-g(n)]/(n-j)$. Keep the better of this and PR318 for finite parameters. At fixed $w$, $r=\lfloor\sqrt b\rfloor$, $p=2\lceil b^{3/2}/2\rceil$ the upper is $(1/2+O_w(b^{-1/2}))g(j)-2\log(1-\epsilon)$. This is a uniform length prescription, including when the first positive gap is arbitrarily small. It does not replace $g(j)$ by $g(b)$.

## 2. One extra row retained in both placements

Reverse the second window and write $x_i,x'_i$ for the paired end rows of window $i$. Relative to two independent stationary windows the ordinary pair has connectors $k_u(x_1,x_2)k_u(x'_1,x'_2)/Z_b$ and the reference has $\prod_i k_{2d}(x_i,x'_i)/Z_p^2$. The interior conditional fillings agree. For $i=1,2$ the functions $z\mapsto\sqrt{k_d(x_i,z)k_d(x'_i,z)}$ have squared second norms $k_{2d}(x_i,x'_i)$. Cauchy bounds the product of their norms **below** by their inner product. Hence
$$
 \sqrt{Z_b} Z_p A\ge
 \int \langle h_z,(K^{2w})^{\otimes2}h_z\rangle\,d\pi(z),\qquad
 h_z(x)=\sqrt{k_u(x_1,x_2) k_d(x_1,z)k_d(x_2,z)} .
$$
Convolution gives $\int\|h_z\|^2 d\pi(z)=Z_n$. The common $z$ lower bounds a geometric mean. It never changes the independent reference in the Gram.

On one ordinary period-$n$ circle take $X_1,Y_1,X_2,Y_2,z$ at times $0,w,u,u+w,u+d$. The last two gaps have lengths $d-w,d$. Given $(Y,z)$ independently redraw $X'$ from the conditional law of $X$. Call this law $\mathcal B$. Its $(X,z)$ and $(X',z)$ marginals both have density $h_z^2/Z_n$ against $\pi^3$. Compare with $\mathcal R$ having the same $(X,z)$, then two independent-coordinate lag-$w$ steps $X\to Y\to X'$, always keeping $z$ fixed. The ratios for the two conditional steps are
$$
 \frac{k_{u-w}(Y_1,X_2)k_{d-w}(Y_2,z)}
      {k_u(X_1,X_2)k_d(X_2,z)},\qquad
 \frac{k_d(z,X'_1)k_{u-w}(Y_1,X'_2)}
      {k_{d+w}(z,Y_1)k_u(Y_1,Y_2)} .
$$
In the second denominator the arc from $z$ past time zero to $Y_1$ has length $d+w$. In particular $d+w<n$ since $n-d-w=u+d-w>0$.

Write $L_i=E_n\log k_i(X(0),X(i))$ for this same period. The integral divided by $Z_n$ equals $E_{\mathcal R}h_z(X')/h_z(X)$. Jensen after changing law, using identical marginals for cancellation, bounds its log below by
$$
 -D_{\rm KL}(\mathcal B\Vert\mathcal R)
   =-2(L_{u-w}-L_u)-(L_{d-w}-L_{d+w}).
$$
By CW318 §3 the $L_i$ decrease convexly, so the last difference is at most $2(L_{u-w}-L_u)$ since $d-w\ge u$. For $l=j/2=u-w-r\ge1$, $n-l\ge u$ and
$$
 L_{u-w}-L_u\le \frac{w}{r+w}(L_l-L_u)
 \le \frac{w}{r+w}(L_l-L_{n-l})
 \le \frac{w}{r+w}\log(Z_j/Z_n).
$$
The last inequality uses nonnegative relative entropy of the pair with density $k_l k_{n-l}/Z_n$ against $k_l^2/Z_{2l}$. This proves (1). All logarithms were taken at fixed finite parameters. For zero width the same Cauchy argument alone gives $\sqrt{Z_b} Z_p A\ge Z_{p+b/2}$.

## 3. Sharp cost and physical discrimination

Use all functions and identity replacement on $N+1$ states, $\pi=(1-\eta,\eta/N,\ldots,\eta/N)$, $0<\eta<1$, $K=\lambda I+(1-\lambda)\Pi$, $0<\lambda<1$, $\Pi$ the stationary projection. Then $C_p=A$ by the pointwise quadratic minimum, and $Z_t=1+N\lambda^t$. At fixed periods and $N$ let $\eta\downarrow0$. The ordinary circle probabilities are cyclic products of transition probabilities divided by $Z_t$, hence continuous even at this endpoint. A limiting path entering state zero cannot leave. Every other state can only repeat or go to zero. Thus all surviving circles are constant, of weights $1/Z_t$ for zero and $\lambda^t/Z_t$ per other label. At **any** allowed window width
$$
 \lim_{\eta\downarrow0} C_p=
 \frac{Z_{p+b/2}}{\sqrt{Z_b}Z_p}.                                         \tag{3}
$$
This takes the limit from strictly positive transfers. No stationary law at a singular endpoint is used to define a density.

Set $q=p+b/2$ and $\lambda=N^{-1/q}$. Then $Z_q=2$ and $g(t)=(1-t/q)\log N+o(1)$ at each fixed $t<q$ as $N\to\infty$. Take the limit in (3), then $N\to\infty$, then $b\to\infty$ with $p/b\to c\in[1,\infty)$, $w$ fixed, $r\to\infty$, $r=o(b)$. This gives
$$
 \frac{-\log C_p}{g(j)}\ \longrightarrow\ \frac12+\frac1{2c-1}.
$$
It attains the leading upper coefficient of (2). A diagonal sequence with positive masses suffices by continuity. In particular $3/2$ at $p=b$ cannot be reduced on this general class. To guarantee a leading excess at most $\alpha\in(0,1]$ on this class requires $c\ge (1+1/\alpha)/2$ and (2) suffices at that ratio. The examples need neither a spatial lattice nor a gauge action and do not prove sharpness on Wilson.

For $s=2b$, $b/m\to B>0$ a symmetric feasible full block of value $\ge .79^{1/4}$ still gives the ordinary [SD311 (1)](drift311.md) seed by the PR318 upper. On its other inputs and [UD311](unique311.md) this controls the full centered space after **every** wait on larger sides and yields the stated stationary uniqueness consequence. Only the reference length has changed. For $N=1$ and $\lambda=e^{-1/m^2}$ the upper forces failure regardless of the positive stationary mass. For $\lambda=e^{-1/m}$ and $p/b\to\infty$ the all-function test tends to $(1+e^{-B})^{-1/2}$ by (2). The six massless oscillators of PR318 fail even at the centers. With $b/m\sim C_*\log(s/m)$, $s/m\to\infty$, (2) transfers the [GA30.5](activation30.md) log bound at $j$ to the reference test at $b$ and conversely from the test to heat at $b$. A single collapsing sign costs at most $\log2$ in log heat and still passes this weaker budget. The bounded or uniformly square-integrable dense probes, translated positive-time matching, relativistic reconstruction and separate zero-energy question of GA30 remain. No estimate above supplies an interacting total match or an unconditional simple vacuum.

**Source comparison and cost.** Grigoriy Blekherman, Annie Raymond, Alexander Razborov and Fan Wei, [On Domination Exponents for Pairs of Graphs, Theorem 4.1, pp. 9–10](https://arxiv.org/pdf/2506.12151#page=9), use “a special case of Hölder’s inequality” on normalized adjacency eigenvalues in (4) and balance a one-line family of cycles with many-line cycles by the choice (5). Their host is a finite graph, the longer cycle even, and their bound also uses an edge-density comparison. Here the positive spectrum permits interpolation at any three finite lengths. Balancing the repeated excited weight with the top at $q$ gives (3)'s sharp example. No graph domination exponent or graph realization is assumed. The actual test needs the full two-window population Gram at $b$ and the one-window Gram at $p$, tensor squared with independent factors. A sampling implementation would need independent marginal records to form product moments. The single $n$-circle and conditional redraw enter the proof only. No estimate of relative sampling accuracy or matrix conditioning follows. [EP318](sample318.md) already obstructs direct substitution at equal periods.

**Decision.** Use a prescribed finite $p/b$ for a fixed tolerated leading loss or let it diverge to remove that loss. Seek a feasible full Wilson block at the true physical lag. The triangle alone compares unknown heats and supplies no lower independent of them.
