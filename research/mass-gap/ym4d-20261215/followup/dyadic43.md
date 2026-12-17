# DY43. Antisymmetric block sums on the original circle

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, circaudit43. Working combination of [GA30.3](activation30.md), [ST43 (3)](trace43.md) and [FC43 §4](fancheck43.md). The parity argument below applies to an integer circle of arbitrary length without rounding the period to a multiple of the block size.

## 1. Keeping the period

Let $D$ be a positive semidefinite self-adjoint Hilbert–Schmidt operator with nonnegative real kernel, $n\ge4$ an integer and $1\le r\le n/2$ integral. Put $Z=\operatorname{Tr}D^n>0$, $q$ the largest dyadic integer at most $n/r$ and $\alpha=n/q-r\in[0,r)$. If $Y=Y^*$ and $|Y(x,y)|\le cD^r(x,y)$ then
$$
                  \|D^{\alpha/2}YD^{\alpha/2}\|_q\le c Z^{1/q}.   \tag{1}
$$
Indeed by cyclicity and Schatten Hölder,
$$
 \|D^{\alpha/2}YD^{\alpha/2}\|_q^q
 =\operatorname{Tr}(YD^\alpha)^q
 \le\|YD^\alpha\|_q^q
 =\operatorname{Tr}(Y^2 D^{2\alpha})^{q/2}.
$$
Repeat with $Y^2,2\alpha,q/2$ down to $\operatorname{Tr}(Y^q D^{q\alpha})$. The exponent $q\alpha=n-qr$ is integral. Absolute values in this last cycle cost at most $c^q Z$, including the zero-padding case with $D^0=I$. This is the self-adjoint version of GA30.3. The proof needs no kernel inequality for fractional powers.

On an $r$-step block with kernel $D^r$ take a real mark $J$ bounded by $h$, odd under reversal of the path. Such a block has the same weight under reversal with its endpoints exchanged. The tilted integrated kernel $A_t$ uses $e^{tJ}$, $t\in\mathbb R$. Split it as $D^r+B+E$ via $\sinh(tJ)$ and $\cosh(tJ)-1$. Then $B^*=-B$, $E^*=E$, and with $u=|t|h$ the pointwise bounds for $iB,E$ use $c=\sinh u,\cosh u-1$ in (1). Thus
$$
 \|D^{\alpha/2}A_tD^{\alpha/2}\|_q
 \le Z^{1/q}(\cosh u+2\sinh^2 u)\le Z^{1/q}e^{5u^2/2}.           \tag{2}
$$
Indeed apply ST43 (3) to the positive term $D^{r+\alpha}$ of norm $Z^{1/q}$ plus the sandwiched skew term, then use the triangle inequality for $E$. For the last bound use $\cosh u+2\sinh^2u\le\cosh u\cosh(2u)$. Equations (1)–(2) also hold if the block integrations include internal variables with the stated reversal and absolute bounds.

In a trace of total length $n$ let $k$ marked blocks have cyclic gaps of at least $r$ unmarked steps. Each block takes $\alpha/2$ from each neighboring gap. The leftover powers $D^v$ have norm $Z^{v/n}$ in class $n/v$ for $v>0$. The reciprocals sum with $k/q$ to one since all lengths are counted once. An extra projection commuting with $D$ on an unmarked gap costs at most one in operator norm. Thus the absolute trace costs at most $Z\exp(5ku^2/2)$. The argument works for different marks with the same bound on the selected blocks.

## 2. On the Wilson circle

Use [SP43 §2](spread43.md)'s consecutive blocks along $x$, each of length $r$, with $mr\le n/2$ on an ordinary torus of period $n$ in $x$. Other periods are arbitrary with all sides at least four. Use the isotropic pure SU(2) Wilson action with half trace and $\beta\ge2$. Take $A_j$ the straight transport and $B_j$ any unit transport in the same block, equivariant at the two endpoints, with reversal under block reflection giving the inverse. Clip $B_j$ to $A_j$ when $|A_j-B_j|>h$, $h>0$. In temporal gauge on the run, all $A_j=1$. Write $V_j$ for the clipped transports in this gauge. Each imaginary coordinate $J_j$ of $V_j$ is bounded by $h$ and odd under reversal.

