# A monotone sequence of Wilson couplings with uniform contraction

21 December 2026 UTC. Working mathematical argument, independent verification open. Use the **ordinary** isotropic four-dimensional pure SU(2) Wilson law, probability Haar, face cost $\beta(1-\operatorname{ReTr}U_p/2)$, both spatial halves, temporal integrations and physical vertex projection. No empirical running, phase assumption or framework axiom. The coupling selection here differs from [CQ111 (5)](calibrate111.md). The purpose of changing it is to make the physical contraction provable and then attack nontriviality. The distinction matters even on an isotropic reflection-positive nearest-neighbor law.

## 1. Ordered first crossings

Fix $0<\delta<10^{-6}$, using the motion constant of CQ111 for comparisons with that construction. Let $d=\delta/256$ and $q=\log(1/\delta)+2$. For each integer $j\ge64$ use the ordinary Wilson transfer on the periodic cube of side $2j$, divided by its **own** ordinary Perron value. Define
$$
 U_j(\beta)=\operatorname{Tr}R_{(2j)^3}^{j}-1,\qquad
 b_j=\inf\{\beta>0:U_j(\beta)\ge d\}.
$$
Charge every state, including nonneutral ones. On the winding input [DW136 (1)](critic136.md), all $b_j$ are finite and
$$
 \begin{split}
 &0<b_j<b_{j+1},\qquad U_j(b_j)=d,\qquad
 b_j=O\big(\sqrt j\,\log^{7/2}(2j)\big),\\
 &d/(4+72d)\ \le\ r_j(b_j)\ \le\ 3d,\qquad
            \log(b_{2j}/b_j)\ge \frac{d}{384(2j)^4}.                 \tag{1}
 \end{split}
$$
Here $r_j=BC/A-1$ is exactly [the two-orientation quantity](orientation141.md). No monotonicity of any heat in $\beta$ is posited.

In fact for **every** $\beta\in[0,b_j]$, and for each integer $t\ge j$ and cube of side $l\ge2j$,
$$
 \begin{split}
 U_t(\beta)&\le d\,e^{-q(t-j)/j},\\
 \|R_{l^3}-\Pi_\Omega\|&\le e^{-q/j},\\
 \log\operatorname{Tr}R_{l^3}^{t}
       &\le (l/t-1)^3 d\,e^{-q(t-j)/j}\qquad(l\ge2t).              \tag{2}
 \end{split}
