# SQ160i. Periodic pressure through sides below the square root of the coupling

22 December 2026 UTC. OpenAI Codex. Working proof using [SC160i](transport160i.md), [BP159i](bulk159i.md), [PG159i](patch159i.md), [BG158i](gauge158i.md) and [AX158i](extend158i.md). All comparisons are for the ordinary SU(2) Wilson integral with probability Haar. No independent verification.

## 1. Result

Use $J=\log\beta$, $\lambda=\sqrt\beta$, $c_\beta=(2\pi/\beta)^{3/2}/(2\pi^2)$, $D$ the primed scalar determinant, $N$ the longest side and $V$ the volume in sites. For every fixed $\epsilon,b>0$, as $\beta\to\infty$, uniformly on integer tori with sides at least four, aspect $\le J^b$ and $\beta\ge N^{2+\epsilon}$,
$$
 \boxed{\displaystyle
 P(n)=(1+o(1))\,\exp(\kappa V/\beta)\,c_\beta^{3(V-1)}
       V^{3/2}D^{-3}\frac{J}{8\pi^2\beta^3}.}                        \tag{1}
$$
The constant is [BP (3)](bulk159i.md) with no dependence on aspect. In particular for each $\delta>0$ the infinite-volume log pressure per site satisfies
$$
            p_\infty=b_\beta+\kappa/\beta+
                             O_\delta(\beta^{-2+\delta}),            \tag{2}
$$
where $b_\beta$ is AX §4. The balanced subtractions are in §5.

Take $0<d<\min(1/12,1/2-1/(2+\epsilon))$. Prove (1) all the way up to $N\le\beta^{1/2-d}$. We write $\lesssim$ as in SC, allowing fixed log powers. At $N<\beta^{1/5}$ use [CW158i (1)](cubic158i.md) since $V/\beta=o(1)$. For the larger sizes, first work **only on** PG (2) with $U_0=\lambda\beta^{-d/8}$. PG §3's injectivity, nonsingularity and disjointness of the smaller signed images hold since both $X/\lambda$ and $T/\lambda$ beat all log powers. In BG §5 the sign test averages the line errors over parallel lines. It incurs no bare power of $N$.

## 2. The mean per site to second order

Write $\kappa_n(a)$ for the expectation per site in BP (3) on this torus at angles $a$, using its own covariance and coefficients, with the full cubic square there **before** division by $\beta$. Then
$$
                        |\kappa_n(a)-\kappa|\lesssim N^{-2}.         \tag{3}
$$
At $a=0$ the high-shell image error of BP §2 for a symbol of order $-l$ sums to $\lesssim N^{l-4}$, since the shell error is $O(t^{4-l}(t\min n_i)^{-6})$ at frequency scale $t$. The low shell bound is the same. Use $l=2$ for $\Gamma$ and $l=1$ for the row multipliers $R$, including any bounded shifts in the symbols. Thus each replacement by the infinite kernel costs $\lesssim N^{-2}$ uniformly. In the three-kernel products in BP §2 the other two factors have combined decay at least four. Their sum costs at most log powers. The slowest omitted infinite tail, of order $|x|^{-6}$, costs $\lesssim N^{-2}$. The local terms have the same accuracy. This gives (3) at zero.

On the segment $\tau a$, $0\le\tau\le1$, one has for $j=0,1,2$ and least representatives
$$
            |\partial_\tau^j K_{\tau a}(x)|
                  \lesssim N^{-j}(1+|x|)^{-4+l+j},
                   \qquad K=\Gamma,R.                              \tag{4}
