# PU142. A two-level threshold for the Wilson purity in one orientation

21 December 2026 UTC. Working finite-volume proof on [CP142 §§2–4](period142.md), [CR142 §1](critic142.md) and [CR141 §2](critic141.md). Same-lineage checks only. No estimate of the measured purity on a physical calibration is assumed in the proof of (1).

## 1. Test

Use pure isotropic four-dimensional Wilson SU(2), probability Haar and cost $\beta(1-\operatorname{ReTr} U_p/2)$ per face, $0<\beta<\infty$. Use **all** the spatial half weights, integrated temporal links and vertex projection. Fix integers $k\ge27$, $t\ge4$, $M=kt\ge1024$, $n=2M$. On $l\times n^3$ let $C_l$ be the raw partition averaged over eight electric twists with one fixed **long** direction $i$ as time. On the spatial cube $n^3$, with the **short** direction as time, normalize every magnetic transfer by the same untwisted Perron root. Use $O,D$ for the ordinary and complementary sums of their $M$th powers in [CR142](critic142.md). Put
$$
 S=\frac{C_{2t}}{C_t^2},\quad z=44^{-1/k}.
$$
Then
$$
 \boxed{\qquad S\ \ge\ \frac{1+z^2}{(1+z)^2}
 \quad\Longrightarrow\quad \min(O,D)-1\ \le\ \frac1{44}.\qquad}       \tag{1}
$$
For even $t$ the ratio on the left is the purity measured using two independent draws as in CP142 §6, with the factor four built into its spectral normalization. Both magnetic labels are drawn before weighting, independently. There is no unknown Perron factor to measure.

The threshold in (1) is exactly the one forced by a second neutral level in the abstract moment comparison below. Its excess over $1/2$ is
$$
 \tfrac12\tanh^2\big(\log(44)/(2k)\big)
     \sim \frac{\log^2(44)}{8k^2}.
$$
Thus $1/2+1.791/k^2$ suffices throughout. The aspect changes with $k$. No favorable variation of $S$ with aspect is asserted. Some sufficient rows, rounded up, are

| $k$ | $n/t$ | Sufficient $S$ |
|---|---|---|
| 20 | 40 | .518 |
| 22 | 44 | .5054 |
| 24 | 48 | .5038 |
| 27 | 54 | .50245 |
| 32 | 64 | .50175 |
| 64 | 128 | .500437 |
| 128 | 256 | .500110 |

For the first three rows use (6) below. Shorter aspects remain available from CP142. In particular the earlier $.616$ at $k=32$ was sufficient for a small **product** defect. Here the aim is directly the small heat needed for propagation.

## 2. The neutral contribution, retaining a surplus

Write $Z_b(q;l)=\operatorname{Tr} P_q(T_b/\lambda)^l$ in CP142's notation, $I=\{q:q_i=0\}$. The $t$th powers $y$ of the normalized eigenvalues in all $b,q\in I$ belong to $[0,1]$. Use multiplicities. Set
$$
 m_p=\sum y^p=4C_{pt}/\lambda^{pt},\quad T=m_1/4,\quad
 1+u=Z_0(0;t),\quad 1+h=Z_0(0;M),\quad 1+a=Z_0(0;2M).
$$
At $2M$ the short axis and $i$ are interchangeable, so $m_{2k}=4(1+a)$. Then $1+a\le T$, $S=m_2/(4T^2)\le1/T\le1$. Suppose $S>1/2$. Thus $a<1$ and $x=a^{1/(2k)}\in[0,1)$. Every neutral excitation at $t$ is at most $x$, so $h\le ux^{k-1}$.

In each of the six sets of five sectors in [CP142 (4)–(5)](period142.md), the list has $2k$th moment $1+x^{2k}$. Its sum is at least $1+x$ by concentration of powers up to the cap one. The origin list $(b,q)=(0,0)$ satisfies the same bound. The six sets cover every nonorigin sector exactly twice, hence $T\ge1+x$. More precisely, for each of these six lists,
$$
 \sum y(1+x-y)\ \ge\ 2x+\sum_{y<x}y(x-y).
