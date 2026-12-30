# PQ288. A clipped sum of adjacent Wilson changes under one initial tilt

30 December 2026 UTC. Research argument with [finite controls](critic288.py) on the ordinary transfer of [AH286](signal286.md) and [PS287](critic287.md). No independent verification.

## 1. A two-sided comparison without a terminal tilt

Use stationary time first, finite spatial side $s\ge2M$, isotropic pure SU(2) Wilson, normalized Haar, both spatial halves, integrated time links and the actual Perron divisor. Keep $R$, $P$, $\Omega$, $\pi$, $A=R^M$, $r=\lambda_1(A)>0$, $p$, $Z$, $H$, $F=wu/\Omega$ of those notes, **before** making the Gaussian cut. Put $a=\|F\|$, $d=\operatorname{Tr}[(I-R)H]$ and
$$
 \eta=2\log Z/(p-1),\qquad \Lambda=-p\log r/(p-1)+\eta.
$$
Then $\int a^2d\pi=2$, $Md\le\Lambda$ and $a>0$ almost everywhere. Work with the eigenbasis realization $F_k=\sqrt{H_k}\,\phi_k/\Omega$ where $H_k$ is the inclusion probability and $\phi_k$ the Haar eigenfunction. It has the same Gram readings almost everywhere, including the diagonal. Equivalently, all distances below use the kernel $H(x,y)/(\Omega(x)\Omega(y))$.

Start at $\nu=a^2\pi/2=w^2dx/2$, then take the true $P$ chain with **free future**, writing $a_i=a(X_i)$. Define
$$
 L_i=\|F(X_i)-F(X_{i-1})\|^2,\quad
 g_t(x)=\int P(x,dy)(t^2\wedge\|F(y)-F(x)\|^2),
$$
$$
 B=E_\nu\left[1\wedge\sum_{i=1}^{M+1}L_i/a_0^2\right],\qquad
 C=E_\nu\left[1\wedge\sum_{i=0}^{M}g_{a_0}(X_i)/a_0^2\right].
$$
Then
$$
 \boxed{\quad 1-r\le 2^{25}B+\eta/4,\qquad B\le 2\Lambda,
          \qquad B\le2C,\quad C\le3B .\quad}                       \tag{1}
$$
The extra transition provides the last neighbor. It adds $1/m$ to the physical duration. Individual squared changes can be capped at $a_0^2$ before summing. In particular an arbitrarily rare large jump at an unobserved neighbor does not receive its full squared weight in $C$. The test needs neither a factor counting the possible observation times in the error nor a separate total return estimate. Computing the stationary transform and the exterior weights remains substantive.

For the upper, undo the initial tilt and use $E_\pi L_i=2d$. To compare the two readings, use $Y_i=1\wedge(L_i/a_0^2)$ and its predictable mean $Z_i=g_{a_0}(X_{i-1})/a_0^2$ given the past. Up to any finite end,
$$
 E[1\wedge\sum Y_i]\le2 E[1\wedge\sum Z_i],\quad
 E[1\wedge\sum Z_i]\le3 E[1\wedge\sum Y_i].                         \tag{2}
$$
Indeed in the first inequality take the terms strictly before the predictable sum reaches one and charge the crossing probability separately. On these terms the expected sums agree. For the second include terms until the actual sum first reaches one inclusive. Their expected sums agree again, the actual stopped sum is at most twice the clipped sum, and the remaining contribution costs at most the crossing probability. This applies under either starting measure, even conditionally on row zero.

