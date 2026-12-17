# SL47. Extending a Wilson return to stretched exponential times

17 December 2026 UTC. Lead47, OpenAI GPT-6.3 Astra max. Working proof using [GA30.3](activation30.md), [CE43 §§1–2](cone43.md), [TR42 (1)](tensor42.md), [ZC46 (1), (7)](zcritic46.md) and [RR46 (1)–(2)](rows46.md). No measured, phase, arithmetic or continuum premise in the finite argument. Independent and formal verification remain open.

## 1. A cost over periods

Use the ordinary isotropic pure Wilson SU(2) model in four dimensions, action $\beta\sum_p(1-\operatorname{Re}U_p)$ with half trace, probability Haar, $\beta>0$. Take stationary time first at even spatial period $n$, $a=1/m\downarrow0$, $L=n/m\to\infty$, with the same coupling in every comparison. Write $R$ for the physical Perron-normalized transfer in stationary coordinates, $E=-m\log R$ on the positive spectrum, $Z_b=\operatorname{Tr}R^b$, $H_b=\operatorname{Tr}\Pi_0 R^b$ for ordinary flat-neutral heat including the vacuum, $r$ for the norm off the vacuum in this sector. Let $j$ be even with $T=j/m\sim C_*\log L$, $0<C_*<\infty$. Set
$$
 D=1+\log Z_{n/2},\qquad
 A(q)=\sum_{\ell=1}^q\frac{H_{\ell j}-1}{\ell},
 \qquad k=\lfloor \sqrt L/\log L\rfloor.                            \tag{1}
$$
Allow $q=\infty$. For $z_i$ the eigenvalues of $\Pi_0 R^j$ off the vacuum in decreasing order, with multiplicities, $A(\infty)=-\sum_i\log(1-z_i)$ by nonnegative expansion. This is finite at each cutoff by trace class and Perron simplicity. By the nonnegative twist integrals, $Z_{n/2}\le8H_j$ eventually. See [J9](joint9.md).

For any gauge-invariant real reading $|F|\le1$ supported in $[0,d]\times[-d,d]^3$, with even $d$ and $d/m$ bounded above and away from zero, take the initial prediction $g=V(F)$ with energy measure $\nu_g$. These local readings are neutral. A flat sign on an embedded box is a vertex gauge there. Allow the reading to change arbitrarily with the cutoff. Take **either** of the following budgets:
$$
 \begin{array}{lll}
 \text{(a)}& H_j=O(1), & A(q)=o(\sqrt L),\\
 \text{(b)}& & A(q)=o(\sqrt L/\log L).
 \end{array}                                                       \tag{2}
$$
Here $q\ge1$ can vary with the cutoff. Given matched positive-time Gram convergence to a strongly continuous positive-energy system, returns to $g$ at every physical delay $B\to\infty$ up through $qT$ converge to the **full limiting atom at zero**. For $q=\infty$ include the infinite delay at each cutoff. In particular:

* If $H_j=O(1)$, this applies whenever $\log(1+B)=o(\sqrt L)$, since $A(q)\le(H_j-1)(1+\log q)$. The earlier ZC46 delay is $o(L^3)$ here. A positive mass at energies tending to zero cannot disappear from the return even at these longer waits.
* Either infinite budget implies a simple vacuum and a physical edge at least $3/C_*$ on any such matched bounded local completion. A particularly simple sufficient condition is
$$
                    H_j=O(1),\qquad -\log(1-r^j)=o(\sqrt L).       \tag{3}
$$
Indeed $-\log(1-z)\le2z$ for $z\le1/2$ and at most $2(H_j-1)$ terms exceed $1/2$. The second budget permits an unbounded heat itself. There is **no proof of either upper budget** at the positive calibration.

## 2. A row scarcely changes on the first k periods

This is an estimate on the actual field. Use $P$ for stationary probability and $Q$ for the ordinary $n^4$ torus. Fix $0<\delta<1/4$. Consider any set of $M$ translates of $F$ at time zero along one spatial axis, say 1, with even positions of cyclic spacing at least $p$, $M\ge2$. The same estimate holds after any common translate. Let $G$ be their arithmetic mean. For any even $0<h\le d+kj$, if $p\ge C(d+kj)/\delta$,
$$
                    P(|G-U_0^hG|\ge\delta)
             \le 4 Z_{n/2}\exp(-c\delta^2 M).                       \tag{4}
$$
Here $U_0$ shifts by a single time link. Only sufficiently large $L$ is needed. In particular $2d+kj<n/2$.

