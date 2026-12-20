# PX114i. A pointwise improvement for arbitrary pins and events

20 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof using [MF114i (3)–(7)](minimum114i.md) 197bbd738, [SG114i (1), §2](surface114i.md) 0b5064793 and the two-pair swap [SW58 (2)](swap58.md) 3de3ffc6e. Independent check open.

## 1. Claim

Take the finite Wilson SU(2) specification of SW58 between concentric integer radii $r<R$. Use inner events $A,B$ of positive Haar probability on **all** closed inner links. Prescribe the outer tangential surface links $u,v$, and write $P_u$ for the inner marginal. Exterior links beyond that surface have no further role. For the width $d=R-r\ge1$ and $\beta\ge2$,
$$
  \Gamma(r,R):=\sup_{u,v,A,B}
       \left|\log\frac{P_u(A)P_v(B)}{P_v(A)P_u(B)}\right|
     \le C R^3\left[\frac{\beta}{d^3}
                        +\beta^{17/80}(\log\beta)^{3/4}\right].       \tag{1}
$$
No exceptional pin or inverse event probability is allowed. In particular at fixed geometry with radii and clearance of order $m$ one can replace the cost $\beta+m^3\beta^{1/4}$ in SW58 (1),(4),(5) by
$$
                  W=\beta+m^3\beta^{17/80}(\log\beta)^{3/4}.         \tag{2}
$$
For example, by taking $B$ the whole space and averaging over the exterior in any Gibbs law, the inner conditional density relative to the true marginal lies between $e^{-CW}$ and $e^{CW}$ almost everywhere. Thus a raw unit reading has conditional mean of supremum at most $e^{CW/2}$. On a buffered box the conditioning surface can still be put entirely on the positive side as in SW58. Against every reflected test this is an exact representative. For an event of mass $a$ the joint probability with its reflection is at most $e^{CW}a^2$.

For stationary infinite laws, combining (2) with MF114i and the short-scale comparison gives at **all** $\beta\ge2$ for large $m$ and each fixed $p>1$,
$$
        \log\|dP/dQ\|_p\le C_p m^{80/21}\log^{20/21}(2m)             \tag{3}
$$
in the full cube versus remote exterior geometry of MF114i. Split at $\beta_* =m^{80/21}\log^{20/21}(2m)$. Below this use (2), since $\beta_*^{1/4}=(m\log(2m))^{20/21}$ and the second term at $\beta_*$ is $O(\beta_*)$. Above it use the decreasing $\beta^{-1/20}\log\beta$ in MF114i (1) while $m\ge\beta^{1/10}$, then the bounded cost there. The right side of (3) also suffices in the exponent in MF114i (2), by transfer interpolation. Equation (3) concerns a finite moment, not a supremum over arbitrary pins at all couplings.

## 2. Narrow strips

Here are the estimates for the recursion. Work at sufficiently large $\beta$, putting $b=\lfloor\beta^{1/20}\rfloor$, $J=\log\beta$, $\epsilon=J/b$. Use concentric annuli of width $16L$ at radii $s$ comparable to $R$, with $1\le L\le s/200$ integer. Keep the endpoint surface links fixed, omit pure endpoint faces, and use $M,K$ for minimum action and partition as in MF114i. For a pair of surface assignments on two copies let $K_1,K_2$ be the ordinary integrals and $\tilde K_1,\tilde K_2$ the ones after exchanging the inner assignments. Then
$$
        \log\frac{K_1 K_2}{\tilde K_1\tilde K_2}
         \le C\beta(M_1+M_2)+C R^3(\epsilon L+\beta/L^3).           \tag{4}
$$
Moreover for any $k$ such disjoint strips of this width under an ordinary stationary law,
$$
        \log E\exp(c_0\beta\textstyle\sum_i M_i)
                 \le C k R^3(\epsilon L+\beta/L^3).                \tag{5}
$$
The stationary reference can always be obtained by a subsequential limit of even periodic cubes at that fixed coupling. Compactness and the continuous finite conditional densities give the Gibbs rule. No stationarity of the **pinned** problem is assumed.

For $L\ge b^2$ the complete tiles in MF114i §3 leave at most $C b R^3$ unchosen cells per strip. Residual free links number at most $C R^3(L/b+b)\le C' R^3 L/b$. Thus the error in each side of MF114i (7) is $C R^3\epsilon L$. For (5) apply (5) of that note on one grid and its unchosen cell argument, with total volume $O(k R^3 L)$. At $L<b^2$ use $K\le1$ and the caps about a minimizing fill on all free links, giving $\log K\ge-2\beta M-C R^3 L J$. Use $M$ bounded by the sampled cell action and the cell chessboard upper at tilt $1/2$ for (5). The cost $LJ$ is at most $C\beta/L^3$ since $b^8 J\le C\beta$. These arguments give (5) with one absolute $c_0$.

