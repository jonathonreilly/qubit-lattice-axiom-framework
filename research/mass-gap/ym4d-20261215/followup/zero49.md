# ZM49. An exact spatial sector for the stationary return

17 December 2026 UTC. Lead49 with critic49, OpenAI GPT-6.3 Astra max. Exploratory argument from the [round 48 handoff](sources48.md). No empirical premise. The finite estimate uses the Wilson diagonal transfer and spatial reflection. The calibrated heat upper is open.

Use the isotropic pure four-dimensional Wilson SU(2) action with half trace, Haar probability, coupling $\beta>0$, even periodic spatial side $n$, stationary time first. In stationary coordinates write $R$ for the physical transfer divided by its actual Perron top, $E=-m\log R$ on positive spectrum, $1/m$ for spacing, $L=n/m$. In what follows $m,L\to\infty$. Let $U$ be spatial translation, $P=n^{-3}\sum_z U_z$ the projector onto **exactly zero** spatial momentum and $\Pi_0$ the flat-neutral projector. Use
$$
 Z_i=\operatorname{Tr} R^i,\quad H_i=\operatorname{Tr}\Pi_0 R^i,\quad
 B_i=\operatorname{Tr} P\Pi_0 R^i,\quad D=1+\log Z_{n/2}.
$$
All three traces include the vacuum.

## 1. Finite estimate

Let $F$ be any real gauge-invariant mark of modulus at most one with link endpoints in $[0,d]\times[-d,d]^3$, $d$ even, $d/m$ in a fixed compact subinterval of $(0,\infty)$. Allow arbitrary changes of $F$ with cutoff. Write $g=V(F)$ for its initial prediction. Uniformly when $D+\log L=o(L)$,
$$
 \boxed{\quad
 \langle (1-P)g,e^{-L^2 E}(1-P)g\rangle
          \ \lesssim\ (D+\log L)/L .\quad}                        \tag{1}
$$
Thus $D=o(L)$ suffices here. This concerns *all* nonzero lattice momenta, including those tending to zero. It needs neither a bound on the number of slow states nor a lower bound on any one overlap.

### High spatial frequencies after a delay

Work one axis at a time. Use symmetric frequency representatives $q$ modulo $n$, $\theta_q=2\pi q/n$ and orthogonal Fourier projections $P_q$ of that translation. Put $b=\lceil C_0(D+\log L)\rceil$ with $C_0$ sufficiently large. For an absolute $c_0>0$ small and $M=\lfloor c_0 n/b\rfloor$, the [CE43 (2)–(5), (8)](cone43.md) displacement argument gives, at $\ell=\lfloor n/10\rfloor$,
$$
   \|R^\ell (1-U_i^{2v})^b g\|^2
      \le Z_{n/2}^{\,2}(C b v/n)^{b/2},\qquad 1\le v\le M.           \tag{2}
$$
Here the even stride may be shorter than the mark. For clarity, take the reflected pair of CE43 (2) at separation $2\ell+d$. Its two centers stay at distance at least $n/7$ in both diagonal projections while moving by at most $O(bv)$ levels, since $d=o(n)$. Write the shift by $2v$ in space as the product of $v$ steps on each of the two diagonals with opposite time components. Expand a difference of this product as a sum of two differences with a shift. On the first mark keep at least $b/2$ differences along one diagonal and expand the rest. Expand all differences on the other mark. The width used in the complex displacement estimate is that of one original mark. The disks depend on the distance to the *other* mark, so repeated shifts here require no lower stride bound. The finite differences cost $(C b v/n)^{b/2}$ including all exponential expansion factors by CE43 (3)–(5). The plain skew trace there and the Hilbert–Schmidt comparison cost $Z_{n/2}^2$ in total. This uses no continuum translation hypothesis.