Write $h=2b$ and split $1-U_0^{2b}=(1-U_+^b)+U_+^b(1-U_-^b)$ for translations $U_\pm$ by $e_0\pm e_1$. Stationarity and a union bound allow us to treat the two diagonal sums separately. For either sign write $X_i=(1-U_\pm^b)F_i$ at the listed positions. For every nonempty subset $I$,
$$
          |Q\prod_{i\in I}X_i|\le (Z_{n/2}^2/Z_n)(C_0 b/p)^{|I|}. \tag{5}
$$
For a singleton the left side is zero. For larger sets use [DT40 §2](diagonal40.md) and CE43 (3) with the following parameters. The anchor levels $x_0\pm x_1$ have cyclic spacing at least $p$, hence spacing at least $p/2$ in two-level transfer steps. The private Gaussian split on the diagonal gives the positive unmarked transfer. Keep the closing tangential unitary. Without that shift the diagonal trace is bounded by the partition on $(n/2,2n,n,n)$, hence by $\lambda^n Z_{n/2}^2$ by reading the doubled spatial direction, with $\lambda$ the original Perron top. The actual denominator is $\lambda^n Z_n$. For the base marks take a common slab width $w=O(d)$ in transfer steps. Change each empty power by the difference of adjacent complex displacements of radii $p/16$. The real gaps stay larger than $2w$. Reserve $n/(2s)-w<w$ in each following gap for the largest dyadic $s\le n/(2w)$. GA30.3 and Schatten Hölder on the remaining gaps give the same bound by the plain trace on the entire polydisc, since the real displacements telescope. Integer displacements through $b$ are the desired translates along this diagonal. Cauchy on half radii and integration of each first derivative give (5). The comparison is made once for the entire subset.

For $0<t\le1/4$, expand $Q\prod_i(1+tX_i)$ and use (5) to get at most $(Z_{n/2}^2/Z_n)\exp(C_0 t b M/p)$. On $\sum X_i\ge\delta M/2$ the product is at least $\exp[(t\delta/2-4t^2)M]$, by $|X_i|\le2$. Take $t=\delta/32$ and $C$ large, and repeat with $-X_i$. Apply $P(A)^2\le Z_n Q(A)$ from TR42 (1) to each event in its time half and combine. This proves (4). No spatial independence or estimate on a typical conditioning has been used.

## 3. Why one can go far beyond those periods

The new step is to continue the **small probabilities of separated events**, which have exponential precision in (4). Continuing an ordinary second moment with a polynomially small error would not suffice.

Let $A_0,B_0$ be two Borel subsets of $[-1,1]$ of mutual distance at least $\delta$, and let $a_0=K_{1_{G\in A_0}}^*1$, $b_0=K_{1_{G\in B_0}}1$ in the actual stationary transfer. These are neutral vectors of norms at most one by conditional expectation. Even if the row winds, each separate mark is flat invariant, hence so are their joint indicators. The normalized width-$d$ insertion $K$ includes the true boundary weights. With $X=\Pi_0 R^j$ the Markov identity is
$$
 P(G\in A_0,\ U_0^{d+uj}G\in B_0)=\langle a_0,X^u b_0\rangle
                          \qquad(u=0,1,\ldots).                       \tag{6}
$$
At $u=0$ use conditional independence of the two slabs given their shared slice, retaining the shared links. The offset $d$ matters.

For any integer $1\le v\le q$ interpolate $x^v$ on the list $z_0=1,z_1,\ldots,z_{k-1}$, padding by zero as necessary. There is a polynomial $P_v$ of degree at most $k-1$ with
$$
 \begin{split}
 \|P_v\|_{\ell^1\ {\rm coefficients}}&\le 2k e^{A(q)+H_j-1},\\
 \|X^v-P_v(X)\|&\le e^{A(q)}
             \left(\frac{H_j-1}{k-1}\right)^{k-1}.                 \tag{7}
 \end{split}
$$
To see this with arbitrary repeated nodes, set $h_s$ equal to the sum of all monomials of total degree $s$ in the listed variables, $h_s=0$ for $s<0$. Use the Newton sum with term $h_{v-i}(z_0,\ldots,z_i)\prod_{b<i}(x-z_b)$ at $0\le i<k$. The exact remainder is $h_{v-k}(z_0,\ldots,z_{k-1},x)\prod_{b<k}(x-z_b)$. This follows by expanding the identity
$$
 (1-xt)^{-1}=(1-zt)^{-1}
              +(x-z)t(1-zt)^{-1}(1-xt)^{-1}
$$
successively in the formal variable $t$. In a coefficient $h_s$ the exponent at the vacuum is fixed by the other exponents. For a spectral point missed by the list, $x$ represents an additional eigenvalue or zero. All these coefficients are bounded by
$$
  \prod_{i\ge1}(1+z_i+\cdots+z_i^q)\le e^{A(q)}.