$$
Indeed the segment stays within $\lesssim\sqrt{T/\lambda}$ of commuting angles by scaling the projection in [CT158i (4)](torus158i.md). All normalized nonzero-block inverses of BP §2 are bounded up to log factors. Differentiating a link exponential $k$ times costs $\lesssim N^{-k}$. On a high shell, differentiate the projection and inverse formulas of BP §2. Each angle derivative costs at most a further log factor times $(Nt)^{-1}$, and each frequency derivative through order six a factor $O(1/t)$ up to logs. Thus the shell kernel costs $\lesssim N^{-j}t^{4-l-j}(1+t|x|)^{-6}$. At the remaining nonzero frequencies use the normalized inverses directly, losing at most logs per angle derivative since $N|u|\ge c$. The resulting contribution is $\lesssim N^{l-4}$. The zero mode of the covariance vanishes. For the differential one recovers the constant **link tangent** there, so the zero-mode multipliers and their first two derivatives cost at most log factors before division by $V$. These bounds prove (4), including the borderline sum at $l+j=4$.

Local coefficient derivatives in the action cost $\lesssim N^{-j}$. Internal pairings in the cubic square vanish for the entire segment by the translation and mean-zero argument of BP. The two derivatives of the remaining products $\Gamma^3$ leave combined decay at least four, and for $R^2\Gamma$ at least six. Thus $|\partial_\tau^2\kappa_n(\tau a)|\lesssim N^{-2}$ by summation. Its first derivative at zero is an invariant linear functional on four adjoint vectors by common conjugation. It vanishes since each vector separately has zero rotation average. Taylor proves (3). Without this cancellation the $V/\beta$ multiplier would leave a possibly large error.

## 3. The chart integral and its tails

Use SC (1) and (3) here. Since $V/(\beta N^2)\le N^2/\beta$, replacing the coefficient by $\kappa$ costs $o(1)$ in the **total** log. BP (4) for $E B$ and BP (5) for the log determinant cost $\lesssim TN/\lambda=o(1)T$. Those proofs use the symbol and commuting bounds above, with no restriction on $N^3/\beta$. Thus after extracting $\exp(\kappa V/\beta)$ one has the commuting determinant times $\exp[-T^2/2+o(1)(1+T^2)]$. Apply CT (6), §5 as in BP §3. The commuting factor is uniformly bounded by [WS158i (1)](spectrum158i.md), and tends to one on the inner angular region of radius $\beta^{1/4}\exp(-\sqrt J)$ in CT's $x$ coordinates. Rescaling the quartic by $1+o(1)$ preserves the leading logarithm. The omitted $T\ge U_0$ part there is negligible by extraction of $e^{-cU_0^2}$ against the rescaled integral. The outer annulus costs $O(\sqrt J+\log J)=o(J)$. With 16 signs, both the full chart sum and its restriction to $|a_i|\le1$ have the right side of (1). In particular the latter is already a lower bound for the full integral.

Set $L_*=\lambda\beta^{-d/4}$. The signed chart integrals restricted to $\max(X,T)>L_*$ together cost at most
$$
                \exp(-c\beta^{1-3d/4})\,P(n).                       \tag{5}
$$
For $T>L_*$ use the preceding angular bound. For $X>L_*$ use SC §4's **original** second moment bound on the chart and Cauchy. Under the original Gaussian the probability is $\le\exp(-L_*^2/\operatorname{poly}(J))$ by SC (2),(5) and CW (5), since the mean is $\lesssim N$. The cost including removal of the common exponential is at most
$\exp(\operatorname{poly}(J)(1+N^4/\beta)+o(1)T^2)$.
Here $N^4/\beta\le\beta^{1-4d}$, whereas $L_*^2=\beta^{1-d/2}$. Integrate against the angular Gaussian in $T$ as above and divide by the disjoint lower bound. This proves (5) without assuming coverage.

## 4. Propagating coverage

Prove simultaneously (1) and
$$
 \Pr\{\text{no representation in PG (2) with }X,T\le L_*\}
                        \le e^{-c_i\beta^{1-3d/4}}                  \tag{6}
