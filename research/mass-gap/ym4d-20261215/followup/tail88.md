# CT88. A uniform spatial tail for the clean covariance and a gain at the endpoint

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof after 317beab564. Independent verification open.

Use [BX88](boxes88.md) on all its finite Wilson circles, now for **all** $d\ge2$, $s$ even at least eight, $0<\beta<\infty$ fixed. The unscaled forces on the two actual arcs are $a,c$, with $m=E[a\mid X,Z]$, $\Sigma=\operatorname{Cov}(a\mid X,Z)$, $N=3s^3$. Write $\Lambda(r)=\log\log(e^e+r)$. Then
$$
 \boxed{\displaystyle
   \frac1N E\sum_{\operatorname{dist}(i,j)>R}\|\Sigma_{ij}\|_{\rm HS}^2
                              \le C_\beta/\Lambda(R) \quad(R\ge1).} \tag{1}
$$
Distances use the spatial torus in the maximum norm at the two starting bases. In particular convergence of this square tail is uniform even in the time period. This concerns the length-$2d$ arc at the opposite pair. It does not bound the square conditional also on the middle pin.

For **any** reading $B$ of the first arc, allowing the pins and independent randomization, put $p=E[a\mid X,Z,B]-m$ and $u=E|p|^2/N$. Then
$$
 \boxed{\displaystyle
   \frac{E[p^\top\Sigma p]}N\le C_\beta/\Lambda(1/u).}              \tag{2}