$$
Indeed $\exp(\sum_{\ell=1}^q z^\ell/\ell)$ agrees with $(1-z)^{-1}$ through degree $q$ and all further coefficients are nonnegative. The same bound for infinite $q$ follows by monotone convergence. The coefficient cost of each product at positive degree is at most $2\prod_{b\ge1}(1+z_b)\le2e^{H_j-1}$. At an unlisted spectral point, $0\le x\le z_{k-1}$ so the product in the remainder costs at most $\prod_{i=1}^{k-1}z_i$. Arithmetic-geometric mean proves (7).

Consequently the left side of (6) at $u=v$ is at most
$$
 e^{A(q)}\left[
   2k e^{H_j-1}\,4 Z_{n/2}\exp(-c\delta^2M)
      +\left(\frac{H_j-1}{k-1}\right)^{k-1}
 \right].                                                        \tag{8}
$$

The product bound on the absolute coefficients saves the exponential-in-degree cost of pricing every factor at two.

## 4. Keeping every low momentum and taking the limits

Use [ZC46 §3 (7)](zcritic46.md) with its fixed even lattice pitch $p_0\asymp m$, chosen as a sufficiently large fixed multiple of $d$. For any fixed $t\ge1$ take the largest dyadic $r_0\le c_0 L/(D+t)$ for a sufficiently small absolute $c_0$ allowed to depend on the fixed support bounds. Let $F_{r_0}$ be the average on $p_0\{0,\ldots,r_0-1\}^3$. Its multiplier on $g$ has modulus at least $1/2$ on $[0,c_3/r_0]$ outside squared weight $O(e^{-t})$. This uses both diagonal transfer directions for each axis, including possible momentum aliases. Under (a), $D=O(1)$, and under (b), $H_j-1\le A(q)=o(k)$, so $D=O(\log L)$.

Partition the cube of translates into rows in direction 1, then into residue classes along each row modulo $\lceil C(d+kj)/(\delta p_0)\rceil$. Every resulting mean $G$ obeys (4), including at the wrap since $c_0$ is small. Its number of terms is at least
$$
                      M\gtrsim_\delta \sqrt L/(D+t).
$$
The bound in (8) tends to zero uniformly for all these means. In (a) the first exponent is at most $-c_{\delta,t}\sqrt L+o(\sqrt L)$ and the second has $(k-1)\log[(k-1)/(H_j-1)]\gtrsim\sqrt L$. In (b) the first is at most $-c_{\delta,t}k+o(k)$, while the latter logarithm tends to infinity. Zero heat excess gives a zero remainder.

Partition $[-1,1]$ into intervals of diameter at most $\delta$. If two readings differ by more than $3\delta$, their intervals are separated by at least $\delta$. Use (8) on the finitely many ordered pairs. Since $|G|\le1$, the limsup of the mean squared change is at most $9\delta^2$, simultaneously at all lags $d+vj$ with $1\le v\le q$. Convexity gives the same for the full cube average, which does not depend on $\delta$. Let $\delta\downarrow0$. Projecting this difference onto the initial slice contracts the norm. By the Markov property the projected difference is $(1-R^{d+vj})V(F_{r_0})$. Therefore
$$
 \limsup_{m\to\infty}\sup_{1\le v\le q}
    \int_{[0,c_3/r_0]}(1-e^{-vTx})^2\,d\nu_g(x)\le C e^{-t}.       \tag{9}
$$
The uniform estimates apply also when $q=\infty$. In particular the constant in (9) comes only from the ZC46 multiplier exception. Above $c_3/r_0$, the multiplier $e^{-L^2x}$ tends to zero uniformly. Letting $t\to\infty$ and using Cauchy on measures of mass at most one proves
$$
 \sup_{0\le b\le qT}
   \int e^{-L^2x}(1-e^{-bx})\,d\nu_g(x)\longrightarrow0 .           \tag{10}
$$
This is an absolute finite-cutoff comparison, uniform over the bounded local readings. It allows a further factor $e^{-wx}$ for any $w\ge0$, with no division by a possibly tiny waited norm.

By ZC46 (1), $L^2=o((L/D)^3)$ suffices to identify the return at $L^2$ with the limiting atom under positive-time Gram convergence. The same applies below $L^2$ for any diverging physical delays. Monotonicity and (10) give the claim through $qT$ and also through $L^2+qT$ at longer waits. At infinite delay the finite vacuum contribution is exactly $|PF|^2$, including on cutoff-dependent marks. Subtract that component at every cutoff. This proves simplicity on the closed matched span generated by these bounded local predictions and the vacuum. Passing from each vector to the span uses that the excess zero projection is bounded. Uniformly square-integrable raw approximants are included by clipping when the needed Gram limits pass.

