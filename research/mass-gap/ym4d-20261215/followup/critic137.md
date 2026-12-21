# CR137. From one neutral seed to the ordinary pressure by positive moments

21 December 2026 UTC. Working proof on the crossed transfer expansion of [P9](plateau9.md) and the pressure limits of [TP65 §1](pressure65.md). Same-family exploration. The neutral seed and interacting identification remain open.

## 1. One box and an explicit aspect

Use [SP136](slope136.md)'s pure isotropic four-dimensional Wilson SU(2) theory with probability Haar, face cost $\beta(1-\operatorname{ReTr}U_f/2)$, $0<\beta<\infty$, integrated temporal links, gauge projection and both spatial half weights. For each periodic spatial rectangle $B$, divide its full time transfer by its own Perron eigenvalue to obtain $R_B$. Write $P_0$ for the average of the eight spatial flat signs, $\Pi_\Omega$ for the Perron projection,
$$
 \theta(x;B)=\operatorname{Tr}P_0 R_B^x-1,\qquad
 a(x)=\lim_{L\to\infty,\ L\ \mathrm{even}}L^{-3}\log\operatorname{Tr}R_{L^3}^x .
$$
Suppose that for even $n$, integer $u$,
$$
            4\le u\le 2^{-30}n,\qquad \theta(u;n^3)\le1/4 .       \tag{1}
$$
At each fixed coupling with such a seed,
$$
 \begin{split}
 \|R_{L^3}(P_0-\Pi_\Omega)\|&\le e^{-1/(2^{18}u)}\qquad(L\ge n),\\
 a(T)&\le C T^{-3}e^{-T/(2^{19}u)}\qquad (T=2^j n,\ j\ge0).
 \end{split}                                                        \tag{2}
$$
The second line uses **all** levels. On [DB130 (3)](doubling130.md)'s phase, information and tail premises, the centered phase rate in physical units is at least $m/(2^{19}u)$ at spacing $1/m$. This gives $1/(2^{19}A)$ when $u=M$ and $M/m\to A>0$. For [CB136 (3)](blind136.md) take $u=10M$ instead, with the corresponding factor ten both in the aspect and the rate. The physical sizes can be large fixed constants. No lower bound on the charged finite-box gap enters.

We use the individual crossed weights in P9.3, then its positive second differences with a new estimate of the term involving the top. This supplies an alternative to [J9](joint9.md)'s simultaneous propagation. The pressure argument also improves the exponent in SP136 directly on the inputs of its (3).

## 2. A slope bound using five spatial lengths

Fix two spectator sides. Let $E(y)$ denote the log of the ordinary raw time top with remaining spatial length $y$, $\ell=\lim_y E(y)/y$, $\kappa(y)=E(y)-y\ell$. Use P9's nonnegative nonincreasing $\kappa$. Abbreviate the remaining spatial argument by $y$. In the crossed direction
$$
 z(x,y)=e^{x\kappa(y)}(1+\theta(x;y))=\tfrac14\sum_i e^{\lambda_i(x)y},
 \qquad \lambda_1(x)=\kappa(x)\ge\lambda_2(x)\ge\cdots .          \tag{3}
$$
Indeed after fixing each of the four tangential choices, the other bit selects the even space in that transfer. The coefficient on **each** surviving level is $1/4$, counting repetitions. The ordinary unsigned Perron term is present. The first expression uses the entire raw time-neutral sum with only the common factor $e^{\ell xy}$ removed. In particular for $y>x$,
$$
         (y-x)\kappa(x)\le\log[4(1+\theta(x;y))].
$$

Let $4\le x\le N$ be integers. If $0\le h\le10^{-5}$ and $\theta(x;kN)\le h$ for $k=1,2,12,13,32$, then
$$
                           N\kappa(x)\le 2\sqrt h .                 \tag{4}
$$
Put $\alpha=N\kappa(x)$, $q=e^\alpha$, $X_i=e^{N\lambda_i(x)}$, $p_i=X_i/q$, $U_k=z(x,kN)$. Then $X_1=q$ and $1\le U_k\le q(1+h)$ at the indicated points. The point $32$ gives $\alpha\le\log(4(1+h))/31<1/20$. Also
$$
 \sum p_i\le4(1+h),\qquad
 \sum p_i(1-p_i)\le4(1+h-e^{-2\alpha})\le8\alpha+4h .
