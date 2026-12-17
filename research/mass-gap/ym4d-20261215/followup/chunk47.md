# CH47. Composing tilted absolute changes on a long time circle

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, scalecritic47, using the [PC47](rpcritic47.md) clipped increment estimate of rpcritic47 and [SC47](scalecritic47.md). Same-family working argument. Independent and formal verification remain open.

## 1. Finite estimate

Use the ordinary isotropic four-dimensional Wilson SU(2) model, half trace, probability Haar and fixed common $\beta>0$ on all rectangles at each cutoff. Let $n,j,d$ be even, $4\le j$, $2d+2<p=6j<n$, $d\asymp m$, $m\to\infty$, $L=n/m\to\infty$. Take $B=(2n,p,2n)$, time period $N=2bn$ for integer $b\ge1$, and denote ordinary periodic probability on $(a,B)$ by $Q_a$ for $a=2n,N$. All $Z_a(B)$ use the true physical time Perron value of $B$. Put
$$
 D_b=Z_n(B)^{2b}/Z_N(B),\qquad K_0=(r^2/L)^{1/3}.
$$
As in PC47 take a gauge-invariant real mark of modulus at most one, supported in $[0,d]\times[-d,d]^3$, and its mean $G$ over the $r\times r$ plane of translates with even pitch $p_0\asymp m$ in $x,z$, $rp_0\le n/2$. For every even $0\le\ell\le bn$, $0<\delta\le2$, and $K_0\ge1$, at sufficiently large cutoffs,
$$
 \boxed{\displaystyle
 Q_N(|G-U_0^\ell G|\ge\delta)
 \le 5 D_b [C(1+L)]^{b/2}\exp(-c\delta K_0) .}                     \tag{1}
$$
The constants depend only on the fixed support and pitch bounds. If $K_0/(\log L)^3\to\infty$, replace $[C(1+L)]^{b/2}$ by $C^{b/2}$ eventually. The large-deviation exponent uses the scale of an interval of order $n$, independent of $b$. The cost growing with $b$ must still be paid.

## 2. A variable threshold before changing time period

Write $X_s=|G-U_0^sG|$. For every even $0\le s\le n/4$ and every $0<x\le2$ we claim
$$
 Q_{2n}(X_s\ge x)\le C(1+L)D_1\exp(-c_0 K_0 x^{2/3}).               \tag{2}
$$
We give the threshold dependence explicitly because a fixed-$\delta$ estimate does not supply the required exponential moment.

Use [PC47 §§2–4](rpcritic47.md) at $b=1$, with diagonal price $D_1$ by [SC47 (3)](scalecritic47.md). Let $G_\pm$ be the even and odd parts under time reflection about $d/2$, $h=8d$. For even strides $h\le a\le2h$, PC47 (4) bounds the tails of $|(1-U_0^a)G_+|$ and $|G_-|$ at any height $y>0$ by $CD_1 e^{-cry}$. For $k\ge1$ consecutive steps of length $h$ with $kh+d\le n$, clip the signed even increments at $\pm u$, $0<u\le1$. The absolute value of their signed sum has tail at height $x/4$ bounded by
$$
 4D_1\exp\!\left(-c\min\{x/u,\ x^2/(ku^2)\}\right).                \tag{3}
$$
Indeed in PC47 (6) split into the two parity classes and use both signs of the tilt with magnitude $\min(1/u,x/(16Cku^2))$, at class threshold $x/8$. This gives (3) with an absolute constant $c>0$.

It suffices to treat $v=K_0 x^{2/3}\ge1$, as otherwise (2) follows by increasing $C$. Take $u=v/r\le1$ eventually. For $s\ge h$ take $k=\lfloor s/h\rfloor-1$, leaving an even residual in $[h,2h)$. Then $k\le C L$ and $kh+d\le n$. The probability of clipping any of the $k$ signed increments is at most $CkD_1e^{-cru}$. On the complementary event, (3) controls their sum. Use the single-step bounds at height $x/4$ for the residual and for the two odd endpoints. When $k=0$ omit (3) and the clipping event. For $s<h$ compare the even parts at both ends with the one at $2h$ using two allowed strides, again retaining the two odd parts. The scalar balances are
$$
 ru=\frac{x^2}{Lu^2}=v,\qquad
 \frac{x/u}{v}=\frac{r}{K_0^2 x^{1/3}},\qquad
 \frac{rx}{v}=\sqrt{Lv}.
$$
The middle ratio is bounded below by a positive constant since $r\le C L$ and $x\le2$. These prove (2).

Choose $\lambda=c_1K_0$ with $c_1>0$ sufficiently small that $2\lambda x\le (c_0/4)K_0x^{2/3}$ on $[0,2]$. Then
$$
 Q_{2n}e^{2\lambda X_s}
 =1+\int_0^2 2\lambda e^{2\lambda x}Q_{2n}(X_s>x)\,dx
 \le C(1+L)D_1.                                                     \tag{4}