$$
The middle statement uses the **whole ordinary** complement. At spacing $1/j$ the last estimate gives the heat condition of [GA30](activation30.md#limits-and-discrimination) at $t/j\sim C\log(l/j)$ for $l/j\to\infty$ and $C>3/q$. This implication is deliberately stronger than needed since the second estimate already controls the slowest state. For an even time take the next even integer.

**Proof.** At fixed $j$ the heat is continuous by continuity of the finite integrals and the kernel norm. It starts at zero at $\beta=0$. Whenever $U_j\le 2d$, use [CR141 §2](critic141.md) on the ordinary list, third row. Its proof before weakening the exponent gives
$$
 \log U_{s+1}\le(1+1/s)(\log U_s+3.14/s),\qquad
 -\log U_s/s\ge
 \{\log(1/(2d))-3.14(1+1/j)\}/j+3.14/s\quad(s\ge j).
$$
The bracket exceeds $q'=\log(1/\delta)+1$ since $\log128-3.14(1+1/64)>1$. With $d$ the bracket is at least $q$ since $\log256-3.14(1+1/64)>2$. The one-step inequality or its summed form gives
$$
 \log U_t\le (t/j)\log U_j+3.14\,t\sum_{s=j}^{t-1}s^{-2}
 \le \log U_j-\frac{t-j}{j}[\log(1/U_j)-3.14(1+1/j)] .
$$
Indeed $s^{-2}\le(1+1/j)/(s(s+1))$. For odd $l=2s+1$ the extra log excess before taking the $s$th root is at most $3.14/s$ by the same enlargement proof, absorbed by the $3.14/s$ in the lower rate above. The zero-coupling case is immediate. For $l\ge2t$ use [OC140 (4)](ordinary140.md) independently in each spatial direction at fixed time $t$. This proves (2) whenever $U_j\le d$. It proves the parallel bounds with $2d,q'$ whenever $U_j\le2d$.

If $b_j=\infty$ for some $j$, these estimates would hold at **every** finite coupling. Take $t\to\infty$ and $\beta=t$, so $2t=o(\beta^2/\log^7(2\beta))$. DW136 gives $\liminf(1+U_t)\ge8$, a contradiction. Thus each $b_j$ exists and is attained at equality. The same DW136 comparison at $(2j,b_j)$ excludes any subsequence on which $b_j/[\sqrt j\log^{7/2}(2j)]\to\infty$. Indeed $x^2/\log^7(2x)$ is eventually increasing and comparison with any fixed large multiple of $\sqrt j\log^{7/2}(2j)$ suffices. Since $U_{j+1}<d$ throughout the closed interval $[0,b_j]$, the next crossing is strictly later. At $b_j$, $r_j\le(1+U_j)^2-1$ by domination of either raw projected orientation by the ordinary partition. The high-singleton case of the orientation proof is impossible since $U_j=d<1/2$. Its low case gives $U_j\le29r_j$, sharpened by [CR142 (1)](critic142.md) to $U_j\le4r_j+24r_j^2\le(4+72d)r_j$.

Write $g_j=\log(1+U_j)$. By [TM138 (1)](tails138.md), $E\beta h_p\le2$ on every ordinary torus, by the derivative at zero of the exponential moment bound. Hence
$$
       |g_j(\beta')-g_j(\beta)|\le96j^4|\log(\beta'/\beta)|.        \tag{3}
$$
Indeed on the $j\times(2j)^3$ torus the raw log partition has derivative in $[-96j^4,0]$ in log coupling. The same increment bounds hold for $j$ times the log Perron value by taking long periods with the spatial box fixed. Both increments have the same sign. Now $U_{2j}(b_j)\le d e^{-q}<d/2$, and $\log(1+d)-\log(1+d/2)\ge d/4$. Apply (3) at $2j$ to finish (1).

## 2. The endpoint and the separation from the motion coupling

Let $b_\infty=\lim b_j$, allowing infinity. Let $\Gamma$ be the physical-orientation rate in lattice units of [RC141 (1)](rate141c.md). The component of $\{\beta:\Gamma(\beta)>0\}$ adjacent to product Haar, adjoining zero by convention, is **exactly** $[0,b_\infty)$. Indeed every smaller coupling passes at some $j$ by (2) and $r_j\le3d$. If $b_\infty<\infty$ and $\Gamma(b_\infty)>0$, there is a fixed $M\ge1024$ with $f_M(b_\infty)>8/M$, $f_M=M^{-1}\log(1+1/r_M)$. Continuity gives $f_M(b_j)>8/M$ for large $j$. Then [RC141 (2)](rate141c.md) gives $f_j(b_j)>1/M$, contradicting (1). This proves vanishing of that **rate** at a finite endpoint, without identifying it with a local spectral edge or ruling out reentry. By (1), at any finite endpoint $b_\infty-b_j\gtrsim j^{-4}$.

For dyadic $m\to\infty$ write $\beta_m^{\rm per}$ for the first finite CQ111 crossing, with spacing $1/m$ and ordinary side $s=m^{12}$. Use its motion $E D(F_m)\ge\delta/2$, $|F_m|\le1$, from [AP138](application138.md). Then for all sufficiently large $m$,
$$
    \boxed{\ \beta_m^{\rm per}>
             b_{4m}\exp\!\left\{\frac{d}{192(4m)^4}\right\}. \ }     \tag{4}
$$
This comparison needs no winding input if existence of the first crossings through $4m$ is instead deduced from the following contradiction at $\beta_m^{\rm per}$.

In fact $U_{4m}(\beta_m^{\rm per})>2d$ eventually. Otherwise on a subsequence use (2) with $2d,q'$ at $j=4m$. On the ordinary $s^4$ torus replace the time arc outside the contrast, of length $s-O(m)$, by the Perron projection. The trace norm error is at most $U_{s/2}\le2d\,e^{-q'(s/2-4m)/(4m)}$, by powering at fixed side $s$. Dividing by the full trace costs at most the same order. The marked insertion has norm at most two by domination. In the stationary cylinder the centered reflected vector has squared norm at most one. Its contrast is bounded by $e^{-q'}=\delta/e$ using the middle bound of (2) for the $4m$ delay and positivity of the subtracted return. This contradicts $\delta/2$. Continuity, the first crossing and (3) imply (4) since $\log(1+2d)-\log(1+d)\ge d/2$. There is **no** assertion that all subsequent $U_j$ increase with coupling.

## 3. A matched contraction and a falsifiable next step

Set $\beta=b_j$, spacing $1/j$. At each fixed cutoff (2) implies the pressure and stationary comparison of [OC140 §3](ordinary140.md) and [NF138 (1)](match138.md). For even side $N\ge2j$, the pressure correction in units of $N^4$ is at most $14U_{N/2}$. The ordinary periodic law and stationary cylinder on the open half-cell differ by at most $2U_{N/2}$ in total variation. Sending space to infinity first gives uniqueness among translation-invariant Gibbs laws at each coupling on these inputs. At $N=j^{12}$ for even $j$, all three agree on that cell up to $O(e^{-c j^{11}})$. The finite Gibbs boundary comparison of [AP138 §1](application138.md) on a fixed physical window multiplies that error by at most $e^{C b_j j^3}$, absorbed by (1). Thus the comparison holds also in relative density on every such window, with a possibly smaller $c$.

Use AP138 §2's common refinement of translated reflected pairings of all strictly buffered local gauge-invariant families with bounded raw second norm, including products that satisfy those requirements. Taking space first, then the common fixed-window limit, the three realizations agree on that completion. Its centered norm ratio is at most $e^{-qT}$ at every fixed physical increment $T>0$ after any prior wait by (2), so the vacuum is simple **there**. This applies even to a vector with arbitrarily small initial overlap. Neither nontriviality nor identification with interacting fields follows. In particular (4) bars substituting the known moving reading at the wrong coupling.

Here are two distinct ways to go further.

* On the **original** motion calibration show $\beta_m^{\rm per}\le b_{\lceil K m\rceil}$ on an infinite subsequence for some fixed $K>4$. This is a sufficient comparison. Then (2) gives all ordinary centered rates at least $q/K$ in the physical limit, and the motion and stationary comparison give a nonempty complement. Reentry or a slow charged sector may make this stronger test fail. A finite $b_\infty$ defeats this comparison since $\beta_m^{\rm per}\to\infty$ on the gate input. The projected test at the original crossing stays active independently.
* On the **new** calibration, find one unit-raw-norm gauge-invariant reading supported in a fixed physical box whose stationary centered reflected return at one fixed positive physical delay has positive lower limit along a subsequence. A positive return suffices because (2) bounds every later ratio. Retain actual bounded physical support and enough positive time buffer or translate half the delay into the buffer. The reading need not pass the gate. A finite $b_\infty$ would also demand a separate justification of the continuum identification.

## 4. Why saturation alone cannot supply the missing state

Take an isotropic auxiliary model of four independent Ising spins per site, one for each coordinate, each propagating only along its coordinate. On each line use transition probabilities $(1+xy\,a)/2$ for $x,y=\pm1$ with $a=e^{-1/\beta^2}$ at $\beta>0$, $a(0)=0$. Coordinate permutations permute the four species. This nearest-neighbor product is reflection positive since the crossing matrices are positive semidefinite and all transverse weights split across the two halves. In a transfer reading the three transverse species contribute only a rank-one factor after normalization. On a spatial cube of side $l$ the full normalized heat is $(1+a^t)^{l^3}$. Dummy twists act trivially, so $B=C$ and $1+r_j=(1+a^j)^{2(2j)^3}/(1+a^{2j})^{(2j)^3}$.

At its own ordinary first crossing $a^j=(1+d)^{1/(2j)^3}-1$. Thus $j/\beta^2=3\log j+O_d(1)$ and $r_j\to(1+d)^2-1>0$, but the centered norm after any positive physical wait tends to **zero**, even before limiting spatial supports. All bounded-raw-norm buffered vectors become constant. This is an exact isotropic failure of the inference from thermal saturation to local motion. A single charged or neutral level with $jE\to0$ fails the small full heat test irrespective of its overlap. The zero-deleted massless scalar fails by even one two-quantum weight $\ge e^{-2\pi}$ at this aspect. A single massive level with $jE=\log(1/d)$ saturates and retains a nonzero fixed-delay return, so the count alone decides neither outcome. These controls are not Wilson realizations.

The [finite checks](frontier142.py) test the constants, a telescoping loss, the two different thresholds and the isotropic control. The pressure and first-passage argument uses only the branch proofs linked above. Targeted main and open-PR searches for projected Wilson heat, neutral crossing and finite-size scaling included the October recovery PR #10172. Literature searches on finite-size thermal and mass-gap scaling returned numerical studies and finite-cutoff claims. No physical bound or empirical assumption was drawn from these. Keep the comparison (4) separate from any proposed asymptotic running. The ordinary first crossings provide a rigorous target for a local **lower** estimate, not evidence for its sign.