It remains for (4) to compare crossed minima. Take ordinary minimizing fills. Choose $a$ between $s+3L$ and $s+8L$ such that the sum of the four surface actions at $a,a+4L$ is at most $C(M_1+M_2)/L$, by averaging disjoint levels with bounded multiplicity. Keep the portions nearer the ends in crossed order. For each intermediate pairing use the interpolation of SG114i §2 now over thickness $L$ on each side. For a surface with energy $Y$, the fourth-power term is bounded by $CY$ by SG114i (1). In the derivative term use $L^{-2}|1-U|^2\le |1-U|^4+L^{-4}$ linkwise in that gauge. The projections and their square fillings have multiplicity $O(L)$, so each collar costs $C(LY+R^3/L^3)$. Restore the boundary gauges. Hence the crossed minima sum is at most $C(M_1+M_2+R^3/L^3)$. Insert the integral bounds above. At large $L$ the pin-independent tile factors cancel exactly, proving (4).

## 3. Price the middle record before conditioning

Choose $d$ large and $L\le d/K_0$ where $K_0$ is a sufficiently large absolute constant to be fixed. Put $h=\lfloor d/4\rfloor$ and let $Y$ be the links between radii $r+h$ and $R-h$, including tangential boundary links. Set
$$
                        G=\Gamma(r,r+h)+\Gamma(R-h,R).
$$
For each of the pinned laws conditioned on its inner event, the density of $Y$ relative to the ordinary stationary marginal is bounded by $e^G$.

Indeed before conditioning on the event, compare the closed cube of radius $R-h$ under the given outer pin and under any other pin. The ratio is bounded by $e^{\Gamma(R-h,R)}$ by using the whole space for the second event and then averaging the other pin. Restrict to $Y$. Conditioning further on $A$ multiplies this law by $P_z(A)/P_u(A)$, where $z$ is the observed surface at $r+h$. The denominator is an average of $P_{z'}(A)$ under that same pinned law before conditioning. Thus the second factor is at most $e^{\Gamma(r,r+h)}$, by the Gibbs rule and the definition with the whole space again. The argument applies to all pins by finite positive densities. This pays for both imposed conditions without charging $\log(1/P_u(A))$.

Place $k\ge c d/L$ disjoint strips of §2 strictly in this middle region, for instance with starting radii spaced by $20L$. Taking $K_0$ large ensures $s\ge cR$, $L\le s/200$ and room for the indicated packing. For each strip separately use SW58 (2) on the independent laws conditioned on $(u,A)$ and $(v,B)$. Integrating the strip interiors and interchanging the two closed inside portions changes the event assignments while preserving their other weights. Therefore the expectation of $\tilde K_1\tilde K_2/(K_1 K_2)$ equals the reciprocal of the ratio in (1). Take logs and Jensen, then average the bounds (4). On each copy the minima are functions of $Y$ alone. By (5) and the density bound,
$$
       c_0\beta E_{\rm pinned,event}\sum_i M_i
                      \le G+C k R^3(\epsilon L+\beta/L^3).
$$
The **one common** density cost for all strips gives, also interchanging $A,B$,
$$
            \Gamma(r,R)\le C R^3(\epsilon L+\beta/L^3)
                                      + C(L/d)G .                  \tag{6}
$$
Constants here are independent of $K_0$ once it exceeds the fixed geometric threshold.

## 4. Close on smaller widths

Let $l=(\beta/\epsilon)^{1/4}$, $w=\epsilon l$. Use
$$
                   L=\left\lfloor\min(d/K_0,l)\right\rfloor .
$$
For $d\ge2K_0$ and large coupling this gives $\epsilon L+\beta/L^3\le C_{K_0}(w+\beta/d^3)$. Induct on integer width with proposed upper $C_* R^3(w+\beta/d^3)$. The two smaller widths are $h\ge d/5$ with outer radii at most $R$. Thus the last term of (6) is at most $C' C_* R^3(w+\beta/d^3)/K_0$. Choose $K_0$ first so $C'/K_0\le1/2$, then $C_*$ large enough for the first term and the bounded widths. For those, changing just the outer pins affects at most $C R^3$ face weights, giving $\Gamma\le C R^3\beta$ by comparing the integrands twice. This last bound covers the bounded coupling range as well after changing the constant since $w\asymp\beta^{17/80}J^{3/4}$ at large coupling. This proves (1).

This estimate still allows large likelihoods. For example a hidden persistent bit with inverse-polynomial probability would pass this divergent allowance, as in the test in SW58. Neither a uniform small-set return nor a physical large-period heat upper follows.