$$
Indeed $x^{2/3}\ge 2^{-1/3}x$ on this interval, so the exponentially weighted integral after extracting the prefactor is bounded by a constant. For the refinement in (1), use probability one up to $1/K_0$, where the tilt is bounded. Above $1/K_0$, $K_0x^{2/3}\ge K_0^{1/3}\gg\log L$ absorbs $1+L$ into half the tail exponent. This gives (4) with $CD_1$ alone.

## 3. Reassembly by reflection

Take $\ell>0$ and divide it into consecutive intervals of even length $a_0=2\lfloor n/8\rfloor$, with the last interval possibly shorter. For $n\ge40$ we have $n/5\le a_0\le n/4$, so there are at most $5b$ intervals. Write $t_i=i a_0$ for their starts, $s_i$ for their lengths. The triangle inequality gives
$$
                  X_\ell\le\sum_i U_0^{t_i} X_{s_i}.
$$
Partition the indices modulo five. Each class contains at most $b$ intervals, with successive starts separated by at least $n$. If $X_\ell\ge\delta$ then at least one of the five class sums reaches $\delta/5$.

For an occupied interval of length $s$ insert the positive reading $f_s=e^{\lambda X_s}$ in the physical transfer on $B$. In stationary coordinates let $V_s=K_{f_s}R^{n-s-d}$, padding width $s+d$ to $n$ on the right. This is legitimate since $s\le n/4$ and $d=o(n)$. With reflection $\theta$ into the other time half, Cauchy–Schwarz and (4) give
$$
 \begin{split}
 \|V_s\|_{\rm HS}^2
 &= Z_{2n}(B)Q_{2n}(f_s\,\theta f_s)
 \le Z_{2n}(B)Q_{2n}e^{2\lambda X_s}\\
 &\le C(1+L) Z_n(B)^2 .                                            \tag{5}
 \end{split}
$$
This is the same shared-slice trace identity as [TR42 (1)](tensor42.md). Time reversal of the mark need not fix it. The factor $Z_{2n}(B)$ cancels the denominator of $D_1$ exactly.

In the long trace of one nonempty class the padded widths do not overlap. For $b=1$ the single padded width leaves a gap of length $n$. For $b\ge2$ the closing gap has length at least $2bn-bn-n\ge n$. Charge this gap in trace norm at most $Z_n(B)$, all other gaps at most one, and each padded slab in operator norm at most its Hilbert–Schmidt norm. For a class $I$ of size $q$ this yields
$$
 \begin{split}
 Q_N\exp\Big(\lambda\sum_{i\in I} U_0^{t_i}X_{s_i}\Big)
 &\le [C(1+L)]^{q/2}\frac{Z_n(B)^{q+1}}{Z_N(B)}\\
 &\le [C(1+L)]^{b/2}D_b .
 \end{split}
$$
Here $q+1\le b+1\le2b$ and $Z_n(B)\ge1$. Apply Markov's inequality at $\delta/5$ and sum over the five classes to prove (1), including the refinement from (4). For $\ell=0$ the event is empty. No independence of intervals or copies on different fields enters this calculation.

## 4. Price after the spatial reflection

With $C_b=(N,2n,2n)$, $g=\log Z_j(n,n,n)$, the refinement of (1) and [SC47 (4)](scalecritic47.md) give
$$
 \log[Z_p(C_b)Q_N(X_\ell\ge\delta)]
 \le \log 5+\tfrac b2\log C
  + 2b\left(1+\frac p{n-j}\right)
             \left(\frac{2n}{n-j}\right)^2 g-c\delta K_0 .          \tag{6}
$$
For $g=O(\log L)$ and $r\asymp_t L/D$, $D=1+\log Z_{n/2}(n,n,n)$, we have $1\le D\le1+g$, $K_0\asymp_t L^{1/3}/D^{2/3}\gg(\log L)^3$. Thus $b=\lfloor\epsilon L^{1/3}/(D^{5/3}\log L)\rfloor$ with a sufficiently small fixed $\epsilon>0$ allows the positive terms in (6) to be absorbed. In particular $b(1+g)/K_0=O_t(\epsilon)$ at this choice. When $j/m\sim C_*\log L$, $0<C_*<\infty$, the $r/\log L$ planes and the interpolation degree $\lfloor bn/(2j)\rfloor$ give respective scales $rK_0/\log L$ and $(bn/j)\log L$, both of order $L^{4/3}/(D^{5/3}\log L)$ for fixed $\epsilon,t$. The short-heat bound, the spectral interpolation budget and continuum identification remain separate.

[Finite controls](chunk47.py) · [output](CHUNK47.txt). The runner tests the tiling, moving clip levels and the padded trace with a two-state example. The initial flip-symmetric mark made all insertion matrices commute and left a displaced gap undetectable. The revised mark $(2X_0+X_0X_1)/3$ distinguishes the gap placement. The high-persistence example also detects dropping $Z_{2n}(B)$ in (5). These examples test finite algebra only. The [round search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round47.md), PC47 and SC47 give the inputs. A main code search for “Wilson” with “clipped increments” and “Hilbert” and an open PR search for “Wilson” with “time chunks” found no matches. A targeted literature screen on reflection positivity and exponential moments in Wilson time blocks supplied no further input.