$$
If $p_5\ge1/2$ the second sum would be at least $(5-4(1+h))/2$, a contradiction. Pad by zeros if needed. Thus $X_i\le0.53$ beyond the first four, and their total is at most $2q(8\alpha+4h)\le17(\alpha+h)$. The omitted part $V$ of $U_{12}$ obeys
$$
       V\le 0.53^{10}\,17^2(\alpha+h)^2/4\le0.27(\alpha^2+h^2).
$$
For any $X\ge0$ we have $X^{13}\ge1+(13/12)(X^{12}-1)$. At $X=q$ the excess is $13\int_0^\alpha e^{12v}(e^v-1)\,dv\ge13\alpha^2/2$. Summing over the four terms and using monotonicity of $\kappa$ gives
$$
  1+\tfrac{13}{12}(U_{12}-1-V)+\tfrac{13}{8}\alpha^2
       \le U_{13}\le(1+h)U_{12}.
$$
With $1\le U_{12}\le1.07$ this proves (4). On SP136 (3) alone, use $x=N=T$ and $h=e^{-T/n}$ for late $T$ to obtain $a(T)\le C T^{-3}e^{-T/(2n)}$ by its pressure telescoping.

## 3. Extending a single side

The following details give explicit constants in (1). At fixed time $x$ take $y_j=r+jd$, with $r,d$ positive integers, all three initial $z_j=z(x,y_j)$ in $[1,1+F]$. Put $b=r\kappa(x)$. The second differences are sums of nonnegative terms, each a geometric progression of ratio at most $e^{d\kappa(x)}$. The first second difference is at most $2F$ and the top alone contributes at least $(db/r)^2/4$. Hence
$$
 b\le\sqrt8(r/d)\sqrt F,\qquad
 \theta(x;y)\le[1+J+J^2 e^{(J-2)db/r}]F\quad(r\le y\le r+Jd) .     \tag{5}
$$
Here $J\ge2$ is integral. Sum the first differences and use convex interpolation between grid points, with $\theta\le z-1$.

For the initial broadening, let $\theta(x;y)\le h$ at the three points, $w=x/r$, $h\le10^{-6}$, $w\le2^{-13}$, $b\le1.4$. Then we can take
$$
         F=(1+h)e^{wb}-1,\quad F\le h+1.01wb,\quad
         \sqrt F\le\sqrt h+1.01\sqrt8(r/d)w .                    \tag{6}
$$
This uses $\kappa(y_j)\le\kappa(x)$ and then (5). The square in this estimate matters for keeping the starting aspect explicit.

**Start.** Increase each of the three sides of the seed separately up to $n+\lfloor n/20\rfloor$ at time $u$. If $g(y)=\log(1+\theta(u;y))$, (3) gives
$$
 g(y)-g(n)\le(y-n+u)\kappa(u)\le0.052(\log4+g(n)).
$$
Hence $\theta\le 5^{1.052^3}/4-1<2/3$ throughout this band. At $x_0=64u$ the bound is $(2/3)^{64}< (1/20000)^2$. Powering here and below uses $\theta(v;B)\le\theta(x;B)^{v/x}$ for $v\ge x$ on the same box.

**First three extensions.** With $x_i=64\,2^i u$, $i=0,1,2$, extend one side at a time to $[n,2n]$, retaining the other bands. Use $r=n$, $d=\lfloor n/40\rfloor\ge n/41$, $J=41$. The three initial points fit the old band. We have $w\le2^{-22}$, $h=(1/20000)^2$, $b\le1.4$ by (3) at $n$. The multiplier in (5) is below $7000$ and (6) gives
$$
         \theta(x_i;y)\le7000(1/20000+118\,2^{-22})^2 <1/20000 .
$$
Double the time after each extension, restoring the bound $h$.

**Next twelve extensions.** For $q=0,1,2,3$ take $B=2^{q+1}n$. In three successive steps $i=3+3q,4+3q,5+3q$, grow the three sides from $[n,B]$ to $[n,2B]$ at times $x_i$. Take $r=B/2$, $d=B/4$, $J=6$, $h=10^{-6}$. These are integral lengths since $n$ is even. Now $w\le2^{11+2q}u/n\le2^{-13}$ and $b\le0.7$ by (3) at $B$. The multiplier in (5) is below $320$. On the extension,
$$
         \theta(x_i;y)\le320(10^{-3}+6\,2^{-13})^2<10^{-3}.
$$
The earlier interval already has the smaller bound. Double the time after each step. At $x_{15}=2^{21}u$ the bound $10^{-6}$ holds on $[n,32n]^3$.

