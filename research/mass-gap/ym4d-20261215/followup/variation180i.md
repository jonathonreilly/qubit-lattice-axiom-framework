# SV180i. Summable variation estimates at the full heat power

23 December 2026 UTC. OpenAI Codex. Working proof on [SH170i](heat170i.md), [PS167i §1](projection167i.md), [SM170i (1)](side170i.md), [RE180i](row180i.md) and [FR62 (7)](force62.md). Use the axial frame of the ordinary four-dimensional SU(2) Wilson transfer throughout. No continuum hypothesis.

## 1. Claims

Use $p,a,u$ of SH (1),(5), $b=\log(1+\beta)$ and $b_*=\log(2+\beta)$. At any fixed spectator periods at least four, or after their limit, set
$$
     X_n=n^p A_1(n),\qquad I_j=[2^j,2^{j+1}].
$$
Take integer indices and include both endpoints. Write $\operatorname{osc}$ for supremum minus infimum. Uniformly in the spectator periods and $\beta>0$,
$$
 \boxed{\quad\sum_{j\ge3}
   \left(\operatorname{osc}_{n\in I_j} X_n\right)^{3/2}\le C b^{3/2} .\quad} \tag{1}
$$
There is a nonnegative **decreasing** sequence $M_n\le Cb$ with
$$
     M_n\to 2^p\Gamma_1,\qquad
     \sum_{n\ge8}\frac{|X_n-M_n|}{n}\le Cb.                            \tag{2}
$$
Here decreasing allows equality.

After space first let $J_n$ be the spatial upper limit of the actual noise-averaged force of FR at even period $n$ and window $[0,\alpha n]$, $\alpha>0$. Put $Y_n=3\alpha n^{1+p}J_n$. Then
$$
 \boxed{\begin{aligned}
 \sum_{\substack{n\ge8\\ n\ {\rm even}}}
     \frac{|Y_n-(2-2^{-p})M_n|}{n}&\le C_\alpha b_* ,\\
 \sum_{j\ge3}(\operatorname{osc}_{n\in I_j,\ n\ {\rm even}}Y_n)^{3/2}
                &\le C_\alpha b_*^{3/2}.
 \end{aligned}}                                                       \tag{3}
$$
These estimates include the case $\Gamma_1=0$. For instance the number of dyadic intervals with oscillation above $\epsilon b_*$ is at most $C_\alpha\epsilon^{-3/2}$ at every coupling. A limit alone supplies no such count.

Finally at fixed spectator periods take the supremum over $e\ge0$, allowed real unit band vectors and positions of the cut in RE (1), with $r=\lfloor uw\rfloor$. Write
$$
 Z_w=w^{-a}\sup[\,h_{3/4}-h_{12/11}-15e\,]_+ .
$$
Then
$$
 \boxed{\qquad
 \sum_{w\ge16} Z_w/w\le C b_*,\qquad
 \sum_{j\ge4}(\max_{w\in I_j} Z_w)^{3/2}\le C b_*^{3/2} .\qquad}         \tag{4}
$$
In particular these sums use the same coupling and spectators across sizes, with **no** common choice of band vector. The estimates pass to simultaneous pointwise clusters of the $Z_w$ by nonnegativity.

## 2. Comparing two starts of the averaging process

Take SH §2 with $K=h=1$, $F(z)=A_1(2\max(4,\lfloor z\rfloor))$, $G(t)=e^{pt}F(e^t)$, and the probability law $\mu$ of SH (6),§4 on nonnegative lags. Let
$$
 E=G-\mu*G,\qquad m=\int x\,\mu(dx)>0 .
$$
By SH §4, $\|G\|_\infty+\|E\|_1\le Cb$ and $E_+(t)\le Cb e^{-(1/2-p)t}$ for $t\ge0$ after enlarging the constant. The lag law has an exponential moment, by SH (4),(6). Its continuous part dominates a positive density on every compact interval sufficiently far to the right, from the direct integral in (4) there. It can also have atoms.

For all $s\ge0$,
$$
                 \int_{\mathbb R}|G(t)-G(t-s)|\,dt\le Cb(1+s).          \tag{5}
