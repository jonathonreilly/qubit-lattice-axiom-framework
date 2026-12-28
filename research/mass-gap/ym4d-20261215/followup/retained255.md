# RW255. Retaining only the directions on spatial walls

28 December 2026 UTC. Same-lineage working argument. Inputs are the fixed-surface cubical Wilson integral in [BG107 §§2–3](bulk107.md), including its small-curvature gauge and taper, and the unpinned face moment [ST227 (2)](tilt227.md). For the last passage use [GH250 (3)](gauge250.md) and [CW251 §§3–5](crit251.md). No lower bound on either sign mass, pin probability, Perron overlap or physical heat.

## 1. The two wall tests

Use ordinary isotropic pure SU(2) in four dimensions, probability Haar, $H_p=\beta|1-U_p|^2/2$, $\beta\ge2$, periodic spatial side $s\in8\mathbb N$. Start with one tube of spatial section $[0,2h]^3$ and time length
$$
 D=4hn,\qquad h,n\in\mathbb N,\quad D\ge\beta .
$$
The wall consists of tangential spatial edges on its sides throughout the interval and all time links based on their vertices. Fix the wall $w$. The private spatial links have at least one strictly interior endpoint. Include every temporal link at a strictly interior site among the private variables. Write $H_w(a,b)$ for the positive Wilson integral between private spatial end rows $a,b$, integrating all other private variables. It is convenient to include every face of the closed tube. Separate end or wall factors may be removed in a cross ratio. Let $S$ be the sum of $H_p$ on the closed tube and $S_\parallel$ its sum on lateral tangential faces, including tangential spatial faces at both ends. Call $w$ good if
$$
  \min_{\text{all private variables}} S\le A D h^3,\qquad
  S_\parallel\le A D h^2 .                                      \tag{1}
$$
The first minimum allows the private ends to vary. It exists by compactness. Fix $A$ sufficiently large once. On every good wall, simultaneously for arbitrary prescribed $a,a',b,b'$,
$$
 \left|\log\frac{H_w(a,b)H_w(a',b')}{H_w(a,b')H_w(a',b)}\right|
       \le C\exp[-c n e^{-C h^4}],\qquad n e^{-C h^4}\ge C.       \tag{2}
$$
The constants can depend on $A$. The corresponding proof in [SW214 §2](sewn214.md) paid a sixth power in its exponent, or a fifth power using [WS208b](wider208b.md) and a second wall condition. Here the extra test in (1) reads the entire lateral surface. The key is to integrate actual four-cubes, averaging the **time locations** of their caps only after proving a fixed-location exchange identity.

## 2. Arbitrary private pins and one integrated window

For each pair of private ends, the normalized conditional Wilson bridge satisfies
$$
                   E_{w,a,b} e^{S/2}\le e^{C_A D h^3}.           \tag{3}
$$
Indeed replace the ends in a witness for (1) by the prescribed ones. Only $O(h^3)$ faces change at cost at most $2\beta$ each. Gauge the strictly interior spacetime vertices to the bottom along the downward time forest. This preserves the pins and gives product Haar on the remaining $k=O(Dh^3)$ free links by conditioning on the forest variables first. The integral with action $S/2$ is at most $(C\beta^{-3/2})^k$. As in BG107 §3, use for each intermediate private spatial edge its incoming time square, in increasing time. Use for each remaining top temporal link the square toward the preceding site in spatial direction one, in increasing first coordinate. These distinct faces each introduce one fresh Haar variable. For the integral with $S$, restrict to chord caps of radius $\beta^{-1/2}$ about the modified witness in this gauge. Each squared chord of a face costs at most twice its old square plus $C/\beta$. The denominator is at least $(c\beta^{-3/2})^k\exp(-C_A D h^3)$, proving (3).

A separate comparison uses a time window of length $2h$, hence an exact four-cube of radius $h$. Write $Y$ for its scaled tangential surface action, **both caps included**. For the integral $G$ with the entire surface fixed, counting just nonsurface faces in the integrand, BG107 (4) and the two integral bounds following its (5) give
$$
 (c\beta^{-3/2})^{k_*}e^{-C(h^4+hY)}
        \le G\le(C\beta^{-3/2})^{k_*},\qquad k_*\le C h^4 .       \tag{4}
