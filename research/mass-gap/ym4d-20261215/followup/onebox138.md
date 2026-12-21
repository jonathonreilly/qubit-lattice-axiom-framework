# One projected Wilson cube at a less restrictive aspect

21 December 2026 UTC. Working proof. No independent check. This uses the crossed positive sums of [P9.3–4](plateau9.md) and the four-box implication of [G6](grid138.md). The change from [CR137 (1)](critic137.md) is from $n\ge2^{30}u$ to $n\ge2^{17}u$ for a **single** cube. The seed remains open. No assumption on charged-sector gaps or on $\beta/n$.

## 1. Statement

Use isotropic four-dimensional pure Wilson SU(2), probability Haar, action $\beta\sum_p(1-\operatorname{ReTr}U_p/2)$ at any fixed $0<\beta<\infty$. Use the full gauge projection, temporal integrations, both spatial half weights and each rectangle's actual Perron divisor in the time transfer $R_B$. With $P_0$ the average of the eight spatial flat signs put $\theta(x;B)=\operatorname{Tr}P_0R_B^x-1$. For even $n\ge10^6$, integer $u\ge4$,
$$
 \boxed{\quad u\le2^{-17}n,\quad\theta(u;n^3)\le1/4
       \quad\Longrightarrow\quad
       \sup_{B:\ {\rm sides}\in[n,6n]}\theta(726u;B)<0.058.\quad}        \tag{1}
$$
The lengths in the supremum are integers. Power to $728u$, divisible by eight and at most $n/32$, to obtain G6 (1) on its four shapes. At fixed $u$ the minimum aspect alone permits an $8192$ times smaller spatial side than CR137. One cannot infer the hypothesis on a smaller box by monotonicity of the normalized heat. Using the less restrictive aspect costs a weaker output rate.

## 2. Bound the change of the ordinary top across the starting grid

Hold two spectator lengths fixed. Use the convex decreasing correction $\kappa(y)=E(y)-\ell y\ge0$ from P9, with $E$ the log ordinary raw top at length $y$ and $\ell=\lim_y E(y)/y$. Recall that $E$ is the limit of $(\log W(T,y))/T$ with $W$ the unnormalized ordinary partition. Reading $y$ as time gives integer convexity by positivity. Hence $\kappa$ is convex as well. For fixed time $x=qu<n$, write
$$
 B(y)=e^{x\kappa(y)},\qquad
 z(y)=B(y)(1+\theta(x;y))=\sum_i c_i e^{\lambda_i y},
 \qquad H(y)=z(y)-B(y).
$$
Here $B(y)$ is a scalar and the suppressed lengths are the same in each expression. Every $c_i\ge0$, $\lambda_i\le\kappa(x)$ and the top has weight at least $1/4$. In particular $z$ and $B$ are both convex, while we do **not** assume convexity of $H$.

Take $D>10^{-6}$, $d=\lfloor Dn\rfloor$, $d_*=D-10^{-6}$, $y_j=n+jd$, $w=q2^{-17}<1$, $b=n\kappa(x)$. Suppose $\theta(x;y_j)\le h$ at $j=0,1,2$. We have $B(y)\le e^{wb}$ for $y\ge n$. Convexity of $\kappa$ compares every decreasing secant beyond $n$ with that from $x$ to $n$, whence
$$
 0\le B(y)-B(y+d)\le e^{wb}\delta,\qquad
 \delta=\frac{wbD}{1-w}\qquad(y\ge n).                              \tag{2}
$$
Indeed $\kappa(y)-\kappa(y+d)\le d(\kappa(x)-\kappa(n))/(n-x)$, and multiply by $x e^{wb}$. This estimates the change of the baseline across one grid step instead of paying the whole baseline excess.

Write $\Delta^2 z_j=z(y_{j+2})-2z(y_{j+1})+z(y_j)$. With $c=2h+\delta$,
$$
 \tfrac14 e^b(d_* b)^2 \le \Delta^2 z_0
       \le e^{wb} c,\qquad
 b^2\le\frac{8h}{d_*^2}+\frac{4wD}{(1-w)d_*^2}b.                     \tag{3}
$$
The lower bound retains the top term and $e^{d\kappa(x)}-1\ge d_* b$. The upper uses $0\le H_j\le e^{wb}h$ at the three points and $\Delta^2 B_0\le B_0-B_1$. Use $e^b\ge e^{wb}$ before solving. All further uses may take the positive upper root of (3).

Each second difference of $z$ is a nonnegative sum of geometric terms with ratios at most $e^{Db}$. Subtracting the convex baseline only **reduces the upper bound**. Thus $\Delta^2 H_j\le e^{wb+jDb}c$. For $k\ge2$ summation starting with $(1-k)H_0+kH_1$ gives
$$
 H_k\le e^{wb}T(k),\qquad
 T(k)=kh+\tfrac12 k(k-1)e^{(k-2)Db}c.                                  \tag{4}