The gauge subgroup fixing the one base vertex of the transverse slice preserves every $J_j$ under simultaneous slice transformations. If its projection is $P_H$ and the full one is $P$, take $D=TP_H$ with the ordinary ungauged transfer $T$. The marked integrated block kernels for $T$ commute with $P_H$ by changing the internal variables. Insert $P_H$ at block boundaries using the fully projected return. In particular their even and odd parts after projection satisfy the pointwise bounds in §1 by averaging the right endpoint. This justifies (2) without requiring an insertion of $P_H$ at internal times of the mark. The wrap on the complementary arc carries $P$. As in FC43 §4, restricting just one vertex gauge there to a ball of chord radius $1/\beta$ costs at most $C\beta^3$ in the partition ratio,
$$
               Z/\operatorname{Tr}(TP)^n\le C\beta^3 .
$$
Here the ball has mass at least $c\beta^{-3}$ and touches at most six slice links. No time-length factor occurs. To read a coordinate, choose the original temporal gauge by fixing the initial slice and integrating the wrap outside the run. The product chord is independent of this gauge choice.

For any interval $I$ of $k$ blocks use Cauchy on the field probability to split even and odd positions. The marked blocks of either parity have the gaps in §1 and use parameter $2t$. Any empty parity costs one. Thus
$$
 \mathbb E e^{t\sum_{j\in I} J_j}\le C\beta^3 e^{5kt^2h^2},
 \qquad
 \Pr\{|\sum_{j\in I}J_j|\ge v\}\le 2 C\beta^3 e^{-v^2/(20kh^2)}. \tag{3}
$$

## 3. Ordered products

Bisect the run recursively into intervals with lengths differing by at most one, down to single blocks. Let $d=\lceil\log_2(2m)\rceil$. For $\rho\ge1$ with $8d\rho h\sqrt m\le1$,
$$
 \Pr\{|A_1\cdots A_m-B_1\cdots B_m|>4\rho h\sqrt m\}
 \le C m\beta^3 e^{-\rho^2/20}
                      +\sum_{j=1}^m \Pr\{|A_j-B_j|>h\}.           \tag{4}
$$
Indeed (3) applied to fewer than $2m$ intervals and three coordinates bounds the imaginary sums on each interval of size $k$ by $\sqrt3\rho h\sqrt k$ off the stated exceptional event. The absolute real sum for $V_j-1$ is at most $kh^2/2$, by unitarity. Thus the norm of the additive sum is at most $3\rho h\sqrt k$.

For each tree interval let $P_I$ be the ordered product of its $V_j$. Expanding $P_I-1$ recursively gives the additive sum plus one term $(P_L-1)(P_R-1)$ for each internal split in that subtree, with its left and right children in that order. Inductively bound every proper child by $4\rho h$ times the square root of its size. At any one depth the errors sum to at most $8\rho^2 h^2 k$ by $2\sqrt{|L||R|}\le |L|+|R|$. The $d$ depths together cost at most $\rho h\sqrt k$, closing the induction. Restore the original transports by the last union bound in (4). Without the smallness condition the threshold $16d\rho h\sqrt m$ works, since it then exceeds two. In particular choosing $\rho=\log(2\beta)$ and polynomially many blocks costs superpolynomially small probability apart from the clipping errors. This supplies a second comparison in the regime of SP43 §5 where $h\sqrt m$ tends to zero with a fixed power saving.

The skew term is essential. Taking a constant mark $h>0$ on every block instead gives $e^{tmh}$, defeating a uniform quadratic cost with a fixed prefactor as $m$ grows. The real part of a unit quaternion near identity is treated by its quadratic defect precisely because it is even. These are analytic arguments using the source records of GA30, ST43 and FC43, without independent or formal verification.
