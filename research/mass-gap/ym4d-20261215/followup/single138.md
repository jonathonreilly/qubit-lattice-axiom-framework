# SC138. A single projected cube with smaller aspect cost

21 December 2026 UTC. Working conditional result on the isotropic four-dimensional Wilson SU(2) theory of [CR137 §§1–2](critic137.md). Use probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$, both spatial half weights, temporal integrations and gauge projection. At each fixed $0<\beta<\infty$ divide the full transfer by **its own** Perron eigenvalue in each spatial rectangle $B$. Write $\theta(t;B)=\operatorname{Tr}P_0 R_B^t-1$ with the eight-sign average $P_0$.

Suppose for some even $n$ and integer $M$ that
$$
              4\le M\le 2^{-17} n,\qquad \theta(M;n^3)\le1/4.       \tag{1}
$$
Then $\theta(320M;B)\le1/5$ on **every** integer rectangle of sides in $[n,4n]$. In particular [G4](four138.md) applies at $320M$. The resulting centered neutral norm at unit lattice time on cubes of all sides $L\ge n$ is at most $e^{-1/(1024M)}$. This relaxes CR137's sufficient side to time ratio by a factor $8192$ and improves its stated neutral exponent by a factor $256$.

## 1. Short enlargement

Hold two spatial spectators fixed. Use CR137 (3),
$$
 U(y)=z(t,y)=\tfrac14\sum_i e^{y\lambda_i(t)}
       =V(y)(1+\theta(t;y)),\qquad
 V(y)=e^{t\kappa(y)},\qquad \lambda_1(t)=\kappa(t).
$$
The nonnegative nonincreasing $\kappa$ is also discretely convex. Indeed for an ordinary torus with long period $b$ and variable spatial length $y$, its log partition divided by $b$ is convex in $y$ by Cauchy on ordinary positive transfer moments in that direction. Send $b$ to infinity with both spectators fixed and subtract the linear bulk part as in CR137. Thus $V$ too is convex and nonincreasing.

For $Y\ge y>t$ let $g(y)=\log(1+\theta(t;y))$. Using the maximal crossed slope, then the secant bound for $\kappa$, then the single top contribution to $U(y)$ gives
$$
 g(Y)-g(y)
 \le (Y-y)\kappa(t)+t(\kappa(y)-\kappa(Y))
 \le \frac{Y-y}{y-t}[y\kappa(t)-t\kappa(y)]
 \le \frac{Y-y}{y-t}[\log4+g(y)].                                     \tag{2}
$$
Use $d=\lfloor 7n/200\rfloor$, $r=.03499\le d/n\le s=.035$.
Extend one side at a time from $n$ to every length through $n+2d$, with previously enlarged spectators allowed. In each row take time $t=kM$, first power the current excess to at most $h$, then bound $\log(4(1+h))\le L$. The last column bounds $(1+h)\exp(2sL/(1-k2^{-17}))-1$ from above.

| $k$ | $h$ | $L$ | New excess bound |
|---|---|---|---|
| 1 | .25 | 1.61 | .4 |
| 2 | .16 | 1.536 | .292 |
| 3 | .158 | 1.536 | .292 |

At fixed box powering uses $\theta(t')\le\theta(t)^{t'/t}$ for $t'\ge t$, by summing nonnegative powers of every nontrivial neutral level.

## 2. Extrapolation after subtracting the moving vacuum

Enlarge the three sides successively from $[n,n+2d]$ to $[n,4n]$. At the current time $t=kM$ abbreviate $w=k2^{-17}\ge t/n$, $\alpha=n\kappa(t)$, $U_i=U(n+id)$ and similarly $V_i$. Suppose the old interval has excess at most $h$. The top at $n$ gives $\alpha\le\log(4(1+h))/(1-w)<3/2$ in every row below. Put $B_*=(1-3w/2)^{-1}$. Then $1\le V_i\le e^{w\alpha}\le B_*$ for $i\ge0$.

Let $\Delta_i=U_i-2U_{i+1}+U_{i+2}$. Each summand in the crossed expansion contributes a nonnegative geometric progression with ratio at most $e^{s\alpha}$. In particular
$$
  (r\alpha)^2/4\le e^\alpha(e^{d\alpha/n}-1)^2/4\le\Delta_0
       \le B_*\big(2h+s w\alpha/(1-w)\big)=:F(\alpha).                \tag{3}
