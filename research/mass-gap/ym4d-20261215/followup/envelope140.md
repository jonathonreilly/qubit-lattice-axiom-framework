# EC140. A four-box heat bound with the period as long as the shortest side

21 December 2026. Working conditional proof, independent verification open. Pure isotropic four-dimensional Wilson SU(2), face cost $\beta(1-\operatorname{ReTr}U_p/2)$ at $0<\beta<\infty$, probability Haar. Use the physical transfer including the two spatial halves, temporal link integrations and gauge projection, divided by its own ordinary Perron eigenvalue in each periodic spatial rectangle $B$. Write $R_B$ for this transfer, $P_0$ for the average of the eight spatial flat signs, $\Pi_\Omega$ for the Perron projection and
$$
                   \theta(t;B)=\operatorname{Tr}P_0R_B^t-1 .
$$

## 1. The test and the gain

At a fixed coupling take any even $n\ge8$. Assume at the four sorted triples with sides $n,6n$ that
$$
                   \theta(n;B)\le d=4^{-9}.                         \tag{1}
$$
One may also start from any integer $4\le M\le n$ with $\theta(M;B)\le4^{-9M/n}$ on each box. Indeed the sum over all excited neutral levels obeys $\theta(n)\le\theta(M)^{n/M}$. The reverse implication does not follow by powering. For example split the time-$n$ excess equally over two abstract levels and take $M<n$.

* At excess $1/4$ take $n=9M$ for even $M$. The largest side is $54M$, versus $128M$ for [G4](four138.md) at its smallest allowed aspect. This cuts the largest volume by a factor exceeding thirteen. It also changes the shapes.
* Keeping [G6](grid138.md)'s four boxes at $n=32M$, even excess $.67$ suffices at $M$. A late level of arbitrarily small physical energy still defeats the bound. Section 4 gives a two-replica test.

Put $C=7^3$ and $\alpha=\log(1/(C^2d))>\log2$. Then
$$
 \|R_{l^3}(P_0-\Pi_\Omega)\|\le e^{-\alpha/n}\qquad(l\ge2n).        \tag{2}
$$
The stationary comparison of [NF138](match138.md) and the finite calibration of [AP138](application138.md) apply as specified below. The central improvement is to start with just the corners and **discard the short end** at each extension. No initial interpolation through spatial sizes near $n$ is needed. At the new short end $2n$ even the omitted second moment is affordable. One weak bound at a shorter time followed by powering in the existing G6 result would require a larger volume.

## 2. A one-side estimate at the full time

With arbitrary fixed spectators and integer $4\le x\le N$ assume
$$
       \max\{\theta(x;N),\theta(x;6N)\}\le h\le1/5000 .
$$
We prove, on exactly the crossed Wilson expansion of [P9.3](plateau9.md) and [CR137 (3)](critic137.md),
$$
       \boxed{\ \theta(x;y)\le7h\quad(2N\le y\le12N),\qquad
                             N\kappa(x)\le 2\sqrt h.\ }             \tag{3}
$$
Here $\kappa$ is the nonnegative decreasing ordinary log top with its linear asymptote removed. Take all lengths integral. Use
$$
 z(x,y)=e^{x\kappa(y)}(1+\theta(x;y))
       =\tfrac14\sum_i e^{y\lambda_i(x)},\quad
 X_i=e^{N\lambda_i(x)},\quad q=X_1=e^{N\kappa(x)},\quad U_j=z(x,jN).
$$
Keep every multiplicity in decreasing order and pad with zeros. The factor $1/4$ for *each* term comes from the four transverse twist choices after the other bit projects to even parity. Throughout $1\le j\le6$ we have $1\le U_j\le q(1+h)$ by convexity and $x\le N$. Also $U_6\le(1+h)U_j$ by monotonicity of $\kappa$, and $q^5\le4(1+h)$, giving $q\le4/3$.

First we need a small omitted mass $L=\sum_{i>4}X_i$. [G6 (4)–(6)](grid138.md) before its smallness step gives, with $P(v)=1+2v+3v^2+4v^3+5v^4$,
$$
 \begin{aligned}
 Y^2&=\sum_{i\le4}(X_i-1)^2P(X_i)
 \le20h q(1+h)+\sum_{i>4}X_i^5(6-5X_i),\\
 q&\le1+Y/\sqrt{15},\qquad
 L\le\sqrt{c(v)}Y+4qh,\qquad c(v)=3/5+3/P(v).
 \end{aligned}                                                       \tag{4}
$$
The last bound holds for any $v$ with $0\le v\le X_4$ by weighted Cauchy on $3(q-1)+\sum_{i=2}^4(1-X_i)+4qh$. In particular use it separately at every omitted $v=X_i$. If $(6-5v)_+v^3 c(v)\le a$ on that list, then
$$
                 Y^2\le20h q(1+h)+a(Y+4qh/.77)^2.                    \tag{5}