Compare Sarah Geiss and Michael Scheutzow, [Theorem 2.2, proof (12)–(14) on p. 7](https://arxiv.org/pdf/2101.10884#page=7), adapting the argument of Pratelli. They stop before a predictable threshold, charge the terminal crossing, then integrate for fractional moments. Here the threshold is fixed after conditioning. For the reverse comparison the actual increments are bounded and the crossing term must be included.

## 2. The lower with actual clipped jumps

All expectations in this section start at **stationarity**. Let $b=-\log r$. Use $n=M$ for $b\le1$ and $n=\lceil M/b\rceil$ otherwise. Write $D_n=\operatorname{Tr}[(I-R^n)H]$. Then
$$
 D_n\ge1-r^{n/M}\ge(1-r)/2,\qquad nd\le 8D_n+\eta.               \tag{3}
$$
At most one unit of inclusion belongs to the first eigenfunction. For $b\le1$ use $Md\le2b+\eta$ and $1-e^{-b}\ge b/2$. For $1<b\le M$ use $nd\le4+\eta$ and $D_n>1/2$. For $b>M$ use $d=D_1$.

Set $Q_t=\sum_{i=1}^{n}(L_i\wedge t^2)$, $G_t=\sum_{i=0}^{n}g_t(X_i)$, $W_t=Q_t+G_t$, allowing $t=\infty$. Write $U=\|F(X_n)-F(X_0)\|$. Use $h=(I+P)^{-1}F$ componentwise. Each coordinate scales by a number in $[1/2,1]$, so $\|\Delta h\|\le\|\Delta F\|$ on every step almost surely. In each time direction take the martingale of partial sums of the differences
$$
 h(X_i)-Ph(X_{i-1})
 =\Delta h_i-E[\Delta h_i\mid X_{i-1}]
$$
in that order, with maximal norms $S_+^*,S_-^*$. By [PS287 §2](critic287.md) the difference of the two terminal sums is $F(X_n)-F(X_0)$. By conditional variance and Doob,
$$
 E[(S_+^*)^2+(S_-^*)^2]\le16nd.
$$

With $K=1024$, $\epsilon=2^{-16}$, for every $t>0$,
$$
 \Pr(U>4t,\ W_t\le\epsilon t^2,\ G_\infty\le Kt^2)
 \le 4\epsilon\sum_\pm\Pr(S_\pm^*>t).                              \tag{4}
$$
To see this, take either direction. On the left event all $\|\Delta h_i\|\le\sqrt\epsilon t$. Replace the increments $\Delta h_i$ by $\Delta h_i1_{L_i\le t^2}$ and center again. The observed increments before centering do not change there. The sum of the norms of the omitted conditional means is at most
$$
 \sqrt{G_\infty}\sqrt{G_t/t^2}\le\sqrt{K\epsilon}\,t
$$
by conditional Cauchy, then Cauchy over time. The retained conditional means each have norm at most $\sqrt\epsilon t$. Thus at the first crossing of $t$ by the original martingale the overshoot is at most $(2\sqrt\epsilon+\sqrt{K\epsilon})t$. If its terminal norm exceeds $2t$, its centered truncated sum **after** this crossing must have norm greater than $t/2$ since $2\sqrt\epsilon+2\sqrt{K\epsilon}<1/2$. Take only increments after that stopping time whose accumulated predictable cost $g_t$ since the crossing, including the candidate increment, is at most $\epsilon t^2$. This selects all needed increments on the event. The second moment of this stopped sum is at most $\epsilon t^2\Pr(S^*>t)$ by orthogonality and the conditional second moment bound. Markov and the two directions prove (4). Keeping $G_\infty$ here controls the centering error even for very large unseen values.

Integrate with respect to $d(16t^2)$. The cost of $G_\infty>Kt^2$ is at most $16E G_\infty/K\le64nd/K$. The right of (4) costs at most $1024\epsilon nd$. In the remaining event $U>4t$ and $W_t>\epsilon t^2$, at least one endpoint $j=0,n$ has $a_j>2t$ and hence $W_{a_j}\ge W_t$. The integrated cost is at most $16/\epsilon$ times the sum of $E[a_j^2\wedge W_{a_j}]$ over the two ends. They agree by reversal. By (2), extending the sum to include the next step at $n+1$,
$$
 E[a_0^2\wedge W_{a_0}]\le2B+2C\le8B.
$$
Consequently
$$
 2D_n=EU^2\le(256/\epsilon)B+(64/K+1024\epsilon)nd
                   \le 2^{24} B+nd/8.
$$
Now (3) gives (1). The lower also holds with $B$ restricted to the first $n+1$ steps, since only those steps entered. Only the last comparison with $B,C$ changes the path law. No backward martingale under $\nu$ has been used.

## 3. Actual conditional fillings and controls

Use the odd rows $1,3,\ldots$ strictly inside $[0,M+1]$, and also use the even interior rows in a **separate** experiment. At each selected row leave any prescribed subset of spatial links unobserved and keep the remaining field including temporal links. For pairs of consecutive steps meeting each selected row $j$ put
$$
 z_j=E_\nu[1\wedge((L_j+L_{j+1})/a_0^2)\mid\text{exterior}].
$$
The anchor does not alter any interior specification. These paired losses are conditionally independent within the selected parity. Nonincident links there use exactly the six-staple laws of PS287 §3 when no two share a plaquette. With $T$ the mean of $1\wedge\sum z_j$ over exteriors and a fair parity, $M\ge2$,
$$
                   B/2\le T\le B/(1-e^{-1}).                        \tag{5}
$$
Indeed conditional Jensen gives the first direction after adding both parities since the pairs cover every step. For the other use $1\wedge\sum y_j\ge1-\prod(1-y_j)$ on the clipped pair readings. Conditional expectation gives at least $1-e^{-\sum z_j}$. Thus the test can use only actual alternatives at interior rows, with ordinary outside data under the first tilt. A large $z_j$ can also be due to the already visible neighbors. No lower on the uncertainty remaining after those pins follows.

For the rare bit in PS287 §4, $H=I$, $a_i^2=1/\pi_i$ and any change from state $i$ costs at least $a_0^2$ at its first occurrence. Hence
$$
 B=1-\tfrac12\sum_i(\rho+(1-\rho)\pi_i)^{M+1}.
$$
At $M/m\to A_0>0$, $\rho=e^{-g/m}$ and rare mass tending to zero this tends to $(1-e^{-gA_0})/2$ even though the two pinned returns miss the exits. At $\rho=e^{-1/m^2}$ it vanishes. Replacing the initial law by $\pi$ misses the gapped rare bit as well. The zero-deleted massless shell on diverging physical sides in [SG286 §6](graph286.md) makes $B,C,T$ vanish at $\log Z=o(p)$.

At any $s\ge2M$ take even $p$ with $\log Z=o(p)$ as in AH286. A fixed positive lower on any of the three bounded means is necessary and sufficient for a uniform strict interval margin along those sequences. By the spectral theorem the resulting bound applies to every centered unit after every prior wait with nonzero surviving norm. A matched continuum inference still requires stationary convergence and totality on the intended interacting completion.

## 4. A test of actual uncertainty with two one-step alternatives

A further result uses [LP271 (1)](one271.md). Let $M/m\to A_0\in(0,\infty)$, $\beta\asymp\log m$, $s\ge2M$, $\log Z+\log\beta=o(p)$. For each current row $x$ take two **independent** next rows $Y,Y'$ from $P(x,\cdot)$ and put
$$
 v_t(x)=E_x[t^2\wedge\|F(Y)-F(Y')\|^2],\qquad l=\lceil\beta^{25}\rceil ,
$$
$$
 J=E_\nu\left[1\wedge
     \frac{l v_{a_0}(X_0)+\sum_{i=0}^{M}v_{a_0}(X_i)}{a_0^2}\right].
$$
These comparisons do not count deterministic motion of the predicted mean. They concern the one-neighbor law with the full Perron factor, not a two-neighbor interior fill. Along every indicated sequence,
$$
               \boxed{\quad J\to0\quad\Longleftrightarrow\quad r\to1.\quad}         \tag{6}
$$
Equivalently one can actually draw the $M+1+l$ pairs independently given the path, divide their squared changes by $a_0^2$ and clip the sum at one. The expected result lies between $(1-e^{-1})J$ and $J$ by the product and Jensen bounds of (5). Each pair draws its own two alternatives. No prediction from the initial state out to time $M$ is used to form a single pair.

Indeed $v_t\le4g_t$ and $v_\infty\le2g_\infty$ by the triangle and variance identities. Thus $J\le4C+2ld$, tending to zero at collapse. Conversely suppose $J\to0$. Put $\rho=r^{1/M}$. Write $G=F-E_\pi F$, $b_x=\|G(x)\|$. We have $\|G\|_2^2\in[1,2]$. For the nonconstant one-step levels $\rho_k$, the log cost argument in PS287 §1 gives
$$
 \|(P-\rho)G\|_2^2\le\rho^2\sum_{k\ge1}H_k\log(\rho/\rho_k)
      \le \rho^2\big[(-\log\rho)/(p-1)+\eta/M\big].                 \tag{7}
$$
Zero-inclusion levels are omitted. This uses $(1-u)^2\le-\log u$ and subtracts at least one unit of the first excited cost from the total.

For almost every row $x$ and $t>0$ choose a value $z$ of $F(Y')$ with both
$$
 E_x[t^2\wedge\|F(Y)-z\|^2]\le3v_t,\qquad
 E_x\|F(Y)-z\|^2\le3v_\infty.
$$
Such a value exists by Markov, treating zero moments separately. Splitting at $t$ and applying Cauchy gives
$$
 \|PF(x)-z\|\le\sqrt{3v_t}+3\sqrt{v_t v_\infty}/t,\qquad
 g_t(x)\le27v_t+54v_t v_\infty/t^2+3\|PF(x)-F(x)\|^2.             \tag{8}
$$
No measurable choice is needed.

**If $\rho\to1$**, take $n$ from (3). Then $nd=O(1)$ and $n(-\log\rho)=O(1)$ by its choice. By (7),
$$
 (n+1)\|(I-P)F\|_2^2\le
  2(n+1)\big[(1-\rho)^2\|G\|_2^2+\|(P-\rho)G\|_2^2\big]=o(1).
$$
In (8) sum through $n$, take $t=a_0$ and divide by $a_0^2$. Under $\nu$ the sum of $v_t/a_0^2$ tends to zero in probability by the hypothesis on $J$. The sum of $v_\infty/a_0^2$ has bounded expectation at most $2(n+1)d$ by undoing the tilt. The product of these sums therefore tends to zero in probability. The drift term tends to zero in mean by the last display. This gives $C\to0$ on the shortened horizon, hence $r\to1$ by (2) and the shortened lower in §2.

**If $\rho\le1-\delta$** for some $\delta>0$, use $\rho\ge c\beta^{-12}$ from LP271. By (7), $\|(P-\rho)G\|_2=o(\rho)$. There is a set $A_*$ of rows with $\int_{A_*} b_x^2d\pi\ge1/2$ on which
$$
 b_x^2\ge a(x)^2/16,\quad v_{a(x)}(x)\le a(x)^2/l,\quad
 v_\infty(x)\le64 a(x)^2,\quad
 \|PG(x)-\rho G(x)\|\le (\delta/8)\rho b_x .
$$
The first failure costs at most $1/8$ in that integral. The second costs at most $2J$, the third at most $4/64$ by $\int v_\infty d\pi\le4$, and the last costs $o(1)$ by (7). Here $b_x\le a(x)$ pointwise by the orthogonal vacuum coordinate.

On this set (8)'s comparison point satisfies $\|PF(x)-z\|\le C a(x)/\sqrt l$. Consequently
$$
               P(x,\{y:b_y>(1-\delta/2)b_x\})\le C_\delta/l.
$$
Indeed $\|PG(x)\|\le(1-7\delta/8)b_x$ and the clipped second moment around $z$ controls deviations above $\delta b_x/4$ for large $l$. Put $f=1_{A_*}G$. Every pair of rows in $A_*$ violates the shrinkage bound in at least one direction. By reversal and Cauchy the absolute pairing $|\langle f,Pf\rangle|$ is at most $2(C_\delta/l)^{1/2}\|f\|_2^2$. But positivity as an operator gives
$$
 \langle f,Pf\rangle\langle G,PG\rangle\ge\langle f,PG\rangle^2,
 \quad\langle f,PG\rangle\ge(1-\delta/8)\rho\|f\|_2^2,
 \quad\langle G,PG\rangle\le2\rho .
$$
This contradicts $l^{-1/2}=o(\rho)$. Thus no such subsequence exists. The two cases prove (6).

The extra initial trials matter. In the two-state control take $\rho=\beta^{-12}$ and rare weight $u=m^{-3}$. The second physical ratio tends to zero. Given the common state, the two alternatives disagree with probability at most $2u$. Given the rare state, they disagree with probability at most $2(\rho+u)$. Under $\nu$ the expected number of rare rows through time $M$ is at most $(M+1)u+1/(1-\rho)$. Thus deleting the $l$ initial repeats makes $J\to0$ despite this strict margin, even while respecting the polynomial lower on $\rho$. With those repeats, starting on the rare state gives a clipped contribution tending to one. A gapped rare bit at fixed physical energy and a collapsing bit are distinguished already by (6).

Primary comparison for the stopping step appears in §1. Targeted searches of main and open PRs for Wilson predictable variation, clipped martingale and one-step alternatives returned no matches. The conditional jump query returned #10124 and #10172 on open PRs. No result from either enters. Run `python3 -B -W error critic288.py` for finite rational controls of the Gram and stationary path identities, (2), (5), (8), the changed starting and terminal laws and the short-memory failure. The controls do not certify the stopping or limit arguments.

**Decision.** Seek a fixed positive chance that the sum in (6) reaches a fixed positive level. This requires variation under two genuine future alternatives. A mask covering only interior links in (5) can instead count drift already visible on the fixed data. The [CE287](critic287cube.md) and [OF287](critic287flag.md) spatial erasure errors do not supply the lower in (6). The interacting estimate, a total match, vacuum simplicity and the physical gap remain open.