$$
Indeed the vacuum part is at most $V_0-V_1$ by monotonicity, and
$$
 V_0-V_1\le B_* t(\kappa(n)-\kappa(n+d))
 \le B_* t d\,\kappa(t)/(n-t).
$$
The last step uses convexity. Thus $(ra)^2/4>F(a)$ implies $\alpha<a$ by the quadratic inequality.

For integers $j\ge2$ subtract the **same secant extrapolation** for $V$ from that for $U$. Convexity gives $V_j\ge(j-1)V_2-(j-2)V_1$. The coefficient of $U_1-V_1$ is nonpositive. Summing the second differences now gives
$$
 \theta(t;n+jd)\le U_j-V_j
 \le (j-1)B_*h+F(a)\sum_{i=1}^{j-2}(j-1-i)(1-sa)^{-i}.              \tag{4}
$$
For intermediate integer lengths beyond $n+2d$ interpolate the upper values of $U$ linearly, keeping the identical affine lower bound on $V$. This proves the same uniform estimate with $j=86$ since $86d\ge3n$. Bounding $U_j-1$ instead would charge for the absolute displacement of the vacuum.

| $k$ | Powered $h$ | Upper $a$ | Bound from (4) |
|---|---|---|---|
| 40 | $8\cdot10^{-8}$ | .047 | .00255 |
| 100 | $3.4\cdot10^{-7}$ | .11 | .015 |
| 320 | $2.5\cdot10^{-6}$ | .34 | .2 |

[Exact rational checks](single138.py) verify the two tables, including nonintegral power ratios by clearing denominators. Each time change precedes the corresponding enlargement. The first row powers from the full short band at $3M$. This proves the claimed seed for G4.

## 3. Physical scope and choice of test

Use [NF138](match138.md) for the stationary law and [AP138](application138.md) at the finite calibration with length $D=1024M$, since $8\mid320M$ and $320M\le n/32$. On those inputs with $n=O(m)$ and $M/m\to A>0$ the buffered local completion has a simple vacuum and centered edge at least $1/(1024A)$. The bound applies after any wait. A single neutral level of lattice energy at most $4\pi/n$ already contributes more than $1/4$ in (1), as does a level with $M E\to0$, irrespective of its overlap with a chosen observable. No finite charged gap is asserted.

The smaller sufficient aspect still requires a much larger physical volume than G4 at its minimal aspect. Prefer G4 for bounding the seed by direct integration. Use (1) where only a cube law is accessible. The initial excess bound on the calibrated sequence is unproved for either test. This calculation does not give totality in a larger Hilbert space, identify a continuum interacting field, or address general gauge groups.

### Sharper time and concurrent cube result

After this calculation we found the concurrent [one-box proof](onebox138.md) on the same aspect. Both arguments use convexity of the ordinary top correction. That proof reaches the larger band through $6n$ for G6. These are overlapping methods with no independent verification.

For the narrower band needed by G4 one can shorten the final time further to $256M$. Keep $1+\alpha$ from the top exponential on the left in (3), so that
$$
        (1+\alpha)(r\alpha)^2/4\le F(\alpha).
$$
For positive $\alpha$, divide both sides by $\alpha$. The left increases and the right decreases. Thus it suffices that $(1+a)(ra)^2/4>F(a)$, with $\alpha=0$ immediate. Replace the rows of the first and second tables respectively by the following tuples in the same column order.

$$
\begin{array}{rrrr}
1& .25&1.6095&.39908\\
2&.15927&1.5341&.2907\\
3&.15674&1.532&.288\\[3pt]
39&9.38\cdot10^{-8}&.046&.00251\\
97&3.409\cdot10^{-7}&.098&.01277\\
256&1.0044\cdot10^{-5}&.324&.217
\end{array}
$$

The [rational check](single138.py) includes both schedules. This gives $\theta(256M;B)\le .217$ through $4n$, hence length $4096M/5$ and rate $5/(4096A)$ in §3. The original cube must still pass (1). For instance one may use [FD138 (1)–(2)](lifts138.md) on just that cube with its own law at $M$, under the additional divisibility, running and physical scaling assumptions of [FR138](finite138.md). Its proof of the excess bound is per shape. The one-cube alternative trades one law for the much more restrictive aspect.