$$
For $L>0$ divide each tail term by $v/L$ for $v>0$, use $v\le L$, then (4) and $\sqrt{c(v)}\ge\sqrt{.6}>.77$. Average with those weights. For $L=0$ the inequality is immediate.

The following successive bounds are rational, using $\sqrt h<1/70$.

| $a$ | upper on $q$ used | new upper on $Y$ | lower on $X_4$ | upper on $L$ |
|---|---|---|---|---|
| $.98$ | $4/3$ | $.60$ | $.79$ | $.60$ |
| $.80$ | $1.16$ | $.18$ | $.95$ | $.17$ |
| $.11$ | $1.05$ | $5\sqrt h$ | $.98$ | $4.6\sqrt h$ |

Use G6 (6) in the first row. For $0\le v\le.60$ the polynomial $.80P(v)-(6-5v)v^3(.6P(v)+3)$ has strictly positive degree-eight Bernstein coefficients on that interval. For $v\le.17$ use $21.6v^3$. In each row the displayed positive trial $Y$ makes the right side of (5) strictly smaller than its square, so the bound follows by division by $Y^2$. The lower on $X_4$ uses $(1-v)^2P(v)=5v^6-6v^5+1$ decreasing on $[0,1]$. Return to (4) for the last column. One can always take $h>0$ and send it down to zero.

Now change the comparison to the third and sixth moments. Write $A=U_6-1$, $B=U_3-1$ and
$$
 H=\sum_{i\le4}(X_i^3-1)^2
 \le4(A-2B)+2L^3,\qquad A\le (1+h)B+h.
$$
Thus $H\le4h+2L^3$. Applying weighted Cauchy once more to $L$ using $X_i^3-1$ gives
$$
 L\le\sqrt{1+3/(1+.98+.98^2)^2}\sqrt H+4qh
       \le1.17\sqrt{4h+2L^3}+4.2h .
$$
From $4.6\sqrt h$ this lowers $L$ first to $3.2\sqrt h$ and then to $2.7\sqrt h$. Consequently $\sqrt H\le2.15\sqrt h$, $q^3\le1.031$ and $A\le3h$ since $(1-h)B\le h+L^3/2$. This proves the slope bound in (3), even with slack.

At the new short end apply concavity of $s^{1/3}$ to the leading four sixth powers, and at the long end use $v^2-1=2(v-1)+(v-1)^2$ with $v=X_i^6$ on the same four. Then
$$
 \begin{aligned}
 U_2-1&\le A/3+L^2/4\le3h,\\
 U_{12}-1&\le 2A+(2.031)^2(A-2B+L^3/2)+L^{12}/4\\
 &\le 2h+(2.031)^2(h+L^3/2)+L^{12}/4\le7h .
 \end{aligned}
$$
In the second line use $(X_i^6-1)^2\le(2.031)^2(X_i^3-1)^2$. In the third line the coefficient of $B$ after substitution is negative. Convexity in $y$ and $\theta(x;y)\le z(x,y)-1$ give (3). A bound on $L$ alone would leave a square-root error if the new interval began at $N$.

## 3. Enlargement, pressure and matching

Set $N=2^j n$, $b_j=C^{-2}\exp(-\alpha 2^j)$, so $b_0=d$ and $b_{j+1}=(C b_j)^2$. Start with the four corners at time $N=n$. Apply (3) to change the first side from the pair $\{N,6N\}$ to every integer in $[2N,12N]$ at the same time $N$. Then do the same for the second, then the third side with the previous choices held fixed. The largest input is $49 b_j\le49d<1/5000$. This yields
$$
                 \theta(N;B)\le C b_j
                     \quad (B\text{ with sides in }[2N,12N]).
                                                                    \tag{6}
$$
Power to $2N$ on the new rectangles. This gives $b_{j+1}$, hence the next corners. Induction proves (6), and the $N$th root bounds every centered neutral eigenvalue by $e^{-\alpha/n}$ for cubes of all integer sides at least $2n$. This proves (2). Neither the initial interpolation through short sides nor the old seed aspect enters.

For $j\ge1$ at time $N$ the $b_j$ estimate already holds throughout $[N,6N]^3$. Use (3) with $x=N$ and spectators anywhere in $[N,2N]$. Enlarging each side of $N^3$ to $2N$ successively decreases the ordinary log top per site by at most $2\sqrt{b_j}/N^4$ per step, by the definition of $\kappa$. Sum at dyadic scales and use the monotonicity and pressure limit of [G6 §4](grid138.md). Uniformly on $[N,6N]^3$ the log top per site lies above bulk by at most $C_1N^{-4}e^{-\alpha 2^j/2}$.