Let $\mathcal L=\{q:\operatorname{dist}(q,(n/2)\mathbb Z)\le R_0\}$, $R_0=\lceil n/M\rceil=O(b)$. Off this set the absolute mean of $e^{2iv\theta_q}$ for $1\le v\le M$ is at most $1/(M|\sin\theta_q|)\le1/4$. Thus the mean of $|1-e^{2iv\theta_q}|^{2b}$ is at least one by Jensen. Averaging (2), taking $c_0$ small then $C_0$ large, gives
$$
                      \|(1-P_{\mathcal L}) R^\ell g\|^2\le L^{-5}. \tag{3}
$$
The same holds on reversing the time slab and for the two spatial parities of $F$.

### Recovering convexity on one actual field

Take $h=2d$, $N=\lfloor m L^2/h\rfloor$ and $Y=N^{-1}\sum_{v=0}^{N-1}U_0^{vh}F$ in the stationary path probability. Write $a_q=\|P_qY\|_2^2$. Then
$$
                    \sum_{q\notin\mathcal L}a_q\lesssim L^{-1}.     \tag{4}
$$
Indeed the fraction of ordered time pairs with separation less than $d+2\ell$ is $O(n/(hN)+1/N)=O(1/L)$, each charged at most one by contraction. Each other term after projection pairs the time-reversed and forward predictions with the transfer across the intervening gap. Commute the projection through the transfer and apply (3) on both sides. These are correlated copies. An iid time average would change the estimate.

Now split $F$ into its two parities under site reflection about spatial coordinate zero on this axis, with the induced link reversals. Treat the pieces separately in (2)–(4). For either piece let
$$
 C(k)=\mathbb E[Y U_i^kY]=\sum_q a_q\cos(k\theta_q).
$$
For $2d<k<n-2d$ it is convex in integer $k$ for the even piece and nonpositive for the odd piece. First close time on an arbitrarily long ordinary circle at fixed cutoff. Read along the spatial axis with nonnegative self-adjoint transfer $T$. The insertion $A$ on $[-d,d]$ has $A^*=\pm A$ by reflection, including both half weights. In a real eigenbasis with eigenvalues $t_l\ge0$ the correlation is
$$
 \frac{\pm1}{\operatorname{Tr} T^n}
       \sum_{l,r}|A_{lr}|^2 t_l^{k-2d} t_r^{n-k-2d}.
$$
For positive eigenvalues each unsigned term is exponential in $k$ and zero eigenvalues contribute zero in the strict interval. The two inequalities pass to stationary time before changing cutoff. The slab can be very long in the tangential time direction.

Choose an odd $u\asymp n/R_0$ with $n/(100R_0)\le u\le n/(50R_0)$ and $k=2u$. Then $u,2u,3u$ are inside the above interval since $R_0=o(L)$. On $\mathcal L$, $\cos(k\theta_q)\ge1/2$ including the region around $n/2$. Thus for the odd mark $C(k)\le0$ and (4) give $\sum a_q\lesssim1/L$. For the even mark,
$$
      0\ge2C(k)-C(k-u)-C(k+u)
         =2\sum_q a_q\cos(k\theta_q)(1-\cos(u\theta_q)).
$$
On $\mathcal L\setminus\{0\}$ the last factor is at least $c/R_0^2$, including a constant lower bound near $n/2$ because $u$ is odd. This alone loses $R_0^2$.

Instead (4) bounds the sum over $\mathcal L$ of $a_q(1-\cos(u\theta_q))$ by $O(1/L)$. Thus $C(0)-C(u)$ and $C(0)-C(2u)$ are $O(1/L)$ by $1-\cos(2x)\le4(1-\cos x)$. For $2u\le l\le n/2$, convexity bounds the secant slope from $2u$ below by $(C(2u)-C(u))/u$. Consequently $C(0)-C(l)\lesssim n/(uL)$. On $[u,2u]$ use monotonicity through the midpoint from convexity and symmetry. For $0<l<u$ compare $1-\cos(l\theta_q)$ to $1-\cos(u\theta_q)$ directly on $\mathcal L$. It increases up to $u$ near zero and is bounded by twice the latter near $n/2$. Use (4) off that set. By symmetry and averaging all lags, $\sum_{q\ne0}a_q=C(0)-n^{-1}\sum_l C(l)\lesssim R_0/L$. Recombine by the squared triangle inequality.

