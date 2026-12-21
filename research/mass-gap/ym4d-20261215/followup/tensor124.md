# CW124. Paired Wilson windows after common conditioning

21 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same-family working proof, independent verification open. Use the supplied ordinary pure four-dimensional isotropic Wilson SU(2) law on the torus of even sides $s,s,s,L\ge4$, probability Haar and plaquette costs $\beta d_p^2/2$, $d_p=|1-U_p|$ in unit quaternions. Keep all temporal transports, both magnetic halves and the actual Perron division in the transfer representation. No empirical or framework premise. This estimate controls the cost of finding usable intervals. The information in deterministic walls remains open.

## 1. Finite simultaneous estimate

Let $n=s^3L$ and $Z(\beta)$ denote the integral of the unnormalized Wilson density. For $k$ specified faces in distinct unit four-cells (take the cells based at their positive initial corners),
$$
 \Pr(d_p>u\text{ for all }k)
 \le e^{-k D},\qquad
 D=\beta u^2/8-50\log(2+\beta).                                      \tag{1}
$$
This holds for $\beta\ge0$, $u>0$. Give each cell a mark that tests its specified face, or one. Adopt the frame reflected on each odd cell coordinate so a site reflection always carries a mark into the same local label. Divide each mark by the $n$th root of the expectation when applied at every cell. To cover zero denominators, add a positive constant to each original mark and take the limit after proving the product bound.

As in [TL114i §2](tilt114i.md), maximize the normalized expectation over assignments of this finite alphabet, minimizing neighboring disagreements among maximizers. Across opposite site planes the two halves are conditionally independent and reflected copies given links in the planes. Indeed no elementary face uses both open halves and links reverse by inversion when required. Cauchy implies both mirrored doubles are maximizers. Their mean disagreement count loses every disagreement across the cuts and preserves all others in the mean. Thus only constant assignments can minimize, proving the product bound. No dyadic time assumption is needed. For one label disseminated everywhere there are at least $n/4$ distinct bad faces since a face lies in four cells. The numerator is at most $\exp(-n\beta u^2/8)$. For a lower on $Z$ restrict all links to identity caps of geodesic radius $\delta=1/(4\sqrt{2+\beta})$. Their Haar masses exceed $c_0(2+\beta)^{-3/2}$, $c_0=1/(24\pi^3)$, by integrating $2\sin^2\theta/\pi$ and using $\sin\theta\ge2\theta/\pi$. The action is at most $3n$. This gives $n^{-1}\log(1/Z)\le50\log(2+\beta)$ and proves (1).

Take $R$ candidate time intervals $[t,t+T]$ for one spatial tube of side $b$, each padded to $[t-4,t+T+4]$ and disjoint after padding, for instance with starts $T+12$ apart without wrap overlap. Include all its wall faces. There are at most $M=6(b+1)^3(T+9)$ possible positive initial-vertex and orientation choices per padded interval. Draw two copies independently conditional on the **same** arbitrary record of the field, integrating the record with its true law. A bad interval in either copy means a chord exceeding $u$ somewhere on this list. Then
$$
 \boxed{\Pr(\text{at least }k\text{ intervals bad in the pair})
 \le {R\choose k}(2\sqrt M)^k e^{-kD/2}.}                              \tag{2}
$$
For any specified $a$ intervals a single marginal has probability at most $(M e^{-D})^a$ of failing all of them by (1) and a union bound. Assign each of $k$ failures to one of the two fields. Cauchy on the two joint indicators pays the geometric mean of their marginal probabilities, whether or not they use the same observed variables. Sum the assignments and subsets. Thus even conditional independence is unnecessary for this bound. The estimate is averaged over the common record. It survives a deterministic choice of different tubes for disjoint times.