For the shorter return at the stationary comparison one may repeat the **last five** enlargements with time growth $3/2$ in place of $2$. At large $j$ start with sides $N/32,6N/32$, time $N/32$ and $b_{j-5}$. Each step maps $b$ to $(Cb)^{3/2}$ and doubles the spatial scale. All times used are integers for $j\ge10$ and the input time never exceeds the shortest side. All five inputs tend to zero, so (3) applies throughout for sufficiently large $j$. At final time $(3/4)^5N<N/4$ this yields
$$
 \theta(\lfloor N/4\rfloor;B)\le C_2\exp[-\alpha(3/4)^5 2^j]
              \qquad(B\text{ with sides in }[N,6N]).
                                                                    \tag{7}
$$
Powering up to $\lfloor N/4\rfloor$ only decreases the excess. The constants in these last two estimates are absolute.

Consequently [NF138 (1)](match138.md) at $L=N$ gives uniqueness among translation-invariant Gibbs laws at this coupling, on its existence inputs. At the [CQ111 first finite crossing](calibrate111.md) let $n/m\to D_*\in(0,\infty)$ with $m$ dyadic, spacing $1/m$, and impose (1) along this sequence. Keep AP138's motion and coupling upper inputs. The bounds above give its two dyadic estimates (take $\epsilon=e^{-\alpha 2^j/10}$ in AP138 §1, enlarging constants). In particular the pressure exponent exceeds twice the chosen one. The flux comparison in [FX138 §§1–2](flux138.md) and AP138 on the ordinary $m^{12}$ cube therefore works with $O(e^{-c m^{11}})$ error on the stated fixed physical windows. In the stationary argument take space first at each coupling. The centered contraction from (2) then passes at every fixed physical increment $T>0$ to the common strictly buffered completion of AP138 §2. Its norm ratio is at most $e^{-T\alpha/D_*}$ on every nonzero survivor, including after any prior wait. This would give a simple vacuum and nonzero moving complement on that completion. No assertion is made on extra sectors outside it or on interacting field identification.

## 4. A weaker two-replica requirement

In particular at $n=32M$, $8\mid M$, $M/m\to A>0$, put $z=.67$ and $\tau=(1+z^2)/(1+z)^2=14489/27889<.52$. On these four original G6 laws it suffices that
$$
               \liminf_m\min_B S_2(B)>\tau ,                  \tag{8}
$$
where $S_2$ is [FD138 §2](lifts138.md)'s purity of the squared singular weights of the entrywise root of the joint law. Use complete projected antipodes, [FA139 §5](finite139.md)'s complete finite rows or [FR138](finite138.md)'s noisy records, under their respective inputs. In every case the true transfer uses a separately averaged eight-sign projection in each arc. If the largest weight is $p\le1/2$, purity is at most $1/2$. Otherwise it is at most $p^2+(1-p)^2$, increasing on that interval. Thus (8) forces $p>1/(1+z)$ with fixed slack. For complete rows $p=(1+\theta(M;B))^{-1}$. FA139 gives a vanishing discrepancy for its finite rows, or use FD138 (2) for the noisy records. Hence $\theta(M;B)\le z$ eventually, and $z^{32}<4^{-9}$. For finite records the bounded two-pair score in FD138 (5)'s proof uses two **independent** circles. Reuse of a single draw would make the swap trivial. This argument does not bound sampling or summation cost inside a pair, or require discarding any rare returns.

On a single abstract centered level with $e^{-ME}=.6$ the complete two-pair test (8) passes even though the $1/4$ bound at $M$ fails. A second level with $ME\to0$ forces $p\le1/2+o(1)$ even with arbitrarily small stationary mass. The zero-deleted parity control with energy at most $4\pi/(6n)$ on the largest cube contributes at least $e^{-2\pi/3}>4^{-9}$ at time $n$ and violates (1). Its time-$M$ contribution at $n=32M$ is greater than $.67$ as well.

**Decision.** Attack (8) at the calibrated longer fixed interval using the complete law or the noisy records on these recomputed boxes. Where a $1/4$ estimate is more accessible, use $n=9M$ and retain every surviving direction. The known per-site estimates still permit (8) to fail. The shorter-side criterion does not give the sign at any physical time.

[Exact checks](envelope140.py) cover the new scalar and power budgets and a failed change from nine to eight. The source search continued G6 and RT139 on crossed projected moments, main code for Wilson neutral extrapolation, open PRs for Wilson transfer neutral and the literature for finite-size mass criteria with positive twisted moments. No additional theorem from those searches enters. The coefficient $1/4$, slope monotonicity and physical comparisons are inputs from the specific branch proofs linked above.