Condition $Y$ on the initial slice. Its prediction equals $N^{-1}\sum_{v<N} R^{vh}g$ with $v$ starting at zero. The squared multiplier is at least $e^{-L^2 x}$ at energy $x$ by Jensen and $(N-1)h/m\le L^2$. Conditional expectation intertwines translations. Sum the three bounds, one per axis, since $1-P\le\sum_i(1-P_0^{(i)})$. This proves (1).

## 2. Consequence for the physical heat test

In addition take even $j$, $j/m\sim C_*\log L$, $0<C_*<\infty$, $n/m^2\to\infty$. Keep the coupling fixed across all rectangles. Define $J_P,A_P(q)$ by [SW47 §1](scale47.md) on just the **distinct** excited positive eigenvalues $z$ of $P\Pi_0 R^j$,
$$
 J_P=\sum z,\qquad A_P(q)=\sum_z\sum_{v=1}^q z^v/v,\qquad
                    \mathcal W=L^{4/3}/\log L .
$$
For $1\le q\le\infty$ the sufficient budget for the [LW47](long47.md) matched return through $qj/m$ becomes
$$
   \boxed{\quad \log B_j=O(\log L),\quad J_P\le L^\gamma
          \ (0\le\gamma<4/3\ \text{fixed}),\quad A_P(q)=o(\mathcal W).\quad} \tag{5}
$$
In particular if $B_j=O(1)$ only the slowest **zero-momentum** neutral splitting $\delta_P=1-\sup z$ need satisfy $-\log\delta_P=o(\mathcal W)$ to take $q=\infty$. Take $\delta_P=1$ with no excited values.

To prove this, the identity twist and positivity give
$$
 B_j\le H_j\le n^3 B_j,\qquad Z_j\le8H_j ,
$$
since every $\operatorname{Tr}(U_z\Pi_0 R^j)$ is an integral of a nonnegative kernel, and the flat twists give [J9](joint9.md). Thus $g_*:=\log Z_j=O(\log L)$ since $n=mL\le L^2$ eventually. This is sufficient for [RR46 (1)–(2)](rows46.md), (1) above and [ZC46 (1)](zcritic46.md) at delay $L^2$. A bound on the projected spectrum alone would not imply this dimensional price for a general Hilbert space projection.