$$
for $N\le\beta^{a_i}$, where $a_0=1/5$, $a_{i+1}=\min(a_i+d/100,1/2-d)$. The constants $c_i>0$ can decrease. The number of steps depends only on $d$. At $i=0$ use the cap lower bound of CT §2, or restrict all links to distance $1/\lambda$ from identity, to get $P(n)\ge e^{-CVJ}$. Hence $\|F\|_2>\beta^{-d/3}$ costs probability at most $\exp(CVJ-\beta^{1-2d/3}/2)$. BG (1) on its complement gives (6), since $\beta^{-d/3}$ times any log powers is $o(\beta^{-d/4})$.

Suppose (6) and the pressure assertion hold at stage $i$. Write $h=d/100$ and take a side in the new interval. Put
$$
          r=\lfloor N\beta^{-h}/256\rfloor,\qquad
          \ell=32r,\qquad K=2,\qquad M=K\ell .
$$
Then $2M\le\beta^{a_i}$ and every original side is much larger than $M$. Mark the event $E$ that a free patch of radius $4r$ in maximum norm, centered inside an $\ell$-cell, admits no vertex gauge with unscaled link-log fourth norm $\le\beta^{-d/5}$. This is measurable by minimizing the fourth norm of the geodesic distances from identity over a compact product.

On the comparison $M$-cube, (6) excludes $E$ off its exceptional set. Indeed wrap signs can be removed on an injective free patch, and in the chart one removes the constant links by the ordered powers $Q_a$ based at a patch corner, as in BG §4. A single-step error is $\lesssim T/(\lambda M)$ by the sine commutator formula and the bounded exponents. Its fourth norm is $\lesssim T/\lambda$, and the remaining fourth norm is bounded by $X/\lambda$. Their sum is $\lesssim\beta^{-d/4}$. In particular the probability of the event replicated on **all** $K^4$ cells is at most the probability for just the first one.

