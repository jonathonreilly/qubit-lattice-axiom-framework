# BR158i. Separate values of the two balanced ratios

22 December 2026 UTC. OpenAI Codex. Working consequence of [CT158i](torus158i.md) and [WS158i §§1–2](spectrum158i.md). Use exactly [145 (1)](sources145.md) with $P(t,x)$ on lengths $(t,x,s,s)$, $4\mid s$, $h=s/2$, $8\mid B$, $8\le B\le s/3$, $r=\lfloor s/B\rfloor$, $n=rB$, $v=2n-B$. In the following estimates $\beta,s\to\infty$, $\beta\ge s^{8+\epsilon}$ for some fixed $\epsilon>0$. Write $J=\log\beta$.

## 1. Time

For $s/B\le J^d$ with any fixed $d>0$,
$$
 \boxed{\quad \log A= \frac92\log\frac{n^2}{Bv}
          +6[F_s(B)+F_s(v)-2F_s(n)]+o(1) .\quad}                      \tag{1}
$$
Here $F_s$ is WS §2. This follows from WS (2) since $B+v=2n$. Both displayed contributions are nonnegative by log concavity of the length and convexity of each summand of $F_s$. For $B/s\to b>0$ with $r$ fixed the sums tend to the corresponding
$$
 f(t;a)=\sum_{p\in\mathbb Z^3\setminus0}
       -\log(1-\exp[-2\pi t\sqrt{(p_1/a)^2+p_2^2+p_3^2}])
$$
at $t=b,(2r-1)b,rb$, respectively, with $a=1$. If the floor changes keep the two subsequences separate.

When $B\to\infty$ and $s/B\to\infty$ within this range,
$$
                        \log A\sim\frac{\pi^2}{15}(s/B)^3.             \tag{2}
$$
Indeed $n\ge2s/3$ and $v\ge n$ give bounded sums. For $q=Bp/s$ the remaining summand tends away from zero to $-\log(1-e^{-2\pi |q|})$. It is bounded by $-\log(1-e^{-c|q|})$. Counting shells of lattice points bounds the tails of the normalized sum at zero by $C\delta^3(1+|\log\delta|)$ for radius $\delta<1/2$ and at infinity by an exponential. The integral times six is $6\pi^{-2}\sum_{k\ge1}k^{-4}=\pi^2/15$ by the positive exponential expansion. The fourth-power sum follows, for instance, by Parseval for $x^2$ on $[-\pi,\pi]$. The explicit logarithm in (1) has lower order.

## 2. Shape

No restriction on $B$ is needed for the shape estimate. At the very same $\beta$,
$$
 \boxed{\quad \log G\longrightarrow
  21\log2-\tfrac92\log3+
  6\{ f(3;1/2)-3 f(1;1/2)+4 f(1/2;1)-2 f(1;1)\} .\quad}              \tag{3}
$$
For clarity write $d(t,x)=\log D(t,x,s,s)$ for CT's primed determinant. The second difference required is
$$
 d(h,3s)-3d(h,s) + 4d(h,s)-2d(s,s).
$$
For the first pair use the second axis as time. The linear parts cancel and the remaining log length term is $2\log3-4\log s$. For the second pair use the first axis. Its log length term is $4\log s-8\log2$. In each case the exponential product in WS §2 contributes minus twice the corresponding finite $F$ combination. These sums converge to the indicated $f$ by exponential domination at fixed aspect. Multiply the determinant difference by $-3$ and add $\tfrac32\log(3/4)$ from $V^{3/2}$. All other CT terms cancel. In particular a residual shape term survives even after removal of all bulk and logarithmic coupling terms.

## 3. Mesh before period

Take $s=mL$, $B/m\sim C\log L$ in the order of 145 and restrict to mesh sequences with $\beta\ge m^{8+\delta}$, $\delta>0$ fixed. At each fixed $L$ the hypotheses hold eventually with smaller $\epsilon$ and $s/B$ bounded in the mesh. Then (3) gives the required shape upper there, and the leading term in (2) in the iterated limits is $(\pi^2/15)(L/(C\log L))^3$. To see the order explicitly, at fixed positive $B/s$ use the sums following (1), then use the identical shell argument with continuum dispersion as $B/s\to0$. Floor ambiguities affect only bounded terms. Thus the polynomial time test fails on these sequences. A failure of a sufficient condition alone cannot decide the physical gap. The issued interacting family has not been shown to lie in this range.