For $T=\lceil C b^{3/2}\log(2+\beta)\rceil$, $u=c b^{-4}$ from [the clean bridge](bridge124.md), $b\ge4$, take $b^8\le c_*\beta/\log(2+\beta)$. For any $H>0$ and sufficiently small $c_*$ depending on $H,C,c$, (2) at $k=\lceil R/2\rceil$ is at most $(2+\beta)^{-HR}$. Indeed $M$ grows at most polynomially in $2+\beta$, $\binom Rk\le4^k$, and $\beta u^2\ge c^2\log(2+\beta)/c_*$. With $R\gtrsim\log m/\log(2+\beta)$ this pays any specified polynomial count in $m$ by choosing constants. For $b\le m^{1/2}$, $\beta\le m^B$, $R=\lceil C'\log m/\log(2+\beta)\rceil$ the tested band has length $O_{B,C,C'}(b^{3/2}\log m)=o(m)$.

## 2. The cost of an entire strip

A joint tilt avoids the logarithmic loss of testing the worst face. For $\beta\ge2$ and any set of $a$ distinct initial cells, put $J$ equal to the sum of $d_p^2$ on any subset of their positively based faces, each counted once. Then
$$
 \log E e^{\beta J/16}
 \le a\left[40+6\log(2+\beta)/s\right]=aD_0 .                         \tag{3}
$$
Disseminate one mark per cell with precisely its specified faces. The homogeneous product counts each face at most four times, once per incident cell. Its expectation is at most $Z(\beta/2)/Z(\beta)$. For the lower on $Z(\beta)$ in §1 first fix a spanning tree by successive Haar translations, restricting just the $3n+1$ remaining links. For the upper on $Z(\beta/2)$ keep only mixed squares along the first spatial axis with the last crossing omitted. Conditional on the axial links the transverse lines integrate successively from their last ends by Haar invariance, giving $3n(1-1/s)$ factors. Each is at most
$$
 \frac2\pi\int_0^\infty t^2 e^{-\beta t^2/\pi^2}\,dt
 \le 32(2+\beta)^{-3/2}
$$
using $1-\cos t\ge2t^2/\pi^2$ on $[0,\pi]$. Taking the log ratio per site bounds it by $3+3\log32+(3+1/n)\log(24\pi^3)+\frac32(3/s+1/n)\log(2+\beta)\le D_0$. This is a rectangular finite-volume form of the tree and axial estimates of TL114i.

Test each axial strip of $b$ mixed squares over one transverse edge by requiring the **sum** of chords to be at most $\eta$. Test individual base transverse faces at the same threshold. Failure on a specified strip or face forces a square sum exceeding $\eta^2/b$. Thus for the event of at least $k$ failed intervals in the pair, (2) holds with the same $M$ and
$$
                   D=\beta\eta^2/(16b)-bD_0 .                        \tag{4}
$$
Indeed the chosen witnesses in one marginal are in disjoint time ranges, and (3) uses at most $b$ cells per witness. There are at most $M$ tests per interval, counting each strip by its base. No conditioning is imposed on any plaquette inequality.

For [BR124](bridge124.md) alone take $\eta=\epsilon b^{-3}$. The deterministic estimates use the strip sum for the deviation of each transverse link below the top and for the defect of each true top transport between bases. Summing at most $b$ of these defects gives top-link deviations at most $b\eta$. The base-face tests and comparison with the actual field then suffice for all its reference tests when $\epsilon$ is small. Hence $b^8\le c_*\beta$ suffices on polynomial runs. Indeed $D_0$ is eventually bounded, and $\beta/b^7\ge c_*^{-7/8}\beta^{1/8}$, with the negative $bD_0$ absorbed by taking $c_*$ sufficiently small. This exceeds any fixed multiple of $\log(2+\beta)$ eventually. This improves the bound for the coordinate tests. Requiring every chord below $c b^{-4}$ would impose a stronger event.

## 3. Distributing the axial holonomy