$$
For the actual row $B=Y$ at distance $d$ on that arc, let $A_1$ be the first forward step including its temporal links and $\delta=I(A_1;Y\mid X,Z)/N$. Then
$$
 \boxed{\displaystyle
    f(0)=2u\le C_\beta\sqrt{\frac{\delta}{\Lambda(1/\delta)}}
                \le \frac{C'_\beta}{\sqrt{d\,\Lambda(d)}} .}        \tag{3}
$$
Use zero at zero in (2) and (3). This improves the fixed-coupling volume bounds of [VA67](variance67.md) and [FL64](flow64.md). The desired small-$u$ variance estimate proportional to $u$, and an exponential rate, remain open.

## 1. Boxes with a nearby terminal

We need two extensions of BX88. Both use $D$ in $X$ only. We allow $g,v$ also to read $Z$, held fixed. All first three individual $X$ derivative bounds, the $X$ support bound, BX88 (1) and the covariance order there still hold.

* Without a label, use terminal depth $k=\min(2d,\lceil\epsilon^{-2}\rceil)$. At $2d$ the terminal is already given so costs zero. Otherwise the information argument BX88 (3) still gives $C_\beta N\epsilon^2$. To check the bound for $d<k<2d$ use monotonicity to bound by the cost at $d$, with $d\ge k/2$. The Gibbs integrations at $2d$ hide the entire interiors and stop strictly before the terminal spatial row.
* For (3) here, use $k=\min(d,\lceil\epsilon^{-2}\rceil)$ and require $\delta\le\epsilon^2$. The terminal cost when $k=d$ is exactly $N\delta$. The entire revealed forward exterior includes $Y$. In particular the noise-averaged posterior $g$ now satisfies
$$
              E[g\mid X,Z,Y]=E[a\mid X,Z,Y].                       \tag{4}
$$
  This follows by the tower property with the actual auxiliary Gaussian observations. It would not follow for an arbitrary vector having just the unlabelled mean.

For both cases the wall cost is still at most $C_\beta N(\epsilon/R_0+k/R_0)$ with tile scale $R_0=\lceil\epsilon^{-4}\rceil$. For the plane predictor $v$ retain the BX88 Perron construction when $d\ge4\epsilon^{-2}$. Otherwise take the cut bridge prediction of [TL84 (1)](tiles84.md), first case. On heating $X$ alone to $U$ at time $w\le\epsilon$ it obeys
$$
 \frac1N E|m(X,Z)-D_X\log T_0^{2d}(U,Z)|^2
                             \le C_\beta(w+\sqrt{d/R_0}).
$$
Here the derivative is in the first argument. Indeed in BX88 §2 keep the same marginal of the incoming step and $Z$, using $T_0^{2d}(\cdot,Z)$ in place of $\psi_0$ in the starting density. The initial divergence costs $C_\beta N d/R_0$ by TL84 (2), first case. Append the first step of that cut bridge. Its conditional normalization cancels this new factor exactly. Thus the generator bound, heating, fresh step at $U$, flow with the difference of the two step scores and integration by parts are unchanged. The score at $U$ is still $2E[m\mid U,Z]$ in the actual law. This proves the bound, also when the cut is empty. Smooth the predictions from $U_T,Z_T$ on each tile $T$ as in BX88 §3, treating $Z_T$ as a fixed observation in heat differentiation. The component quotient bounds hold after conditioning on it since only $X$ is differentiated. The resulting error and derivative estimates are those of BX88 (1).

## 2. The spatial square

Take the first construction above and average $k_0$ pairs $g_i,v_i$ on the scales $\epsilon_i=2^{-64^{i-1}}$ as in [QR88 §3](rate88.md). Write $g,v$ for the averages, $w=g-v$, and put $H=\operatorname{div}_X w+(a+c)\cdot w$. The derivative estimate there and the full divergence identity give
$$
             N^{-1} E H^2\le C_\beta(\|Dw\|^2+\|w\|^2)
                                     \le C_\beta/k_0 .            \tag{5}
$$
The integration by parts comparing scales does not differentiate $Z$. Center $H$ separately in the two iid arcs at fixed pins as in VA67 (4). Only $(g-m)\cdot(c-m)$ survives. Since the operation is an orthogonal projection, writing $S=\operatorname{Cov}(g\mid X,Z)$ gives
$$
                   N^{-1} E\operatorname{tr}(S\Sigma)\le C_\beta/k_0 .
$$
Crucially $\Gamma=\operatorname{Cov}(g,a\mid X,Z)$ is symmetric by BX88 (2). At the given pins diagonalize $\Sigma$ with eigenvalues $\lambda_i$. Regression on $a$ gives $\sum_{j:\lambda_j>0}|\Gamma_{ij}|^2/\lambda_j\le S_{ii}$. Columns at zero eigenvalues vanish by Cauchy and so do their rows by symmetry. Multiply by $\lambda_i$, sum and pair $(i,j)$ with $(j,i)$. Since $\lambda_i/\lambda_j+\lambda_j/\lambda_i\ge2$,
$$
                        \|\Gamma\|_{\rm HS}^2\le\operatorname{tr}(S\Sigma).
$$
No commutation of $S,\Sigma,\Gamma$ is required. By QR88 (4),
$\Sigma-\Gamma=E[Dg-Da\mid X,Z]$ has range at most $C\epsilon_{k_0}^{-4}$ in the starting columns. Thus the far part of $\Sigma$ has squared norm at most $C_\beta/k_0$ in the normalized expectation. Take the largest $k_0$ whose range bound fits inside $R$, comparable to $\Lambda(R)$ for large $R$. For smaller radii use $E\operatorname{tr}\Sigma^2\le C_\beta N$. This proves (1).

For (2) put $P=E[pp^\top\mid X,Z]$. It obeys $0\preceq P\preceq\Sigma$. Let $x=N^{-1} E\operatorname{tr}(P\Sigma)$. The part at distance at most $R$ costs $C_\beta R^3 u$ by bounded entries of $\Sigma$, using $|P_{ij}|\le(P_{ii}+P_{jj})/2$ on scalar indices. On the rest Cauchy and $E\operatorname{tr}P^2/N\le x$ give
$$
                   x\le C_\beta R^3u+\sqrt{C_\beta x/\Lambda(R)} .
$$
Use $R=u^{-1/6}$ for $0<u\le1$, and the full square bound for larger values.

## 3. The actual middle row

Now use the second construction of §1. Let $Q$ have the true joint law of $(X,Z,A,C_1)$, where $A$ is the **whole** forward arc including $Y$, but $C_1$ is just the first backward step. In $P_*$ keep $(X,Z,A)$ and draw $C_1$ independently given $X,Z,Y$ from the law of $A_1$ at these pins and label. Thus
$$
                      D(P_*\Vert Q)=N\delta .
$$
Under $Q$ the $X$ score with every other variable fixed is $a+c$, since both incident steps are present. Formula (4) implies exactly
$$
                    N^{-1}E_{P_*} H=N^{-1}(E_{P_*}-E_Q)H=u.       \tag{6}
$$
Indeed only the term $w\cdot c$ changes. The two conditional means of $c$ used here are $m+p$ and $m$. The plane-only $v$ pairs to zero against $p$ in the mean. This is why the long test field on the first arc requires duplicating only **one** step on the other.

For detail let $J=w\cdot D H$. Under $Q$ its mean is $-E_Q H^2$. As in QR88 §1 the two changing terms are $c\cdot(Dw)w$ and $w\cdot(Dc)w$. The first changes in mean divided by $N$ by at most $C_\beta B\sqrt u$ by conditioning on the label, with $B=C\epsilon_{k_0}^{-12}$, using bounded entries and the support count. The second has absolute normalized mean at most $C_\beta\|w\|^2$ under either law since $Dc$ is local. The flow of $w$ in $X$ at duration $r>0$ therefore gives by (5), (6) and the entropy inequality
$$
            u\le \delta/r+C_\beta r(k_0^{-1}+B\sqrt u)
                                      + C_\beta B^4 r^2 .         \tag{7}
$$
The remainder is the one in QR88 (3). The elementary estimate $u\le C_\beta\sqrt\delta$ follows already by the same comparison with $w=a$ and the uniform first-order flow remainder as in FL64.

For small positive $\delta$ take $k_0$ maximal with $\epsilon_{k_0}^{-1}\le\delta^{-1/512}$. All scales satisfy $\delta\le\epsilon_i^2$, and $k_0$ is comparable to $\Lambda(1/\delta)$. Use $r=\sqrt{k_0\delta}$. The two error terms involving $B$ are bounded by $C_\beta\sqrt{\delta/k_0}$ by the elementary estimate and $B\le C\delta^{-12/512}$. This yields (3), using FL64 (2) and $\delta\le C_\beta/d$ for its last inequality. The elementary bound handles the remaining $\delta$, including zero.

These bounds improve the square-root comparison by a factor tending to zero. They do not reach a linear comparison. Nor does (1) transfer to a posterior under a positive duration of noise on an entire pin.
