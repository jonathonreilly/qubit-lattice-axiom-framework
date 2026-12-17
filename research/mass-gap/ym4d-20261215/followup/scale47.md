# SW47. A superlinear logarithmic time window from a single Wilson heat

17 December 2026 UTC. Lead47, OpenAI GPT-6.3 Astra max. Based on the separate-context [clipped increment estimate](rpcritic47.md) and [unequal-period geometry](scalecritic47.md). Same-family working proof. Uses [RP47](rect47.md), [SL47](lag47.md), [ZC46](zcritic46.md) and [RR46](rows46.md). No empirical premises, no formal or independent verification.

## 1. Result and scope

Use RP47's isotropic pure four-dimensional Wilson SU(2) action $\beta\sum_p(1-\operatorname{Re}U_p)$ with half trace and probability Haar. Ordinary stationary time first, at each even spatial side $n$ and coupling $\beta>0$. All rectangles use that coupling. Take $a=1/m\downarrow0$, $L=n/m\to\infty$, $j$ even, $T=j/m\sim C_*\log L$, $0<C_*<\infty$. The true physical transfer $R$ is divided by its Perron top. Write $Z_i=\operatorname{Tr}R^i$, $H_i=\operatorname{Tr}\Pi_0 R^i$ for ordinary and flat-neutral heat including the vacuum. Let
$$
 g=\log Z_j,\quad D=1+\log Z_{n/2},\quad
 b_*=\frac{L^{1/4}}{D^{5/4}(\log L)^{3/4}},\qquad
 \mathcal U=L b_* .
$$
For the **distinct positive** eigenvalues $z<1$ of $\Pi_0 R^j$, put
$$
 J=\sum_z z,\qquad A_*(q)=\sum_z\sum_{\ell=1}^q z^\ell/\ell,\qquad
                        1\le q\le\infty .
$$
For $q=\infty$ use $A_*(\infty)=\sum_z-\log(1-z)$. The test is
$$
 \boxed{\qquad g=O(\log L),\qquad
     J\le L^\gamma\ \text{for some fixed }0\le\gamma<5/4,\qquad
                        A_*(q)=o(\mathcal U).\qquad}                  \tag{1}
$$
Multiplicity is fully retained in the geometric prices $g,D$. It can be dropped in the interpolation. In particular the first two conditions follow from $H_j=O(L^\alpha)$ for fixed $\alpha<5/4$, by $Z_j\le8H_j$ and $J\le H_j-1$.

Under (1), the return to any matched bounded local prediction at **every** diverging physical delay through $qT$ tends to the full limiting zero atom. If $q=\infty$, the limiting vacuum is simple and the physical edge is at least $3/C_*$ on that matched completion. In particular,
$$
 \begin{gathered}
 H_j=O(1)\quad\Longrightarrow\quad
 \text{detection for every }B\to\infty\text{ with }
       \log(1+B)=o(\mathcal U_0),\qquad
 \mathcal U_0=\frac{L^{5/4}}{(\log L)^{3/4}},\\
 H_j=O(1),\quad -\log(1-r^j)=o(\mathcal U_0)
       \quad\Longrightarrow\quad \text{simplicity and the stated edge},       \tag{2}
 \end{gathered}
$$
where $r$ is the largest excited neutral eigenvalue of $R$. Indeed $A_*(q)\le J(1+\log q)$ for finite $q$. For $q=\infty$, values $z\le1/2$ cost at most $2z$ each and only $2J$ larger ones are possible. In (2), $D=O(1)$ and $\mathcal U\asymp \mathcal U_0$. The same formulas apply to varying sequences of local readings on a fixed physical support bound when their Gram limits exist. Neither bound in the second line has been established at the actual crossing.

## 2. The scale choice

Use the [ZC46 (7)](zcritic46.md) cube of [RP47 §3](rect47.md), fixed even pitch $p_0\asymp m$ chosen at least $1600(d+16d)$, side $r_0$ the largest dyadic at most $c_0 L/(D+t)$ with fixed $t\ge1$. Its mean is $G$ for a real gauge-invariant mark of modulus at most one in $[0,d]\times[-d,d]^3$, even $d\asymp m$. All spatial spans are strictly less than $n/2$. Fix $0<\delta<1/4$ and take
$$
 b=\lfloor\epsilon b_*\rfloor,\qquad
 K=\left(\frac{r_0^2}{bL}\right)^{1/3},\qquad
                k=\lfloor bn/(2j)\rfloor .