$$
Here is a direct proof. Start two increasing walks at $0,s$, each taking independent successive lags of law $\mu$ on its own clock. For distance $d>D$, advance only the lagging walk. Its new distance has mean $d-m+2\mathbb E[(X-d)_+]$ for a lag $X$, at most $d-m/2$ for a fixed large $D$. Thus the expected number of steps until distance $\le D$ is at most $2d/m$, by summing the stopped drift to any finite step count. At distance $0<d\le D$, advance both. Couple their new positions to coincide with probability at least $\rho>0$. Indeed on an interval of length one beyond the leading point plus a fixed large offset the two translated laws have a common uniform component of that mass, using a density lower on an interval of length $D+1$. Couple the remainders independently. The expected distance after this attempt including successes is at most $D+2m$. After meeting use identical steps forever. Each individual walk retains its required law. The expected number of visits before meeting, counting both walks, is $\le C(1+s)$ by the stopped drift and a geometric bound on the number of attempts.

Iteration gives $G(t)=\sum_{k\ge0}\mathbb E E(t-S_k)$ for a walk from zero, including the initial visit. Indeed the remainder tends to zero by boundedness and $G(-\infty)=0$. The series of absolute expectations converges at each fixed $t$, since $|E(y)|\le Cb e^{py}$ and $\mathbb E e^{-pX}<1$. Do the same from $s$ and cancel all visits from the meeting onward under the coupling. Each unmatched visit costs $\|E\|_1$ after integration, which proves (5).

Set
$$
 M_0(t)=\frac1m\int\mu(dx)\int_{t-x}^t G(v)\,dv,\qquad
 M(t)=M_0(t)+\frac1m\int_t^\infty E_+(v)\,dv .
$$
Since $m M_0'=E$ almost everywhere and $M_0$ is locally absolutely continuous, $M$ is decreasing. It is nonnegative and bounded by $Cb$. By (5) and the second moment of the lags, $\|G-M_0\|_1\le Cb$. The correction has first norm $\le Cb$ on the positive half-line. The limit of $M$ is $\Gamma_1$ by SH (1) and dominated convergence.

## 3. Worst oscillations in an interval

Interpolate $A_1(n)$ linearly between integers for $n\ge8$, calling the result $A(x)$. Write $g(t)=e^{pt} A(2e^t)$ for $t\ge\log4$. Monotonicity, convexity and SH (1) give $|A'(x)|\le Cb x^{-1-p}$ wherever defined, by a secant starting near $x/2$. Thus
$$
 |g(t)-G(t)|\le Cb e^{-t},\quad |g|+|g'|\le Cb,\quad g''\ge-Cb .
$$
The derivative bounds mean almost everywhere for the first and in distributions for the second. Between knots use $g''=p^2 g+(2p+1)e^{pt}(2e^t)A'(2e^t)$, and at knots the derivative jumps upward.

Divide this half-line into intervals $J_i$ of length $\log2$. Put $d_i=\operatorname{osc}_{J_i}g$ and $D_i$ the oscillation over the interval together with both neighbors. Omit the first interval, which costs $O(b)$ in oscillation. On $J_i$,
$$
               |g'|\le C\sqrt{b D_i}\quad\text{a.e.}
$$
Indeed compare on both sides at distance $c_0\sqrt{D_i/b}$, choosing $c_0$ small enough to stay within the three intervals. The tangent can overshoot the value at distance $h$ by at most $Cb h^2/2$ by the lower second derivative bound. The case $D_i=0$ is immediate.

Write $v_i$ for the drop of $M$ on $J_i$. If $v_i\ge d_i/4$, charge $d_i^{3/2}$ to $C\sqrt b\,v_i$. Otherwise at one extremum $g$ differs from $M$ by at least $3d_i/8$. On a subinterval of length at least $c_1 d_i/\sqrt{bD_i}$ inside $J_i$ the difference is at least $d_i/16$, using the derivative bound and the total drop there. Choose $c_1$ small using $d_i\le D_i\le Cb$. Skip zero oscillations. Hence in this case
$$
      d_i^{3/2}\le C\sqrt b\, (D_i/d_i)^{1/2}\int_{J_i}|g-M| .
$$
For $D_i\le K d_i$ sum this using the first-norm bound, with fixed large $K$. For $D_i>Kd_i$ bound $d_i^{3/2}$ by $K^{-3/2}D_i^{3/2}$. Since $D_i\le d_{i-1}+d_i+d_{i+1}$ these terms absorb into the left sum when $K$ is sufficiently large. Apply first to finite initial sums, allowing the one extra boundary term $O(b^{3/2})$, then take the limit. This proves (1) after multiplying $g$ by $2^p$ and sampling at $\log(n/2)$. It also bounds the sum of the $3/2$ powers of the oscillations of $G$ on these intervals by the exponentially small interpolation error. The intervals further left cost a geometric sum using $G(t)\le Cb e^{pt}$.