A different choice of coordinates gives, for a window with **spatial** end rows held fixed, a stronger estimate. All intervening free temporal links are integrated, including the free links leaving the first end. Use the same tube and fixed walls. Under $b^6\le c_*\beta$, $\beta\le m^B$, $s=m^{12}$, one may use length $T=\lceil C b\log(2+\beta)\rceil$ and (4) with $\eta=\epsilon b^{-2}$. For the product-of-balls bridge defined below, with arbitrary allowed spatial end configurations $u,u',v,v'$ and $T\ge4$, we obtain
$$
 \left|\log\frac{G(u,v)G(u',v')}{G(u,v')G(u',v)}\right|
    \le C_1\beta r^2 b^5 e^{-cT/b},\qquad r=c_2 b^{-2}.              \tag{5}
$$
Here $c_2$ is sufficiently small. Let $G(u,v)$ be the unnormalized Wilson integral over all free interior spatial rows and intervening free temporal links restricted as below. Keep endpoint spatial actions outside $G$, with their own tests included in $G$. If the wall tests or either end test fail, set $G=0$. Estimate (5) applies when the wall and all four end tests pass.

Use the axial frame of [TW123 §2](tube123.md). Denote the axial coordinate by $x=0,\ldots,b$ and the other two spatial coordinates and time by $q$. For each transverse edge $q\to q'$ write $H_x$ for its value. The last axial links are $W(q)$, fixed on the lateral walls. Choose a field $B(q)$ from the **walls only**, agreeing with $W$ on those walls and satisfying
$$
 |B(q)H_b B(q')^{-1}-H_0|<2\eta
$$
on every transverse edge in this window. If impossible declare failure. Use the first admissible choice on a countable dense list for the free coordinates. This choice exists whenever the strip tests hold, because the true $W$ has discrepancy at most $\eta$ by summing the mixed squares in the strip. Also require all fixed side-wall $H_x$ below the top to be within chord $r$ of $H_0$, and the base transverse faces to have chord at most $r$. These wall tests hold under the strip and face tests by choosing $\epsilon$ small.

Write $W(q)=\exp(b z(q)) B(q)$, taking the principal logarithm and failing the test at its cut locus. Apply the gauge change $g_x(q)=\exp(-x z(q))$ at $0\le x<b$ and identity at $x=b$. Use the transformed transverse links below the top, again written $H_x$. All axial edges become $\exp z(q)$ except the last which is $\exp z(q) B(q)$. The gauge change is identity on the walls. Require $|z|\le r$ and the free transformed $H_x$ to belong to exponential balls of radius $r$ about $H_0$. These are the only variable restrictions. At fixed $z$ the change on the transverse links preserves product Haar. In the variables $\xi=\sqrt b\,z$ the Haar density from $W$ is a constant times $(\sin(\sqrt b|\xi|)/(\sqrt b|\xi|))^2$ per coordinate. Crucially, a spatial endpoint change involves only its own spatial row, with $B$ held fixed.

To see sufficiency, the two transport discrepancies give
$|W(q)B(q)^{-1}-H_0 W(q')B(q')^{-1}H_0^{-1}|\le3\eta$.
On the second spatial coordinate each path to a wall has length at most $b$. Hence $|b z|\le C b\eta$ by the chord bound and the log map near identity. Its equivariance and Lipschitz bound give $|bz(q)-\operatorname{Ad}_{H_0}bz(q')|\le C\eta$. Thus the gauge change moves the reference of every transverse link by at most $C\eta$. Before that change each below-top link was within $\eta$ of its reference by the strip sum. This proves the ball tests for $\epsilon$ sufficiently small compared with $c_2$.

For the Hessian, put $\widehat H_b=B(q)H_b B(q')^{-1}$ and $\widehat H_x=H_x$ below the top. Each mixed face now has holonomy
$$
 P_x=\exp z(q)\,\widehat H_{x+1}\exp(-z(q'))\,\widehat H_x^{-1}.
$$
All faces incident on a varying coordinate have chord $O(r)$ throughout the product, by the wall conditions. For a straight variation in the chosen charts write $v(q)$ for the left velocity of $\exp z(q)$, $h_x$ for that of $\widehat H_x$, so $h_0=h_b=0$. Set
$$
 E_*=\sum |h_x|^2+b\sum |v|^2,\qquad Q=\sum_p|\dot P_p|^2.
$$
The first quantity is comparable to the squared Euclidean variation in the chosen coordinates. For each transverse edge let $d=v(q)-\operatorname{Ad}_{H_0}v(q')$. In the exact left velocity
$$
 \dot P_x P_x^{-1}
 =v(q)+\operatorname{Ad}_{\exp z(q)}h_{x+1}
       -\operatorname{Ad}_{P_x\widehat H_x}v(q')
       -\operatorname{Ad}_{P_x}h_x
$$
replacing the right side by $d+h_{x+1}-h_x$ costs squared error at most $C r^2 E_*$ **summed over all mixed squares**. Terms with zero variation can be included. The cross term cancels on summing over $x$, giving exactly $b|d|^2+\sum_x|h_{x+1}-h_x|^2$ per transverse edge. Sum differences from a fixed endpoint along $x$ for $h$ and along the second spatial coordinate for $|v|$, using $\big||v(q)|-|v(q')|\big|\le |d|$ and $v=0$ at the side. Consequently
$$
 E_*\le C b^2(Q+r^2 E_*)\le C' b^2 Q
$$
after absorption. The action Hessian divided by $\beta$ differs from $Q$ by at most $Cr E_*$ by chart smoothness and bounded incidence **per axial copy**. The factor $b$ in $E_*$ accounts for all such copies. The radial negative log Haar term $-2\log(\sin t/t)$ has expansion $t^2/3+O(t^4)$ with analytic remainder at zero, so its Hessian is nonnegative and bounded by $Cb$ in the scaled charts. Thus the full interior Hessian lies between $c\beta/b^2$ and $C\beta$, with interactions of time range one and mixed endpoint blocks bounded by $C\beta$. Here $\beta\ge b$ suffices for the upper.

Apply [BR124 §3](bridge124.md) with layer weights $\exp(c' t/b)$, assigning temporal links to their start times. The two end scores have gradient support within one layer of their respective ends and gradient norm at most $C\beta r b^{3/2}$ since the spatial row diameter has order at most $r b^{3/2}$ in these charts. Indeed the symmetric change of the weighted Hessian has norm at most $C\beta(\cosh(c'/b)-1)$ by time bandwidth one, so small $c'$ permits absorption. The weighted covariance multiplier is $Cb^2 e^{-cT/b}/\beta$. Integration proves (5). Spatial ends alone separate the interior since the temporal links of the window are integrated, and all spatial end changes are rowwise bijections on the allowed sets. One can therefore use the paired-window exchange with these ends, leaving the preceding and following time links outside. Finally (4) is now $\epsilon^2\beta/(16b^5)-bD_0$, which dominates $\log(2+\beta)$ for $b^6\le c_*\beta$ by the same absorption as in §2. Thus $O(b\log m)$ total band thickness suffices for the same number of candidates on the polynomial sequence. This does not upper-bound the information transmitted along the observed walls.

## 4. What remains visible

For $4\le b\le m^{1/2}$ dividing $s$ and $b^6\le c_*\beta$, take the ordinary even period $L\sim C_*m\log S$, $S=s/m$, and two bands of deterministic walls $W_0,W_1$ of half-width $O_{a,B}(b\log m)$ about times $0,L/2$, respectively. Each may use its own translated grid. For $\beta\to\infty$ with the polynomial ceiling of §3, dyadic $m$ and fixed $C_*>0$, apply [WS124 §§1–3,5](walls124.md) with the spatial endpoints of (5). Then for each fixed $a>0$ with sufficient padding,
$$
 \log\operatorname{Tr}R^L\le I(X_0;X_{L/2})
 \le I(W_0;W_1)+2m^{-a}.                                              \tag{6}
$$
Indeed first keep $W_1$ and charge $I(X_0;X_{L/2}\mid W_1)$, then keep $W_0$ and charge $I(X_0;W_1\mid W_0)$. Each discarded term is at most $m^{-a}$ as the other argument is exterior. Here $R$ denotes the true normalized transfer. Thus a wall information upper strictly below $\log 2$ in limsup suffices for the heat price of [round 123](sources123-slow.md). Neither this upper nor a moving calibration is proved. In particular the whole band can still contain $O(s^3\log m)$ link values. Next try translating the second grid by $b/2$ in all three spatial coordinates and bounding the joint law after integrating the two sets of tube interiors. Parallel walls are then separated and transverse walls still intersect in projection. A separate bound on their shared signals is necessary.

The half exponent in (2) cannot generally be improved from marginal intersection bounds alone. For even $k$ let a field have all failures in the first half only, or all in the second half only, with probability $p^{k/2}$ each, otherwise none, $0<p<1/4$. Every $j$-fold marginal intersection is at most $p^j$. Reveal only whether there was any failure and resample independently twice given this bit. The pair covers the whole list with probability $p^{k/2}$. Conversely the walls could transmit a static fair sign with **zero** additional information through the interiors. No small count of adverse events rules this out.

The [finite diagnostic](tensor124.py) enumerates this first control and tests the distributed gauge formula, differentiated quaternion products and the telescoping square sum over rational quaternions, detecting omission of the replicated velocity. For the [GA30](activation30.md) comparison gases at physical period $\tau=4\log S$, the zero-deleted massless modes $0<|j|_\infty\le S/(12\tau)$ each contribute at least $-\log(1-e^{-1})$ to log heat. For unit mass, $\sqrt{1+|p|^2}\ge0.9+\sqrt{0.19/3}|p|_1$ by Cauchy, so summing the three geometric series and bounding $-\log(1-y)\le y/(1-y)$ gives vanishing log heat. A normalized reset level at energy $S^{-2}$ contributes $\log(1+\exp(-\tau/S^2))$ regardless of how small its positive stationary weight is. These examples discriminate the heat conclusion and carry no assumed Wilson representation.

## 5. Reading and scope

Compared [the saved reading](reading-openai.md), [RP123](tensor123.md), [TW123](tube123.md), TL114i and GA30. In addition to the Wilson derivations above, see Marek Biskup and Roman Kotecký [Theorem 2.4, (2.10)](https://www.math.ucla.edu/~biskup/PDFs/papers/forbidden-gap-final.pdf#page=6) on chessboard dissemination. Searches on main and open PRs for Wilson conditional chessboard walls, paired replica swap mixing and chessboard plaquette reflection returned no matches. This does not exclude prior work.

Targeted proof readings of OpenAI's manuscripts illuminate the choice of simultaneous costs. None of their arithmetic conclusions enters (1)–(6).

* [Euclidean geometry, Proposition 14.1 proof, §14.2](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026) keeps replica positions common while allowing the local widths to vary. The [two-cut counterexample, introduction](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L92-L118) explains why averaging log ranks across layouts need not price sums. We test one common window list, allowing different offending faces in each field.
* [Arithmetic tensor geometry, main.tex 2060–2098](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2060-L2098) averages the squared Gram by signed permutations before charging the binomial tail of corrections. [Adelic comparison, Lemma A.11 proof](https://github.com/openai/math/tree/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026) sweeps parity checks in order, removes cross terms by signs and then counts solutions. Arbitrary signs would change Wilson weights. Reflection doubles preserve the local labels here and the disjoint witnesses pay (3).
* [Simultaneous adelic comparison, §§13.1–13.2, Definition 13.1 and (13.1)](https://github.com/openai/math/tree/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026) treats the minimum of exponents available on each copy before projecting to common totals. The disjoint-half test above shows why an average count cannot control paired availability after conditioning.
* [Dedekind zeta, main.tex 5808–5830](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L5808-L5830) raises all relevant intercepts together and charges the envelope once to bound the sum of activations. In (3) one common tilt pays for a whole strip and the pressure ratio retains the tree and line counts before subtraction. The manuscript's [determinant example, lines 495–529](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L495-L529) also shows why simply taking powers does not improve the normalized cost.