$$
Use a sufficiently small constant $\epsilon>0$ depending on the fixed support bounds, the constants in $g=O(\log L)$, $\delta,t,C_*$. All these parameters are fixed before sending the cutoff to its limit. Since $1\le D\le1+g=O(\log L)$, $b_*\to\infty$. The balances are
$$
 K\asymp_t \epsilon^{-1/3} b_*D\log L,\qquad
 \frac{b g}{K}=O_t(\epsilon^{4/3}),\qquad
 \frac{r_0 K}{\log L}\asymp_t \epsilon^{-1/3}\mathcal U,\qquad
              k\asymp_{\epsilon,C_*}\mathcal U/\log L.                \tag{3}
$$
In particular $K/\log L\to\infty$. The small constant is needed even when the initial heat is a fixed power of $L$.

For each of the first $k$ lags $h=d+v j$, $0\le v<k$, we have $h$ even and $h+d\le bn$ eventually. First pass from stationary time to time period $2bn$. Double $x,z$ only to $2n$ and compress the $y$ strips to $p=6j$ as in [the unequal-period comparison](scalecritic47.md). The probability loss in going to $(2bn,2n,n,2n)$ is a fixed power $1/32$ and a factor $\exp(O(bg))$. The first coordinate is time. The key is that $x,z$ need not grow with $b$. The comparison on the diagonal uses $n$ positive transfer steps and a tangential length $2bn$.