$$
After subtracting the last sum, each $y\ge x$ contributes at least $x$ and each smaller entry contributes $y$. If exactly one entry is at least $x$, the rest sum to at least $x$ because the large entry is at most one. If none, use $1+x\ge2x$. For $x=0$ the inequality is immediate.

The origin list costs at least $x+u=2x+(u-x)$, by the Perron one and the cap $x$ on the other entries. Take half of each of the six inequalities and add the origin once. With
$J=\sum_{\mathrm{nonorigin},\,y<x}y(x-y)$, this gives
$$
 4[(1+x)T-ST^2]\ge 8x+(u-x)+J.
$$
The left side decreases on $T\ge1+x$. Thus
$$
 u+J\le f(x)=x+4[1+x^2-S(1+x)^2],\quad
 x\le\chi=\frac{1-\sqrt{2S-1}}{1+\sqrt{2S-1}} .                       \tag{2}
$$
Indeed $u\ge x$, so the square bracket is nonnegative, equivalent to the upper on $x$. On $[0,\chi]$, $f(x)\ge x$ and $f'(x)\ge-7$, hence $x^{k-1}f(x)$ is increasing for $k\ge8$. Consequently
$$
                       h+x^{k-1}J\le\chi^k.                           \tag{3}
$$
The surplus $J$ will pay for the charged modes rather than losing an additive error at the final threshold.

## 3. A uniform restriction on the two singleton sums

At period $t$, write $X$ for the common singleton value of $Z_0(q;t)$ and $U$ for that of $Z_q(q;t)$. Write $Y$ for the singleton value of $Z_b(0;t)$, $V$ for the ordinary charge of weight two. Let $w=\min(X,U)$. We claim
$$
                    S\ge1/2\qquad\Longrightarrow\qquad w<3/4.        \tag{4}
$$
The proof of (4) uses no doubling constraint. Positivity of the ordinary Wilson integral with all three electric bits set gives $1+u-3X+3V-Z_0(111;t)\ge0$. Hence $V\ge X-(1+u)/3$. Also $Y\ge U$.

Suppose $w\ge3/4$. Inside $m_1$ six disjoint sector sums are $X,X,U,U,Y,Y$. Outside these and the origin and $V$, two more distinct terms are each at least $B=(1/2-u)_+$. Indeed take $b$ one of the two visible singletons, $q$ the other. Then [CR142 (3)](critic142.md) gives $Z_b(q;t)\ge\max\{0,X+Y-(1+u)\}\ge B$ after using positivity. That inequality uses the fixed rectangle at $t$, without any relation between $t$ and $n$.

A sector of total $s\ge3/4$ contributes at least $\frac34(1-s)$ to $\mathcal L=m_1-m_2$ since $\sum y^2\le s^2$ and $\mathcal L$ is a sum of nonnegative terms. With $p=2-T$ we therefore have
$$
 \begin{split}
 \mathcal L&\ge 3p+R,\qquad
 R=\tfrac34(u+V-1+2B)+u(1-u)_++V(1-V)_+,\\
 \mathcal L&\le4T-2T^2=4p-2p^2\le3p+1/8 .
 \end{split}                                                         \tag{5}
$$
For the first line the six sums total at most $4T-1-u-V-2B$ and we keep the losses from the neutral excitations and the ordinary doubleton separately. For $V\ge3/4$, $u+2B\ge1/2$ gives $R\ge3/16$. For $V\le3/4$ the expression increases in $V$, so substitute $V=(5-4u)_+/12$. Then $R$ is concave on each interval separated by $0,1/2,1,5/4$, and increases beyond $5/4$. The four values are $5/9,1/4,5/36,3/16$, all strictly greater than $1/8$. This proves (4). The sign of the three-bit **original** integral matters. Entrywise positivity of the Fourier-transformed table would be unjustified.