$$
Set $T(1)=h$. At index zero use $H_0\le e^{wb}h$ separately. For a desired upper length $an$, set $J=(a-1)/d_*\ge2$, $k=\lfloor J\rfloor$, $\xi=J-k$. Then
$$
 \sup_{n\le y\le an}\theta(x;y)
   \le e^{wb}[(1-\xi)T(k)+\xi T(k+1)+\delta].                        \tag{5}
$$
Indeed interpolate **$z$** at the actual grid coordinate $(y-n)/d\le J$. The linear interpolation of $B$ exceeds its true value by at most the drop across that step, bounded by (2). The bounds of (4) increase with the grid coordinate, using $h$ at indices zero and one. Finally $\theta\le H$. These steps allow arbitrary even $n$ in the stated range and all spectators. Discarding the interpolation error based only on the convexity of the two separate terms would be invalid.

## 3. Six extensions

Start at time $u$. For an increase of one side from $n$ to $y\le1.03n$, P9.4 bounds $\log[4(1+\theta(u;y))]$ by $\log[4(1+\theta(u;n))]$ times $y/(n-u)$. Apply it once per side. On $[n,1.03n]^3$ the initial upper for $\theta$ is therefore
$$
 h_0=\tfrac14\exp\!\left[1.609438\left(\frac{1.03}{1-2^{-17}}\right)^3\right]-1
        <0.452
$$
since $\log5<1.609438$. Use $h_0$ itself, rounded **up** as in the certificate. At each row power the previous uniform bound on the current rectangle of lengths to $q/q_{\rm old}$, obtaining $h$ at time $qu$. Apply (3)–(5) to one axis, retaining all current spectators. The first three rows cover the three axes in order, then repeat the order. The output interval for the current side is $[n,an]$, starting with $q_{\rm old}=1$.

| $q$ | $D$ | $a$ | Upper for $b$ | Upper for new $\theta$ |
|---:|---:|---:|---:|---:|
| 20 | .015 | 1.5 | .090 | .000258 |
| 39 | .015 | 1.5 | .112 | .000400 |
| 74 | .015 | 1.5 | .211 | .001502 |
| 149 | .25 | 6 | .028 | .002638 |
| 306 | .25 | 6 | .051 | .009554 |
| 726 | .25 | 6 | .109 | .057074 |

These displayed bounds are separately rounded for reading. The executable [rational certificate](onebox138.py) supplies the exact propagated ceilings. On grid $10^{-14}$ round each exponential and power up. Bound $e^z$ through degree 24 plus $z^{25}/(25!(1-z/26))$ for $0\le z<26$. Bound roots by integer bisection and verify the quadratic by substitution. The final ceiling is $142684669103/2500000000000$. The grid of times and lengths was chosen by exploring the inequalities numerically, then certified with rational bounds. There is no fit to physical data. A second calculation by the same-family critic charged the entire last grid step, obtaining the weaker $0.114<1/4$. The certificate checks scalar arithmetic on the proof inputs. It does not evaluate a Wilson trace.

## 4. Decision and limits

The enlargement in (1) and [the converse](converse138.md) now imply FP136 (2) at its **original tolerance and new fixed sizes** from this single input. For a single projected forecast use NP137 (1) or its second row of (6) on its local hypotheses with this new aspect. Their reductions to $\theta(u)\le1/4$ do not themselves need the older aspect. Likewise [FD138 (1)–(2)](lifts138.md)'s strictly negative determinant test now suffices on **one** projected cube with $u\le2^{-17}n$ on its own FR138 hypotheses. Compute the true label law with both seams and its own normalization. No claim of a favorable determinant is made.

On G6 and [NF138](match138.md) the stationary uniqueness and reflected vacuum implication at fixed cutoff now applies. For $u/m\to A>0$, $n/m\to D_0\in(0,\infty)$ use the common spatial-limit and fixed-time refinement there. The strictly buffered, bounded-second-norm completion has conditional centered edge at least $5/(16\cdot728A)$, including every prior wait. The proof of a nontrivial interaction and totality outside this completion is separate. The seed would count a hidden neutral level even on a set of vanishing stationary mass. Its weight tends to one at bounded physical time if its physical energy tends to zero. The parity-even massless control contributes at least $e^{-4\pi u/n}>1/4$. Neither can pass. A one-step test of a single observable can miss both.

**Reassessment.** Using the bound $B(n)-1$ instead of (2) loses the small width of the initial grid. A direct extension from the initial interval to six in every direction at the same time has prohibitive amplification in this calculation. Resetting by powers on the same box and using two widths leaves explicit slack. No impossibility at larger aspects follows. The four G6 tests at $1/32$ still use much smaller largest boxes at a given period. The single-box alternative is useful when only one shape is accessible. The source search for this step covered the crossed positive arguments in P9, CR137, GR137 and G6, and the concurrent [EX138](exclusion138.md) which treats the different range $\beta/n\to\infty$ at larger aspects. No outside result supplies the initial neutral estimate.