Take $M_n=2^p M(\log(n/2))$. To pass the first-norm bound to (2), integrate from $\log(n/2)$ to $\log((n+1)/2)$. The length is comparable to $1/n$. The errors in the average are at most $Cb/n$ for $g$ by the derivative bound and the corresponding drop for $M$ by monotonicity. This proves (2). Finally FR yields
$$
  Y_n=2 X_n-2^{-p}X_{2n}+O(n^p e^{-24\alpha n})
$$
for $\alpha n$ sufficiently large, with $A_1(n)=a_\beta(n)$ after space first. This is a bound on the error for either spatial upper or lower limit, using the fixed-period thermodynamic identity of [SC170i §3](signed170i.md). At the finitely many earlier periods $0\le Y_n\le2X_n$ by the full nonnegative integral. The sum $\sum_n(M_n-M_{2n})/n$ is bounded by $Cb$ by counting each drop over a factor of two. The dyadic oscillations of the doubled argument are bounded by the next interval's oscillations. This gives (3).

## 4. The entropy charge at all integer widths

Set $c=2/(1+u)$, $d=cu$. We detail the rounding because using only the sparse widths in SH §2 would miss the maxima in (4). At $z=w/c$ replace the rounded width of SH by **any** large integer $w$, $r=\lfloor dz\rfloor$. Then
$$
             Z_w\le C[-E(\log z)]_++Cb_* z^{p-1/2}.                   \tag{6}
$$
Indeed RE (1) bounds $(5/6)w^a Z_w$ by $2Q+P+5U-12H+Cb_*$, with the notation of RE, enlarging the constant to make the upper nonnegative. For $2Q$ apply SM to nearest halves at every node. If $v,v'$ are the two children, the new charge beyond the mean of $2Q(v),2Q(v')$ is
$$
             [P_1(2v',v)+P_1(2v,v')]/2+Cb .
$$
At depth $j$ through $R=\lfloor(\log_2 z)/2\rfloor$ each child differs from $y_j=cz/2^j$ by at most one. By PS (3), each rectangle costs at most
$$
              y_j F(y_j)+2\int_0^{y_j} F(x)\,dx+Cb .
$$
For the length coefficient use $2v'-v=y_j+O(1)$ and the one-step secant bound in SH §2. For the sum change the endpoint by at most two with $F\le Cb$. The weights at each depth sum to one. The terminal cost is $O(b\sqrt z)$ by the linear bound of SH §2. For the direct terms $P+5U$ use PS and $r=dz+O(1)$, and use $H=wF(z)+O(b)$ by convexity since $w+r=2z+O(1)$. Extending the sum of positive charges gives the right side of SH (4) times $z$ plus $O(b_*\sqrt z)$. Its main part minus $12czF(z)$ is exactly $-12c z^a E(\log z)$ by the weighting in SH (6). This proves (6).

The first sum of (4) follows from integrability of $E$ and a sampling estimate. For $0\le h\le1/w$, $t=\log(w/c)$, $|E(t+h)-E(t)|\le Cb w^{-p}$. In fact $G(y)$ changes over this increment by at most $Cb(h+\min(1,e^{-y}))$ by interpolation at large arguments and boundedness elsewhere. Integrate at $y=t-x$ against $\mu$. The required moment $\int e^{px}\mu(dx)$ is finite since the continuous rate and the geometric exponent of SH are $a>p$. Thus replacing each sample by its average through the next one costs a summable amount with the stated weights.

For the second sum use
$$
     |E(t)|\le\int |G(t)-G(t-x)|\,\mu(dx).
$$
For $t$ in any one interval of length $\log2$ the difference costs the sum of the oscillations there and in the preceding $\lceil x/\log2\rceil+1$ intervals of the same grid. Hence the sequence of interval suprema has $\ell^{3/2}$ norm at most $Cb$ by the triangle inequality, §3 and the finite first moment. A fixed shift of the grid costs at most two neighboring intervals. Now use (6), summing the geometric errors and paying for bounded widths by RE and the fixed-size bounds of SH. This proves (4).

A vanishing coefficient may still leave a power law. For example $A(n)=n^{-3}$ has finite sums of the forms (1)–(3) for the corresponding full difference. These estimates control absolute changes on the scale $n^{-p}$ and permit a vanishing relative loss per lattice step. A positive physical rate, total matching and the simple vacuum remain open.