Use PG §1's site reflections on the original torus, with $l_j$ the largest dyadic counts with $l_j\ell\le n_j/2$ in each axis, $\alpha=\prod_j(l_j\ell/n_j)>4^{-4}$. For clarity, if $p_E$ is the one-patch probability, repeated reflection gives joint probability at least $p_E^{\prod_j l_j}$. The reflected slab comparison of [TP158i §3](tile158i.md) gives the log integral per site at most the ordinary comparison pressure plus $\alpha M^{-4}\log\Pr_M(E^{(K)})$. It applies since $l_j\ge K$ and every mark is interior. The original and comparison ordinary pressures differ by $O(J/M^4)$ by (1) at the previous stage's sixteen $M,2M$ corners and AX (4)–(5). The common term is $b_\beta+\kappa/\beta$. Thus
$$
       p_E\le \exp(CJ/(\alpha K^4))\,\Pr_M(E^{(K)})^{1/K^4}
            \le \exp(C'J-c_i\beta^{1-3d/4}/16).
$$
Zero probabilities are interpreted by continuity. This comparison needs neither a free-field probability for the patches nor independence.

Take the polynomial union over the lifted grid of PG §2. Boundary patches can be restricted from full ones. Its gluing argument with local error $\beta^{-d/5}$ gives unscaled fourth norm on the whole lift at most
$$
           \operatorname{poly}(J)\lceil N/r\rceil^3\beta^{-d/5}
                                      =o(\beta^{-d/8}).
$$
The overlap oscillation estimate, tree commutators and averaging there are deterministic. PG §3 returns to the periodic chart, paying at most further log factors in both $X/\lambda$ and $T/\lambda$. The strict power margin remains. Thus the upper chart covers everything except probability $\le e^{-c'\beta^{1-3d/4}}$. Section 3 now proves (1), and (5) resets both cutoffs to $L_*$ for (6). This finishes the induction. In particular (6) is an ordinary probability estimate and cannot simply be conditioned on an arbitrarily rare event.

## 5. Pressure differences and heat

Take $M=\lfloor\beta^{1/2-e}\rfloor$ for $0<e<\min(1/12,\delta/5)$. At the sixteen corners of AX §4, (1) gives $p=b_\beta+\kappa/\beta+O(J/M^4)$, using a smaller fixed power margin. Apply AX (4) in all four directions to get (2), also with this error at every finite choice of lengths at least $M$.

In the notation of [145 (1)](sources145.md), [BR158i](ratios158i.md), AX §1 and [BW159i](buffer159i.md), the following estimates hold.

* With $\beta\ge s^{2+\epsilon}$ the relative Perron heat formula WS (2) holds for every fixed log power range of $t/s$ there. In particular the count WS (3) and both fixed-aspect subtractions BR (1),(3) follow with this coupling hypothesis. Also BW (4) holds in this range with its stated aspect and buffer conditions.
* With $\beta\ge B^{2+\epsilon}$, $B,s/B\to\infty$, without any upper restriction on $s$,
$$
                     \log A\sim\frac{\pi^2}{15}(s/B)^3 .             \tag{7}
$$
* For all the lengths of 145 at sufficiently large $\beta$, with the half buffer $w=B/2$, put $E_\delta=s^3\beta^{-3/2+\delta}$. Then
$$
 \begin{aligned}
  0\le\log A&\le C_\delta(1+(s/B)^3+E_\delta),\\
  0\le\log G&\le C_\delta(1+E_\delta),\\
  -\log H\le-\log M_{\rm common}
           &\le C_\delta(J+(s/B)^3+E_\delta).                       \tag{8}
 \end{aligned}
$$
Here $M_{\rm common}$ is the integrated common mass of BW, $H$ its affinity.

For the first assertion the two long lengths in WS §2 are covered by (1) with a smaller margin. The correction shifts the bracket for $\log\lambda_0$ by precisely $\kappa s^3/\beta$, so it cancels from the normalized heat. The count uses only that heat at fixed positive rescaled times. Equal total volumes cancel the correction in BR. Apply BW (1) for its fixed-aspect assertion. For (7) put $M_0=\lceil BJ^3\rceil$. At $s<M_0$ apply the first assertion with a smaller margin and BR (2). At $s\ge M_0$ the eight spatial corners of AX §4 and the sixteen full corners now all have the same extra $\kappa/\beta$ per site. It cancels in AX (6). Thus $g_s(B)=6s^3 I(B)+O(s^3J/M_0^3)$ and both longer heats are at most $C s^3J/M_0^3$ in log by monotonicity. Use $B^3 I(B)\to\pi^2/90$.

For (8) use the first $M$ of this section. For $s\ge M$, $g_s(M)\le Cs^3J/M^3$ by the same sixteen corners. Thus at $w\ge M$ use $\log A\le g_s(B)$ and BW (1). For $s/2\ge M$ use $\log G\le4g_s(s/2)$ by AX §4. Below that shape threshold apply BR (3) or its finite determinant subtraction for bounded lengths. At $w<M$ and $s\ge M_0$ use AX (6) at $B,w$ and $I(t)\le Ct^{-3}$, with (1) valid since $2M_0\le4MJ^3+2$. At $s<M_0$ use WS (2) as just proved for $w,B,n,v$ in BW's notation. The common $\tfrac32 J+\log J$ cancels from $\log A$ and the frequency sums cost $O(1+(s/B)^3)$ by the sine bound. This proves (8).

In the mesh-first time test $s=mL$, $B/m\to C\log L$ for fixed large $L$, if $\beta\ge m^{2+\epsilon}$ eventually at each such $L$, use BR (1) at each fixed aspect first. Then let $L$ grow, keeping either possible limiting floor. The leading growth is $(\pi^2/15)(L/(C\log L))^3$, violating the time upper of 145 (2). This excludes a sufficient test on that family. At logarithmic running in $m$ the last term of (8) still diverges at fixed $L$. Neither a positive physical edge nor its negation at that running follows.