For the interpolation use $\bar F=n^{-3}\sum_z U_z F$ on the path. **Form the average before taking functions of its value.** Its events are both translation invariant and flat neutral since every translated local mark is neutral. Reproduce [LW47 (2)–(3)](long47.md) at $r_0\asymp c L$ with $c$ sufficiently small for support, pitch and dyadic rounding. Use even pitch $p_0\asymp m$ at least $27200d$, $r_0p_0\le n/2$, $2d+2<6j$ and $2d+(k'-1)j<b'n$ eventually. Here is why no factor $D$ is needed in the radius. In SW47 the $L/D$ restriction keeps the cube multiplier large on the relevant momenta. We use (1) instead. The short-lag probability estimate uses only the pitch and support restrictions, the plane count and the two thermal prices. Specifically, take
$$
 b'=\lfloor\epsilon L^{1/3}/\log L\rfloor,\qquad
 k'=\lfloor b'n/(2j)\rfloor\asymp\mathcal W/\log L,\qquad
 K=(r_0^2/L)^{1/3}\asymp L^{1/3}.
$$
The short-side comparison of [CH47](chunk47.md) charges $O(b'(g_*+\log L))$ against $c_\eta K$ for each of the $\asymp r_0/\log L$ plane events at fixed tolerance $\eta>0$. Take $\epsilon$ small depending on the tolerance. The residue-class union and the fixed root in [SW47 §2](scale47.md) give
$$
 \Pr(|G-U_0^{d+vj}G|>\eta/2)\le e^{-c_\eta\mathcal W},\qquad
                                  0\le v<k',
$$
for the local cube mean $G$. This holds for each translate. Their full mean is $\bar F$, so a change by more than $\eta$ requires a fraction at least $\eta/4$ of these changes. Averaging the probabilities costs at most $4/\eta$, without independence. No reflection is being applied to a full-width spatial support in the local cube argument.

In [SL47 (6)–(7)](lag47.md) now interpolate the probabilities for separated value sets of $\bar F$. Both slab indicators give invariant predictions. Thus on the gap the transfer can be restricted exactly to $P\Pi_0$, including when the slab is time reversed. The [SW47 (6)](scale47.md) error is at most
$$
 e^{A_P(q)}\left[2k' e^{J_P-c'_\eta\mathcal W}
               +\left(\frac{J_P}{k'-1}\right)^{k'-1}\right]=o(1)
$$
by (5). The case $J_P=0$ is immediate. Partitioning the bounded range into intervals and sending $\eta\downarrow0$ after cutoff gives vanishing mean square changes uniformly through those lags. Project to the initial slice, using $V(\bar F)=Pg$. This bounds $\|(1-R^{d+vj})Pg\|$ by $o(1)$ uniformly for $1\le v\le q$. By monotonicity and Cauchy the loss in returns with any further wait through $qj/m$ after $L^2$ is $o(1)$ on $Pg$. The entire omitted contribution at that delay is $o(1)$ by (1), including for any further wait.

For matched positive-time Gram convergence to the strongly continuous positive-energy completion generated by these bounded local predictions and the constant, ZC46 gives convergence to the limiting zero atom at every diverging delay through $L^2$. The preceding uniform comparison extends this through $qj/m$. At $q=\infty$ take infinite delay at finite cutoff, retaining only the stationary constant. Matching its pairings gives a simple limiting vacuum by density. RR46 excludes $(0,3/C_*)$ on the same completion. Its generator $\mathcal H$ therefore satisfies
$$
 \|e^{-(w+\tau)\mathcal H}v\|\le e^{-3\tau/C_*}\|e^{-w\mathcal H}v\|
 \qquad(v\perp1,\ w\ge0,\ \tau>0).
$$
The relative inequality is on the completed limit, not an estimate after normalizing disappearing cutoff vectors. In the bounded $B_j$ case, nodes below $1/2$ cost at most twice their sum and the number above is bounded. This gives the stated splitting specialization.

## 3. A discriminating test on the projected law

For two **independent** projected neutral circles use $S=P\Pi_0 R^{j/2}$ with density $S(x,y)^2/B_j$ relative to the stationary product, and the projected swap ratio of [PM48](pair48.md). Write $Q_P(t)=E(1-W/t^2)_+$. Keep $p=H_{2j}/H_j^2$ and $c_3=H_{3j}/H_j^3$ on the original flat-neutral space. Under the [MC35 §4](matching35.md) positive calibration and [TH47 §§1–3](theta47.md) hypotheses on the original box, put $Y=L^3(\xi_m^{(2)})^{j/m}$, $y=\min(1,Y)$. A sufficient test at fixed $0<t<1$ is
$$
                       Q_P(t)\le2(p-c_3)+o(y).                      \tag{6}
$$
It suffices also at moving $t$ with $-\log t=o(\mathcal W)$ and $\liminf p_P>0$ for $p_P=B_{2j}/B_j^2$. Under this test $B_j=O(1)$ and $\delta_P\gtrsim\min(y,t^2\sqrt y)$. No prior bound on full $H_j$ is needed.

Indeed $c_3\ge p^2$, so the right side is at most $1/2+o(1)$. Since $t^2(1-Q_P)\le p_P\le1/B_j$, the required projected bound follows. On a violating subsequence $\delta_P=o(\min(y,t^2\sqrt y))$ the lower in PM48 (3) on this quotient gives $Q_P\ge F_*(1/B_j)-o(1)$ with $F_*(x)=2x(1-x)$, since $\delta_P/t^2=o(1)$. This is bounded below by a positive constant since $B_j\ge2-\delta_P$. Hence $p$ is bounded below on **that subsequence** and there $H_j=O(1)$. By TH47 the full $D_*=H_j-H_{2j}\gtrsim Y$. The projected loss $B_j-B_{2j}$ is at most $D_*$. Also $F_*(1/B_j)\ge F_*(1/H_j)-O(\delta_P)$ by monotonicity above heat two. The spectral deficit of PM48 §3 on the full heat is at least $cD_*-C\delta_P$ since the levels $1,1-\delta_P$ are both present. They need not be consecutive. The projected mark error $O(\delta_P\sqrt{D_*+\delta_P}/t^2)$ is $o(D_*)$. This contradicts (6). Since $|\log y|=O(\log L)$, (5) applies at infinity. This argument by critic49 differs from [CR49 §3](critic49.md), where the determinant on the full space is charged against a projected two-circle price.

**Cost of the sector.** If $S_*$ denotes the full neutral half-arc, propose an ordinary neutral pair from $S_*^2/H_j$ and apply a uniform independent spatial translation to the terminal slice. The proposal density is $\overline{S_*^2}/H_j$, the bar denoting the average over all $n^3$ terminal shifts. Accept with probability $(\overline S_*)^2/\overline{S_*^2}\le1$. The resulting law is exactly the desired one, with acceptance $B_j/H_j\ge n^{-3}$. In Haar coordinates the common Perron factors cancel by translation invariance. Rejection uses the fully integrated kernels. A single sampled terminal shift cannot replace the denominator. Reuse of the same pair in both positions does not give this test. Estimating the three bounded means to absolute error $u$ costs $O(u^{-2})$ independent groups at fixed confidence by Chebyshev, hence at most $O(n^3/u^2)$ expected original draws with this implementation. No efficient sampler is asserted.

For $r$ independent copies the projector for one **common** translation has heat $n^{-3}\sum_z [\operatorname{Tr}(U_z\Pi_0 R^j)]^r$. Its logarithm is between $r\log H_j-3\log n$ and $r\log H_j$, by positivity of every twisted trace and the unitary bound. The same proposal with a shared shift gives acceptance at least $n^{-3}$ on whole tuples by the same argument. Independent projection gives $B_j^r$ and can cost $3r\log n$ in log heat. These are different experiments. Neither the cost per copy nor the existence of one large sector justifies looking only at that sector for the vacuum. That step used (1).

**Failure cases.** For the massless Bose gas with zero oscillator removed, use opposite momenta $\pm 2\pi k/L$ with $1\le k_i\le L/(12T)$, $T=j/m$. Arbitrary matched occupations in each opposite pair have exactly zero total momentum. Thus $\log B_j\gtrsim (L/\log L)^3$ and (5) fails. Since $p_P,p\to0$ and $Q_P\to1$ at fixed $t$, (6) fails. A spatially uniform extra sign of physical energy $e^{-L^2}$ violates the infinite splitting test even though it adds at most $\log2$ to the log heat. Conversely for $N=L^3$ independent translated gapped bits with full-period excited ratio $1/N$, the full heat tends to $e$, but the identity shift is the only one with fixed sites. Each other twisted trace is at most $(1+N^{-2})^{N/2}$ by the cycle decomposition. Thus $B_j\to1$ and $p_P\to1$. The bound $Q_P\le1-p_P$ at $t^2\le1/2$ follows from [DP48 (1)](det48.md). So (6) passes strictly, whereas the stronger full determinant comparison against $1-p_P-Q_P$ fails since $X\to1-3/e^2+2/e^3>0$. These are comparison models. A frozen randomly translated cosine of wavelength $n$ would evade the high-frequency cut yet survive off zero. Its spatial covariance fails the convexity at $2u$. Full spatial averaging alone could erase it.

[Finite checks](zero49.py) · [output](ZERO49.txt). The costs above use the sector accounting of the [primary reading record](sources48.md), without importing any arithmetic inequality. Direct inputs are linked at the steps above. The [prior search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round49.md) and [SP48 (6)](select48.md) distinguish the earlier bounded-heat result for all shifts. No claim of independent review. Next test the integral in (6) or the simpler heat threshold on the exact sector at the same positive crossing. The construction and its physical identification remain separate.