$$
In particular the free dimension $k_*$ is identical for all four pairings of two incoming and two outgoing private caps. Each paired boundary is feasible because both paths agree on the whole lateral wall, including the cap rims. The sum of the two surface costs is unchanged by the pairing. Thus the absolute log ratio of the straight and crossed products of integrals is at most $C(h^4+hY_*)$, where $Y_*$ is the sum of both copies' cap costs plus twice the lateral cost of the window. This remains true with arbitrary separate factors on either cap.

## 3. Average the cuts after comparing the two orders

Take the pair of raw path weights with initial order $(a,a')$ and either terminal assignment of $(b,b')$ with counting measure, then normalize once. Call the resulting law $M$ and its terminal order $\varsigma=\pm1$. Thus $E_M\varsigma=(Q-Q')/(Q+Q')$ for the two products in (2). Coincident endpoints give zero directly.

Divide time into $n$ intervals of length $4h$. In each interval $j=0,\ldots,n-1$ take one window
$$
         [4hj+u_j,\,4hj+u_j+2h],\qquad u_j\in\{0,\ldots,2h-1\}.
$$
For **each fixed vector** of offsets, integrate the private interiors between consecutive cuts, including in the unused gaps. Include the original two ends among the cuts and merge duplicate cuts. Given the unordered pair of private spatial rows at each cut, a reference order gives signs $\sigma_i$ indicating the actual order. Choose the prescribed reference at the first cut and $(b,b')$ at the last. The product of the two kernels on one segment takes two values $p_i,q_i>0$ according as $\sigma_i\sigma_{i+1}=\pm1$. A simultaneous reversal at its two ends exchanges the two factors. The separate cap weights are order independent. Interior ties have probability zero. Starting with fixed order and leaving the terminal order free makes the increments independent, of means $(p_i-q_i)/(p_i+q_i)$. This follows by the bijection from the signs after the first to their successive products. Consequently
$$
 |E_M\varsigma|
    \le E_M\prod_{j=0}^{n-1}
                \tanh\!\big(C(h^4+hY_{*,j}(u_j))\big).             \tag{5}
$$
The omitted gaps cost at most one. For the windows use (4) and $|(p-q)/(p+q)|=\tanh(|\log(p/q)|/2)$. Each $Y_{*,j}$ uses only wall and cut data, so the right side is an expectation on the **same original full pair law** $M$ for every fixed offset vector.

Now average (5) with independent uniform offsets. By (3), applied separately under either assignment, except with $M$-probability at most $e^{-c D h^3}$ the total action of both paths is at most $C_A D h^3$. On this event at least $n/2$ intervals have both paths' summed closed-interval action at most $C'_A h^4$ and lateral cost at most $C'_A h^3$. Indeed the intervals count each face at most twice and (1) controls the second sum. In each such interval the two cap times run through distinct rows as its offset varies. The mean cap cost is therefore at most $C'_A h^4/(2h)$, and the lateral cost is already bounded. At least half the offsets have $Y_{*,j}\le C''_A h^3$. Since $1-\tanh x\ge e^{-2x}$ for $x\ge0$, independence of the auxiliary offsets bounds the averaged product there by $\exp(-c n e^{-Ch^4})$. Add the exceptional probability and use $|\log(Q/Q')|=2\operatorname{atanh}|E_M\varsigma|$ to obtain (2). Choosing offsets from the paths **before** the sign calculation would require a different conditional law.

## 4. A deterministic exterior predictor in stationary second norm

On an infinite stationary cylinder use $P$ for the stationary Markov conjugate of the true Perron-normalized transfer, with temporal links integrated and both spatial half weights. The unit and scalar product below are in the second norm of the stationary row marginal. Tile by closed spatial cubes of side $2h$ when $2h\mid s$, $s\ge8h$. Without divisibility take all full cubes in the coordinate partition, retaining the leftover strips in full. Use any translate. Denote the retained spatial links by $J$, consisting of wall links and all nonprivate remainder links. Thus $|J|/(3s^3)\le C(1/h+h/s)$. Distinct private cubes share no face containing a private link of each. Let $W$ be all retained spatial links and the temporal links at all nonprivate sites in the interval $[0,D]$.

Set
$$
 \delta=C s^3\exp[-c n e^{-C h^4}],\qquad b_*=C s^3 e^{-c D h^2}.
$$
For $\delta\le1$ and (2)'s size conditions, every real gauge-invariant unit $f$ on a row, $d_f=\langle f,(I-P)f\rangle$, satisfies
$$
             E\operatorname{Var}(f(X_0)\mid W)
                     \le C(Dd_f+\delta+b_*).                      \tag{6}
$$
On walls good in every cell, (2) sums to at most $\delta$ in absolute log cross ratio on the entire private end pair. Indeed the conditional end density has one Perron factor at each end and the product of the private kernels, since the wall values are fixed. Separate factors cancel. Integrate the two cross-ratio inequalities against the other endpoint pair. The joint density given $W$ is within factors $e^{\pm\delta}$ of the product of its two conditional marginals.

The bad event $B$ has marked transfer norm at most $b_*$ on invariant units. For the first failure in (1), the actual action exceeds the threshold on a list of $O(D h^3)$ faces. For the second, the count is $O(D h^2)$. Mark by the exponential of one eighth the listed sum between the two true Perron ends. In trace powers of the marked operator times its adjoint every face occurs at most twice, including the end planes. Take powers making the period divisible by eight. [ST227 (2)](tilt227.md) applied on that circle and trace roots at fixed cutoff give an exponential in the list size for this norm, as the unmarked normalized trace has root tending to one. Use exponential Markov, positive kernels and the union over cells. A large fixed $A$ suffices.

Write $f_t=f(X_t)$. At either end, for example the first, $v=E[1_B f_0^2]$ satisfies
$$
       v\le E[1_B|f_0 f_D|]+\sqrt v\sqrt{E|f_0-f_D|^2}
         \le b_*+\sqrt{2Dd_f v}.
$$
Thus both end squares on $B$ cost $O(b_*+Dd_f)$. This step avoids a mark under a rare one-ended square. On $B^c$ use the conditional density comparison above and Cauchy. On $B$ use the two square estimates, also for the product of conditional means by Jensen. It follows that
$$
 E[E(f_0\mid W)E(f_D\mid W)]\ge E f_0 f_D-C(\delta+b_*+Dd_f)
                              \ge 1-C'(\delta+b_*+Dd_f).
$$
Cauchy and $\|E(f_D\mid W)\|_2\le1$ prove (6). In temporal gauge the retained spatial history alone suffices. Make the gauge change along time starting at zero. The retained links are transformed using only the retained time columns. All time links in the original coordinates are now independent Haar, independent of the transformed spatial trajectory, by invariance of the two Perron ends and change of variables row by row. This leaves $f_0$ unchanged.

## 5. A margin for the retained directions

Take $m\to\infty$, $\beta\asymp\log m$, $s/m\to\infty$, $s\le m^{b_0}$ for fixed $b_0$. Write $N=3s^3$. Choose $h\le c_0\beta^{1/4}$, $n=\lceil A_1 e^{C h^4}\log m\rceil$ using (2)'s larger constant $C$. First choose $A_1$ large then $c_0$ small. Thus $D\ge\beta$, $\delta+b_*\le m^{-2}$, $D\le m^{1/4}$. For fixed $h$ the window is $O_h(\log m)$. Take $K$ fixed as in GH250 with $\varepsilon=o(m^{-1})$, $\theta=6/(K-2)<1$. Choose $p=O(\log m)$ so $N\theta^{2p}=o(1)$ and put $R=D+p$. Use the GH250 posterior independently on the true rows given the actual trajectory.

Write $q_2$ for the largest spectral value on the gauge-invariant space perpendicular to the Perron line. For $q=q_2\ge1-m^{-1/2}$ let $u_\pm$ be the separate unit nodal parts of a real centered eigenfunction. There are compact, time-reversal and time-constant spatial gauge invariant sets $B_\pm$ of the **retained** directions $U_{J,-R:R}$ with
$$
 E[u_\pm(X_0)^2\,1_{B_\pm^c}]\le m^{-c},\qquad
 \inf_{U\in B_+,\,V\in B_-}
        \sum_{i\in J}\sum_{t=-R}^R|U_{ti}-V_{ti}|^2\ge c .           \tag{7}
$$
The constants are uniform in the sign probabilities. Indeed $P^j u_\pm\ge q^j u_\pm$ by positivity. Use (6) on each and enlarge the retained spatial record to $Y=X_{J,-D:D}$. Predict each unit by its conditional mean at $Y$ and choose the larger prediction. On error the squared true part is bounded by twice the sum of both squared errors, as the parts are disjoint. The wrong mass under each squared tilt is $O(m^{-1/4})$. Invariant versions follow by group and reversal averaging the two conditional means before comparison.

At fixed full directions and the exterior rows $y$ at $\pm(R+1)$, let $\Gamma(U,y)$ be the capped conditional of $Y$. It is a product of the retained open link chains, restricted to $[-D,D]$, and depends only on retained directions and the corresponding exterior entries. From [DM254 §3](margin254.md), with the same chord metric,
$$
 D_{\rm KL}(\Gamma(U,y)\Vert\Gamma(V,y'))+
 D_{\rm KL}(\Gamma(V,y')\Vert\Gamma(U,y))
 \le C_K\beta\left(\sum_{i\in J,t}|U_{ti}-V_{ti}|^2
                                    + |J|\theta^{2p}\right).       \tag{8}
$$
Here is the extension from one row. On a single chain set $\Delta_t=|U_t-V_t|$. For functions of one retained site $t$ with chord Lipschitz constant one, the expectation difference is bounded by
$$
 C_K\left(\sum_{j=-R}^R\theta^{|j-t|}\Delta_j+
          \theta^{R+t}+\theta^{R-t}\right)=C_K b_t .
$$
Use the full-chain update resolvent of DM254 (8). In the marginal log density ratio on $[-D,D]$ the time bonds cancel. The direct terms at each site have Lipschitz constants $K\beta\Delta_t$. There are also two log messages at $t=\pm D$. Differentiate each difference along a chord of that endpoint with both arms evaluated at the same value. The resulting gradient is $\beta$ times the difference of adjacent means on its exterior arm. The half-chain resolvent with that value pinned gives a Lipschitz bound $C_K\beta b_t$ there as well. Hence the sum of the two entropies, the difference of expectations of this additive log ratio, costs at most $C_K\beta\sum_{-D}^D b_t^2$. Cauchy with summable weights gives $\sum b_t^2\le C_K(\sum_{-R}^R\Delta_j^2+\theta^{2p})$. Sum over the independent retained links. No factor $D$ multiplies the end error.

Shift the squared sign weight to row $-R-1$ at first-norm cost $O(\sqrt{R(1-q)})=O(m^{-1/8})$. This leaves the conditional given full directions and both outside rows unchanged. Its law of $Y$ is within factors $e^{\pm(2R+1)\varepsilon}$ of $\Gamma$ by GH250 (3), as in DM254 §4. Thus under that shifted sign law the expected wrong probability under $\Gamma$ is $O(m^{-1/8})$. Take $B_\pm$ to consist of retained directions admitting some outside ends with this wrong probability at most $m^{-1/16}$. Compactness follows by continuity in variation of the finite conditional densities and compactness of the endpoint space. Markov and shifting back give the asserted exceptional bound. For opposite witnesses, data processing on the same two answers gives an entropy at least $(1-m^{-1/16})(\log m)/16-\log2$. Now (8) and $N\theta^{2p}=o(1)$ imply (7).

Bin each retained direction at chord diameter $c_1/\sqrt{(2R+1)|J|}$ using identical grids at opposite times. For $c_1$ sufficiently small a product cell cannot meet both sets. Test the reversal-invariant union of cells meeting $B_+$. For even $b\sim m$ and even $k/s^3\to\infty$ let $H^{\rm wall}_k$ be the optimized smaller root in [CW251](crit251.md), over all reversal-invariant tests on these binned directions. Keep the full GH250 direction law, its spatial prior and its interaction range $R_*=O(\log m)$ chosen so $bN\beta\theta^{R_*}=o(1)$. Test radius $R$ can exceed interaction range $R_*$. Then
$$
            q_2^b-o(1)\le H^{\rm wall}_k
                     \le (1+q_2^b)/2+o(1).                         \tag{9}
$$
For the upper use the separated legs $b/2-R$ in CW251 §3. The capped circle and true normalized comparisons there use the interaction range only for the log error, with $R=o(b)$ enough to replace exponent $b-2R$ by $b$ at uniform $o(1)$ cost. For the lower, if $q_2<1-m^{-1/2}$ nothing is needed. Otherwise insert each correct test between the two true endpoint units at $\pm b/2$. The unrestricted central product of the corresponding part at $\pm R$ has expectation at least $q_2^{2R}$. Its discarded product is bounded by half the discarded squares, of expectation $O(m^{-c}+R(1-q_2))$ by (7) and squared displacement. The outer legs supply at least $q_2^{b-2R}$. The same posteriors and GH250 (3) lower bound both capped marked norms by $e^{-b\varepsilon}(q_2^b-o(1))$ with their own divisor, which only decreases. Taking even powers as in CW251 §4 costs $o(1)$ after roots by its §5 trace estimate and the interaction range choice. No change is made to the unobserved directions in the integral. At $h\asymp\beta^{1/4}$ only an $O(\beta^{-1/4})$ spatial fraction is read, over a longer time list than in DM254.

## 6. Repeated stationary redraw and physical heat

Use $2h\mid s$ here. For $D=4hn$ impose $D\ge C_2\beta h$ and $n e^{-C h^4}\ge C_2$. Define $V_g$ as in SW214 (1) at length $D$, with any chosen translated grid $g$ of mesh $2h$. Draw the wall in the true stationary law, then the two full end rows independently from their respective stationary conditionals on that wall. In row-stationary kernel units and for every word of $q\ge2$ factors $F_i\in\{P^D,V_{g_i},V_{g_i}^*\}$ with $8\mid qD$,
$$
 e^{-q\delta'}\operatorname{Tr}P^{qD}
 \le\operatorname{Tr}(F_1\cdots F_q)
 \le e^{q\delta'}\operatorname{Tr}P^{qD},\qquad
 \delta'=C s^3\exp[-c n e^{-C h^4}].                              \tag{10}
$$
Here $P$ has temporal gauge projection. For the proof retain the true endpoints of every passage. The ratio $\rho$ of the redraw triple density (including its wall) to the original one satisfies
$$
                  |\log\rho|\le\delta+C\beta h^3 B ,
$$
with $B$ the number of bad cells and $\delta$ as in §4. The log comparison here uses no smallness of $\delta$. Use (2) and the two-column integration in §4. For each bad cell exchange one terminal private cap at cost at most $C\beta h^3$ on its incident time faces. Separate cap factors again cancel. The same bound holds on the reversed interval. On an ordinary passage use $\rho=1$. In the trace all Perron factors telescope and spatial halves become full at the joins. Conditional path integration at these joined rows identifies the trace ratio with $E_{\rm circle}\prod_j \rho_j$ as in SW214 (5), using the original periodic Wilson law.

For any prescribed $l$ different cell-passage failures, some type in (1) occurs on at least $\lceil l/2\rceil$ of them. On that subset sum the corresponding face costs. For the first type the actual completion exceeds the threshold too. The multiplicity is bounded even when successive grids differ, as each face is on at most two passages and a bounded number of cells per passage. The union has size at most $C l D h^3$ or $C l D h^2$ respectively. Using ST227 (2) and a subset union bound, for $A$ large the joint failure has probability at most $e^{-c l D h^2}$. Expanding $\exp(C\beta h^3\sum_j B_j)$ over all subsets of failures therefore costs at most $(1+e^{C\beta h^3-cDh^2})^{qs^3}$. Increase $C_2$ to absorb this in $e^{q\delta'}$ together with the good-wall term. Use $E e^{-X}\ge1/E e^X$ on the same circle for the lower. No claim is made that the conditional law of an individual wall on a closed circle equals its stationary version.

For example choose $\beta\asymp\log m$, $h\asymp(c_3\log m)^{1/4}$ with $c_3$ sufficiently small, $q$ even of order $m^\alpha$, $0<\alpha<1$, and round $n$ so $qD\sim C_*m\log(s/m)$. For each fixed $J_0>0$ and all sufficiently large fixed $m$ (depending on $J_0$), $q\delta'=O_m((s/m)^{-J_0})$ as space tends to infinity. Indeed $n e^{-Ch^4}\gtrsim m^{(1-\alpha)/2}\log(s/m)/h$ for small enough $c_3$. Thus an upper of [GA30.5](activation30.md) size on these mixed log traces would transfer at this period. There is no such upper here. The fixed-$K$ posterior comparison in §5 uses the polynomial-side order instead.

## 7. What still carries the signal

Even complete private mixing allows a long-lived common variable. A finite comparison uses a fair sign with transition $r I+(1-r)\Pi_1$, $r=e^{-g/m}$, and any number of independent refreshed private signs at every row. Retain the first sign on every wall. Private cross ratios are one, and the two ends are independent given the walls, so every $V_g=P^D$. The retained central sign has smaller cyclic root $(1+r^b)/(2(1+r^{kb})^{1/k})$. It stays below one in the limit at $g=1$ and tends to one at $g=1/m$. To test log heat take independent copies on $0<|j|_\infty\le L=s/m$ with $g_j=2\pi|j|/L$ or $1+2\pi|j|/L$. At period $\sim C_*m\log L$, the first has log heat at least $c(L/\log L)^3$ by the modes with $|j|_\infty\le L/(12 C_*\log L)$. The second has at most $O(L^{3-C_*+o(1)})$. This is a different dynamics. These conclusions concern predictions and trace comparisons, leaving the actual joint Wilson law on the walls decisive. In particular local deletion does not prove any loss after waiting unless one proves the smaller-root upper uniformly below one. A matched total interacting limit, control of unselected vacua and general groups remain open.

The prior comparisons are [XS56 §3](swap56.md), [SC178i §§2–4](screen178i.md), [WA208](wall208.md), [SW214 §§2–4](sewn214.md) and [DM254 §§3–5](margin254.md). SC178i gives a faster averaged information estimate under its additional small-mesh inputs. The conclusion here needs all private endpoints on each good wall and a separate cost on bad walls. For scope compare Sourav Chatterjee, [Definition 2.3](https://arxiv.org/pdf/2006.16229#page=7), which concerns every boundary of every cube at fixed coupling. No such hypothesis is invoked. Targeted main searches “Wilson wall bridge”, “Wilson sparse grid” and “Wilson exchange cube” returned no files. Corresponding open PR titles concerned calibration, unlanded recovery, chirality, families and framework assembly. No mathematical estimate imported from those hits.

[WA56 §1](wallalt56.md) gives faster decay on its thermal tori under the additional requirement $\beta\ge C(2h)^4\log(2+2\beta h)$ and its length restriction, via a convexity correction. At $h\asymp c\beta^{1/4}$ the logarithm prevents that application. Equation (2) trades speed for a deterministic wall test through the endpoint scale, with no such curvature hypothesis.

A comparison with a rare retained state separates the order of tests. Replace the fair sign by transition $r I+(1-r)\Pi_{\pi_m}$, where $\pi_m(1)=m^{-2}$, $r=e^{-1/m^2}$. For the unit $f_m=(1_{\{1\}}-m^{-2})/\sqrt{m^{-2}(1-m^{-2})}$ the retention after any wait in the Rayleigh quotient over $b\sim m$ steps equals $r^b\to1$. Every uniformly bounded central reading of the bit has centered norm $O(1/m)$. On a product with an independent matched family, keeping only the latter family loses this direction altogether. The wall conclusion still sees the rare direction, since the normalized restricted roots for the two exact bit values are $[r^b+(1-r^b)\pi_m(i)]/(1+r^{kb})^{1/k}$. This illustrates why identifying a total continuum class and its unselected vacuum is a separate requirement.

A [finite path diagnostic](retained255.py) sums all two-copy orders with rational weights and compares to the uncut straight and crossed products. Choosing an offset after inspecting a private variable violates the same identity. The fair sign rates use direct floating evaluation. A rational example verifies both restricted powers and the normalized rare-state quotient at three waits. No numerical Wilson input is obtained.

**Decision.** The good-wall odds now cost a fourth power of the mesh in the inner exponential. Keep the time needed for that comparison in the test. Next attack the dependence between the retained observations on two translated grids, with the unobserved directions still integrated. A bound for each private box alone cannot deny the shared sign in §7. Check the full relative loss, including rare states, before using a matched sector as evidence about the vacuum. No independent or formal verification.