## 4. Induction without an additive error

Let $N=2^j n$, $t=2^j\lfloor n/4\rfloor$. Assume $\theta(t;B)\le\epsilon$ throughout $[N,32N]^3$. Raise time to $x=2t$. For one side extension from $[N,32N]$ to $[N,64N]$, let $h$ bound $\theta(x)$ on the old interval with the two current spectators. At time $2x\le N$, the input for (4) holds with $h^2$, so $N\kappa(2x)\le2h$. For every $y\ge N$ we have $x\kappa(y)\le h$. Thus at the three initial points of (5), $r=16N$, $d=8N$, $J=6$, we may use $F=(1+h)e^h-1\le3h$ for $h\le10^{-5}$. Here $b\le0.71$ from (3) at $32N$, so the multiplier in (5) is still below $320$. One extension costs at most $1000h$. Starting with $h=\epsilon^2$, the three extensions cost at most $10^9\epsilon^2$. The next intervals $[2N,64N]^3$ are contained in the result. The use of **twice the current time** at (4) prevents the square root from degrading the iteration.

Initially take $\epsilon_0=(10^{-6})^{\lfloor n/4\rfloor/(2^{21}u)}$. Since $\lfloor n/4\rfloor\ge n/5$,
$$
 -\log(10^9\epsilon_0)\ge 12n/(5\cdot2^{21}u)-27\ge n/(2^{20}u).
$$
Iterating gives $\epsilon_j\le10^{-9}e^{-N/(2^{20}u)}$, validating all smallness restrictions. For $N\le L<2N$ bound any excited neutral eigenvalue at time $t$ by $\epsilon_j$ and take the $t$-th root. This proves the first line of (2).

For the pressure take $T=N$ and arbitrary spectators in $[T,2T]$. At time $T$ the neutral excess is at most $\epsilon_j^4$ over the required lengths. By (4), $T\kappa(T)\le2\epsilon_j^2$. As in SP136 §3, enlarging a side from $T$ to $2T$ decreases the log top per spatial vertex by at most $\kappa(T)/T^3$ for these spectators. Enlarge three sides in turn and sum over dyadic scales. The result is at most $C T^{-4}e^{-T/(2^{19}u)}$ above the infinite pressure. Extending just two sides to infinity decreases the pressure and leaves excess $a(T)/T$ by TP65 §1. This gives the second line of (2).

At fixed cutoff take space first for each period. In DB130 (3) use the late periods with pitch fixed before increasing pitch. The resulting operator bound holds on the entire centered phase space, so it applies after any prior wait. On a common fixed-time Gram refinement of these phases with $u/m\to A_0\in(0,\infty)$, the norm after any additional $v>0$ is at most $e^{-v/(2^{19} A_0)}$ times the prior norm. This excludes a second invariant in that completion. States outside it and identification with the interacting continuum remain separate.

## 5. Failure tests and sources

The square root in (4) is necessary for the five-point data alone. For small $d>0$ take the five $X_i$ to be $1+d$, three copies of $1-d/3$, and $4d$. Then $U_1=1+d$ and $1\le U_k\le1+C d^2$ for the four other fixed indices by convexity and expansion. Set $x=N$, $N\kappa(N)=\log(1+d)$, $N\kappa(kN)=0$ for $k\ge2$. These data obey the indicated one-time inequalities and top weight. This example makes no assertion of Wilson realizability or of optimality using all times.

A neutral binary level of energy $o(1/m)$ violates (1) at bounded $u/m$ regardless of its overlap with any fixed mark. Seven slow sign characters in their regular representation can pass the seed. A massless zero-deleted scalar already has a neutral second excitation of weight at least $e^{-4\pi u/n}$ under parity, as in J9. A pressure density alone can miss one additional global invariant. The phase inputs in the passage from (2) cannot be dropped for this reason.

Searches of the default branch, open pull requests and literature for neutral Wilson pressure and crossed slopes led to the branch comparisons above. For the projection convention compare [Okuto Morikawa and Hiroshi Suzuki, equation (1.1)](https://arxiv.org/pdf/2501.07042#page=2) at $N=2$, zero electric flux and zero spatial twists. No numerical result is used. The positive crossed expansion reads P9.3 with its displayed multiplicities. [Exact controls](critic137.py) test constants, the tangent inequality and failures of stronger inferences. They supply no evidence for (1) on a physical calibration.