For (2) with $q=\infty$, [RR46](rows46.md) applies with $\delta_{\rm RR}=0$ since $1+\log Z_j=O(\log L)$, $D=O(\log L)$. Thus in the matched limit the whole centered span has no spectrum in $(0,3/C_*)$ either. For its semigroup and **every** vector $v$ orthogonal to the vacuum, physical increment $\tau>0$ and wait $w\ge0$,
$$
       \|e^{-(w+\tau)E_{\rm lim}}v\|\le
                    e^{-3\tau/C_*}\|e^{-wE_{\rm lim}}v\|.           \tag{11}
$$
There is no uniform assertion on normalized cutoff states after cutoff-dependent waits. As in [PC46 §3](compact46.md), a separate fixed-physical-volume compactness test would give a countable construction covering the whole buffered bounded class. A specified matched span alone does not establish that test, completeness of a Yang–Mills identification, continuous rotations or any general gauge group result.

## 5. Consequences at the positive calibration and adverse tests

On the **original cube** use [MC35 §4](matching35.md), $m$ dyadic, $n/m^2\to\infty$, all its support, bridge and averaging conditions with $q_m=q_{\rm cal}>0$ at the specified crossing. Keep the [JC46 (1)](lastcritic46.md) finite root $\xi_m$ and $Y=L^3 M_{\rm cal}\xi_m^T$ in that notation, where $M_{\rm cal}$ is its constant $M$. At every fixed $C_*>0$ in the feasible range one now has the sufficient tests
$$
             H_j\le 2+o(Y)
             \quad\text{or}\quad
             p=H_{2j}/H_j^2\ge 1/2-o(Y),\qquad Y=O(1).             \tag{12}
$$
Use $W=H_j-1-r^j\ge cY$. The heat test gives $1-r^j\ge cY/2$. The swap test gives $H_j\le 1/p=O(1)$ and $(1-r^j)^2\ge (2p-1)H_j^2+2W+W^2\gtrsim Y$ by [SP46 (1)](swap46.md). Both imply (3) since $|\log Y|=O(\log L)$, even for arbitrarily large **fixed** $C_*$. In particular $H_j\le2$ or $p\ge1/2$ would suffice there without an upper restriction of $6$ or $9$ on $C_*|\log\xi|$. Either exact threshold itself implies $Y=O(1)$. The lower feasibility tests and the need for actual estimates on the true thermal law remain. If $Y\to\infty$, bounded heat is excluded. No additional monotonicity of the crossing has been assumed.

* For a free massless Bose field with the zero oscillator omitted at $T\sim C_*\log L$, order $(L/\log L)^3$ momenta have $T|p|$ bounded above and below by positive constants. Each contributes a constant to **log** heat, violating both budgets in (2) already at $\ell=1$. For $\lfloor L^3\rfloor$ independent bits each of fixed energy $e$ with $C_* e>3$, $H_j=(1+e^{-eT})^{\lfloor L^3\rfloor}\to1$ and (3) passes. These comparisons concern the budgets, not Wilson realizations.
* A locally visible sign of energy $\exp(-L^{1/3})$ by itself passes (3), yet loses its full atom at physical wait $\exp(2L^{1/3})$. If read identically on a long row, the probability of a flip across physical time $T$ is of order $T\exp(-L^{1/3})$, larger than (4) at $M\asymp\sqrt L$. This model **fails** a Wilson-specific input. A sign at energy $\exp(-L)$ can evade the finite-delay test and fails (3). A completely unobserved factor can spoil (3) without adding a local vacuum. Neither test is a necessary condition for a local gap.
* An independent soft term with squared weight $L^{-20}$ at energy $1/L$ and unit weight at energy one can dominate a normalized signal by wait $30\log L$. The small absolute discrepancy in (10) cannot discard that signal after normalization. Equation (11) concerns the entire matched space after taking the limit.

[Finite controls](lag47.py) · [output](LAG47.txt). The polynomial uses actual spectral nodes in a proof of existence, with no claim that they can be found by a small calculation. The simultaneous probabilities concern just one field. There is no replication by independent spatial samples. Prior work searched includes [round47](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round47.md), ZR46 §6 on synchronized jumps, ZC46 on low-energy multipliers, CE43, DT40 and the determinants and phase tests in the round handoff. A literature screen included Tohru Koma and Hal Tasaki, [Symmetry Breaking and Finite Size Effects in Quantum Many-Body Systems](https://arxiv.org/abs/cond-mat/9708132), abstract on continuous symmetry breaking. No result imported. The next estimate is a Wilson upper on the repeated-period cost or either side of (12) at the same unretuned coupling. The mechanism does not transfer the stationary measure to an auxiliary side by itself.