Take each of the $O(\log L)$ residue classes in $y$ used in RP47 (7). Each has $M\asymp r_0/\log L$ planes with spacing at least $4j$ around the full period. For a plane mean $G_i$ let $A_i=\{|G_i-U_0^hG_i|\ge\delta/2\}$. The square bracket in that product estimate, before taking its square root, is now
$$
 \begin{split}
 Z_p(2bn,2n,2n)\,Q_{2bn,2n,p,2n}(A_i)
 &\le C_\delta(1+bL)\exp\{C b g-c_\delta K\}\\
 &\le \exp(-c'_\delta K).                                           \tag{4}
 \end{split}
$$
Indeed the [increment proof](rpcritic47.md) uses the diagonal moment price $Z_n(B)^{2b}/Z_{2bn}(B)$ with $B=(2n,p,2n)$, and a time-arc price no larger than that. Both and the displayed $Z_p$ cost at most $\exp(O(bg))$ by the [geometry proof](scalecritic47.md), all with their actual Perron values. Equation (3) then gives the last bound after choosing $\epsilon$ sufficiently small. In this calculation the clipping height is of order $K/r_0$. The two exponents for the plane come from the single-increment deviation cost $r_0(K/r_0)=K$ and the clipped sum cost $1/[bL(K/r_0)^2]=K$.

At least $\delta M/4$ events occur in one class if $G$ changes by $\delta$. The price $2^M$ of choosing the subset is absorbed since $K\to\infty$. The one trace gap, enlargement costs and class count have log price $O(bg+\log L)=o(MK)$. The fixed power in the passage to stationary probability only changes constants. Thus
$$
      \sup_{0\le v<k} P(|G-U_0^{d+vj}G|\ge\delta)
                         \le \exp(-c_{\delta,t}\mathcal U) .          \tag{5}
$$
There is a single field throughout this estimate, including inside each plane moment. No independent spatial sampling or product stationary marginal was used.

## 3. Interpolation, stationary projection and matching

Use SL47 (6) on the entire cube. For two Borel subsets of the reading range at mutual distance at least $\delta$, the pair probabilities at every integer $1\le v\le q$ are bounded by
$$
 e^{A_*(q)}\left[2k e^J e^{-c_{\delta,t}\mathcal U}
                  +\left(\frac{J}{k-1}\right)^{k-1}\right]=o(1).     \tag{6}
$$
In SL47 (7) list the vacuum and the $k-1$ largest **distinct** excited positive nodes, padding with zeros if exhausted. Repeated eigenvalues require only one correct value in the functional calculus. Any positive spectral point missed by the list uses one additional distinct node in the complete homogeneous sum of the remainder. Hence the same coefficient and remainder proofs use $J,A_*$ as written. At zero the extra variable costs nothing. A zero remainder is allowed. For $J>0$,
$\log((k-1)/J)\ge(5/4-\gamma-o(1))\log L$,
so the last power costs $\exp(-c\mathcal U)$. Also $J\le A_*(q)$.

The remaining steps are those of [SL47 §4](lag47.md). For each fixed $\delta,t$ the probability comparison is uniform through the full range of $v$, even though $k$ was chosen after $\delta,t$. The cube is independent of $\delta$. Partition its value range into intervals of diameter at most $\delta$, send the cutoff to its limit and then $\delta$ to zero. Projecting the raw difference gives $(1-R^{d+vj})V(G)$. On $[0,c_3/r_0]$ the averaging multiplier is bounded below by $1/2$ outside weight $O(e^{-t})$. Above that range the factor $e^{-L^2 x}$ vanishes uniformly. Send $t$ to infinity. With $\nu_f$ the physical energy measure of the original prediction $f$, this proves
$$
           \sup_{0\le w\le qT}
              \int e^{-L^2 x}(1-e^{-w x})\,d\nu_f(x)\to0 .          \tag{7}
$$
This finite-cutoff control is absolute, uniform over the bounded readings, and allows another multiplier $e^{-u x}$ for any $u\ge0$. By [ZC46 (1)](zcritic46.md), returns at every diverging delay through $L^2=o((L/D)^3)$ converge to the limiting atom under positive-time Gram matching to a strongly continuous positive-energy system. Monotonicity and (7) give the extension in §1. At $q=\infty$ one may also take infinite delay at each finite cutoff, where only the stationary constant remains. Subtract that constant and pass by linear span and closure. [RR46 (1)–(2)](rows46.md) applies with $\delta_{\rm RR}=0$ under the logarithmic bound on $g$. Consequently for every $f$ orthogonal to the vacuum in that matched completion, every $\tau>0$ and every $u\ge0$,
$$
 \|e^{-(u+\tau)E_{\rm lim}} f\|
                  \le e^{-3\tau/C_*}\|e^{-u E_{\rm lim}}f\|.
$$
No corresponding relative bound on arbitrary normalized cutoff vectors at divergent cutoff waits has been shown.

Under bounded heat, [VS47 §§1–2](visible47.md) now holds with $\mathcal U_0$ replacing $L$ in the negative exponential defining its spectral window, in the exponentially small charge error, and in the allowed logarithm of the period ratio. For example $k_0$ independent local invariants require a $k_0$-dimensional subspace with $1-R^j\le e^{-c\mathcal U_0}$ in spectral support and stationary $L^1$ at least $\eta$ times $L^2$ for every combination. Indeed the subsequence delay $q=\lceil L e^{c_m \mathcal U_0}\rceil$ for $c_m\downarrow0$ has $\log q=o(\mathcal U_0)$ in the proof of VS47 (1).

## 4. Discrimination and remaining work

* A synchronized visible sign at energy $e^{-L}$ passes both scalar tests in the second line of (2). At a fixed positive physical lag its change probability is of order $e^{-L}$, too large for (5). The older exponent proportional to $L$ by itself could not exclude this case. At energy $e^{-L^2}$ such a sign can evade (5) and fails the infinite budget. A rare sign can evade the scalar test but carry negligible stationary overlap, as in VS47.
* For the free massless Bose comparison without its zero oscillator, order $(L/\log L)^3$ independent momenta in $1\le T|\mathbf p|\le2$ give a constant contribution each to **log** heat. This violates the first condition of (1). Independent modes of fixed energy $E$ with $C_*E>3$ and multiplicity $\lfloor L^3\rfloor$ satisfy (2). These comparisons test stated hypotheses outside Wilson theory.
* No dynamics at the positive MC35 calibration force (1) here. Seek the true upper on $H_j$ and exclude or prove invisibility of the remaining superlinearly small splittings. Use actual closure and stationary probabilities in [VS47 (5)–(6)](visible47.md). The fixed-size compactness input of [PC46](compact46.md), nontriviality and continuum identification on the proposed sequence are separate. No claim for general gauge groups follows.

[Scale and interpolation checks](scale47.py) · [output](SCALE47.txt). The [round prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round47.md) and the linked finite proofs supply the context. These controls give no asymptotic or independent verification.