## 4. Joining the two estimates

Choose the ordinary or complementary sum according as $X$ or $U$ realizes $w$. Each of its seven nonzero charges at $t$ is at most $w$ by [CP142 §4](period142.md), including the all-odd one. Powering each list gives for $k\ge8$ and $S>1/2$
$$
              \min(O,D)-1\le h+7w^k\le\chi^k+7(3/4)^k.              \tag{6}
$$
For $x\ge43/50$ both visible singleton lists in the chosen sum consist only of entries below $x$, each list summing to $w$. Thus $J\ge2w(x-w)$. For $k\ge27$,
$$
 7(w/x)^{k-1}\le7(75/86)^{26}<2(43/50-3/4)\le2(x-w).
$$
So (3) pays the full $7w^k$. For $x\le43/50$, use $f(x)\le x+2(1-x)^2$. The product of this last bound with $x^{k-1}$ increases on $[0,1]$ by the derivative argument in §2. Combining the two cases gives
$$
 \min(O,D)-1\le\max\{\chi^k,\ (562/625)(43/50)^{k-1}+7(3/4)^k\}.     \tag{7}
$$
The second term is below $1/44$ at $k=27$ and decreases. The first is at most $1/44$ precisely at the threshold of (1) or above.

## 5. Scope, controls and next estimate

For the abstract four identical visible neutral blocks of [CP142 §6](period142.md), each with powers $1,x$ at $t$, the twist table is constant and
$$
 S=(1+x^2)/(1+x)^2,\qquad O-1=D-1=x^k.
$$
Thus no lower threshold in (1) suffices from these data. This is sharpness for the comparison, without a Wilson realization claim. A second mode with $ME\to0$ fails even if its stationary mass tends to zero. A fixed positive physical energy passes at sufficiently long fixed physical $M/m$, while a growing product of independent fixed-gap modes can fail. In the zero-deleted even massless scalar the 21 two-quantum weights give $h\ge21e^{-2\pi}>1/44$ by [CR141 §5](critic141.md). The decisive heat bound fails there. The proof does not test just the slowest visible momentum.

Use the same independent conditional swap as CP142 §6, with score in $\{0,8\}$ and expectation $S$. At error $v$ the stated Hoeffding count is $\lceil32\log(2/\xi)/v^2\rceil$ independent trials, each with expected proposal count at most $3e^{12\beta t n^3}$. Resolving a margin of order $k^{-2}$ by this guarantee costs order $k^4\log(2/\xi)$ trials, in addition to the changing proposal cost. Reusing a background would change the mean. No inference about a limit follows from bounded sample checks.

**Next estimate.** Use the first moving coupling of [AP138](application138.md), dyadic $m$ and spacing $1/m$. Prove, for example, $C_{2t}/C_t^2\ge .50175$ with $n=64t$ at even $t$, $32t/m\to A\in(0,\infty)$ fixed. One may also target the exact threshold (1) at a chosen fixed aspect. No such Wilson lower bound has been proved. Under (1) choose the successful sum once at each cutoff and propagate that same sum by CR141 §2, second row. All centered ordinary neutral survivors on every cube of side $\ge2M$ then have per-step eigenvalue at most $e^{-.012/M}$. With that row's pressure and ordinary stationary comparisons, space first and then AP138's common strictly buffered completion, the centered norm ratio over any $T_*>0$ after **any** prior wait is at most $e^{-.012T_*/A}$. This includes null-overlap limits only insofar as they are vectors of that completion. Simplicity and motion there use the named inputs. Neither interacting identification nor totality on a larger space follows.

**Decision.** Keep this one-orientation test alongside the product and signed-increment tests. The two-level comparison exhausts further threshold gains from the indicated moment data for $k\ge27$. Work on the actual Wilson integrals or on competing calibrations. Merely replicating the same scalar inequalities cannot lower (1).

[Exact rational checks](purity142.py) cover the surplus, the sector-loss endpoints, the threshold table and the two-level control.
