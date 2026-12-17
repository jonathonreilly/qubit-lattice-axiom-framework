# TC46. Neutral pressure when the aspect ratio tends to zero

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, thcritic46. Same-family adversarial reading of [TH46](theta46.md), with an extension. Conditional working argument, no independent or formal standing. Use its supplied isotropic four-dimensional Wilson SU(2) action, probability Haar, half trace, ordinary physical Perron normalization, flat sectors including the vacuum in the neutral sector, and stationary time first. Hold the coupling fixed across all period changes.

## 1. Comparison for a short time circle

Write $L_\beta=\log(2\beta)$. Take $\beta,s\to\infty$, even $s$, fixed $0<\epsilon<1$ and **any even** $4\le j\le s$ satisfying
$$
 s\le\beta^{2-\epsilon},\qquad P=\beta j/s,\qquad P/L_\beta^4\longrightarrow\infty .
$$
With positive constants depending at most on $\epsilon$, for every sufficiently large member of the sequence,
$$
 h_j(s)\ \le\ \log M_j^+(s^3)\ \le\ C(h_j(s)+e^{-cP}).             \tag{1}
$$
This allows $j/s\to0$ and improves the exponential error to $e^{-c'\beta}$ for fixed positive aspect. For $j\le s/4$ put $X=C_1(h_j(s)+e^{-cP})$ with $C_1$ sufficiently large. On **every** even $n\ge s$,
$$
 \begin{split}
 h_j(n)&\le(n/s)^3 X,\\
 X\le1\quad&\Longrightarrow\quad
 r_n^j\le X,\qquad
 h_b(n)\le \max(1,nj/(sb))^3 X^{b/j}\qquad (b\ge j,\ b\text{ integral}).
 \end{split}                                                        \tag{2}
$$
For the first bound alone, at any positive coupling and $4\le j\le s/2$ without a winding hypothesis, one has
$$
 h_j(n)\le (n/s)^3\left(\frac{1-j/n}{1-j/s}\right)^3
                      (h_j(s)+\log8).                            \tag{3}
$$
The additive constant in (3) would spoil the small-excess iteration.

At the stationary crossing in TH46 §5 let $T=j/m$, $S=s/m$, $L=n/m$ and $0<z<\xi$ fixed. Under the above hypotheses with $j\le s/4$ and $s\le c_*(z,\epsilon)m\beta$ for sufficiently small $c_*$, the necessary lower bound is
$$
 h_j(s)\ge c_z\max\left\{z^T,\
      S^3\min\{L^{-2},z^T/(1+T)^2\}\right\}.                       \tag{4}
$$
Indeed $r_n^j\ge z^T$, and [VH45 (1)](visible45.md) with the improved overlap from TH46 applies at $j$ on side $n$. Use (2), also $X\ge z^T$ if $X>1$. We have $cP\ge2|\log z|T$ and $P\to\infty$, so the error is $o(z^T)$ uniformly and can be absorbed. This keeps the actual auxiliary volume factor even at times much shorter than its side. For example at $s$ of order $m^{2-\eta}$ with $0<\eta<1$, $j$ of order $m\log L$ and $\beta\gtrsim m$, the period restrictions hold for $0<\epsilon<\eta$ when $j\le s/4$ and the crossing has its stated polynomial upper bound on $\beta$. No retuning on $s^3$ enters.

In the other direction suppose $S=L^{\kappa+o(1)}$, $0\le\kappa\le1$, $T\to\infty$, $j\le b$ with $b$ even and $b/m\sim C_*\log L$, and $X\le e^{-ET}$ for fixed $E>0$. Then (2) gives
$$
 h_b(n)\le L^{3(1-\kappa)-C_* E+o(1)},\qquad -m\log r_n\ge E.
$$
Indeed $T/(b/m)$ contributes only a subpower in the volume factor. Thus $C_* E>2-3\kappa$ suffices for GA30.5, including the $\log8$ full-heat cost, and the neutral norm estimate holds after every wait. This premise concerns a larger auxiliary box when the aspect ratio tends to zero. Even without small excess, (3) alone suffices for GA30.5 if $j=b$ and $h_j(s)\le L^{d+o(1)}$ with $d\ge0$, $d+3(1-\kappa)<1$. This last implication has no neutral norm conclusion. The available calibration lower bound (4) limits which estimates can hold simultaneously.

## 2. The winding estimate with only one short spatial period

Cut $(j,s,s,s)$ along a long axis, ordering the spatial axes as $(s,j,s)$. Write $u=H_0(s;B)-1$, $B=(s,j,s)$. We prove TH46 (3) on this rectangle with error $e^{-cP}$. Use detours $1\to2$, $2\to3$, $3\to2$ for the reflected products. This order puts the short period on axis **2**, so the unused averaging axis has length $s$ for all three windings. The third winding stays in the positive half of 2, while the last two stay on plane 1. A bound averaging over a short axis in the long-winding energy would lose a factor $s/j$.

**Straight paths when $s\le\beta/L_\beta^2$.** For the preliminary charge witnesses, take each straight winding of length $x$ and average over one transverse direction of length $s$. The nonempty derivative price of an individual winding is at most $D=(1+4/\beta)^x-1=O(s/\beta)$ by [FK36 §1](fock36.md). The two-cut Fourier calculation of [FW43 §§4,6](fan43.md) with the other cut of length $N\ge s$ and then $N\to\infty$ costs $O(D(1+\log s))=o(1)$ in squared norm. This calculation also works for an average over a transverse length $j$ by using $1/j$ as the minimum nonzero spatial frequency fraction. For a single winding its average over **both** transverse directions differs from its based reading by $o(1)$ in second norm, by the triangle inequality and contraction of each commuting translation average. Use this latter average $F$ for the increment bound. For a long winding the other lengths are $s,j$, and for the short winding they are $s,s$. Thus by disjointness the variance parameter of FK36 (5) is
$$
 V=D/(\text{number of lines})\le C/(\beta j).
$$
The endpoint estimate in the proof of [CW36 §5](charge36.md) for an arc of length $b=s$ or $2s$ yields
$$
 \left\| R^b(X,dY)\mathbf1_{\{|F(Y)-F(X)|\ge1/8\}}\right\|
   \le4e^{-c/(bV)}\le4e^{-c'P}.
$$
Here $X,Y$ in the kernel denote slice variables. The disjoint straight windings are gauge invariant, so the ungauged kernel proof applies on the physical space. In brief the one-crossing exponential moment against each nonnegative unit vector bounds the numerical radius of $e^{-C\lambda^2 V} e^{-\lambda F}R e^{\lambda F}$ by one. Its powers have numerical radius at most two by the positive-real-part resolvent argument there. Both signs of $\lambda$ give the symmetric marked bound by optimization. This avoids an unjustified norm estimate from a quadratic form of a nonsymmetric operator.

**Spread paths when $s>\beta/L_\beta^2$.** Here $j/L_\beta^2\to\infty$. Use $\gamma=\epsilon/8$, $w=\lfloor\min(j/64,\beta^{1-\gamma})\rfloor$ and partition the positive half of each $x\in\{j,s\}$ into block lengths $[w,2w]$, reflecting the other half. Then
$$
 K=x/w\le C(s/j+s\beta^{-1+\gamma}),\qquad
 K L_\beta^4/\beta=o(1),\qquad
 \beta w/s^2\le\beta^{-\gamma}L_\beta^4=o(1).
$$
The short-rectangle input [AT43 (1)](thin43.md) applies exactly as in [CS43 §3](seed43.md). Each run length and height fits below a quarter of the shortest period and below $\beta$ eventually. Any of the three chosen spatial axes is even. The auxiliary even time $N\ge s$ is unrestricted above. Only polynomially many spatial rectangles on one slice are needed. Choose the fixed iteration depth $k$ with $(1-\gamma)(1/2+1/(2k+2))<1/2$. After summing over the logarithmically many runs in a path the chord error is $O(\beta^{-d})$ off an event of arbitrarily small inverse-power probability, for some $d>0$. Choose the fixed polynomial degree as in [TH45 §2](theta45.md) with $2pd>3$. The unit-to-polynomial winding error vanishes in first norm, and the nonempty derivative price is at most $D_*=\exp(C_\epsilon K L_\beta/\beta)-1$. The preceding two-cut estimate costs $O(D_*(1+\log s))=o(1)$ in squared norm, averaging along the long unused axis.

Use only $D_0=\lfloor j/(2w)\rfloor$ strips even if the detour period is $s$. Let $a=1+\lfloor\log_2 w\rfloor$, $\rho=c'P$. Then
$$
 \frac{aD_0}{P}\le C L_\beta\left(P^{-1}+s\beta^{-2+\gamma}\right)=o(1),
 \qquad
 \frac{P}{sD_0}\le C\beta w/s^2=o(1),\qquad
 \frac{\rho(2s)K}{\beta s D_0}\le C c'.
$$
These are the sign, tilt and total-cost conditions of [AH45 §2](stripcheck45.md). The strip placements fit in the first $j$ levels. The $sD_0$ strip and level supports are disjoint. The $a$ heights **inside** each support can share links. A fresh height per derivative class is held fixed along that class's entire winding. The mean intersection of two independent draws is $O(K)$ and its moment scale is $O(KL_\beta+w)$ by AH45 (4) and the conditional block calculation. Hence $L_\beta^2(KL_\beta+w)/\beta=o(1)$. With $h=\rho/(sD_0)$, the marked arc costs at most
$$
 \exp\{-\rho/16+aD_0\log2+
       C_\epsilon s^2D_0(\beta^{-12}+h^2K/\beta)\}\le e^{-\rho/32}
$$
for sufficiently small $c'$ eventually. The mark is the mean absolute increment over $aD_0$ entries reaching $1/16$. Every entry is a long-axis average. The first exponent price is paid once per arc for all sign choices, and the second once per crossing and disjoint support.

**Common conclusion.** For the preliminary products in either case use the single long-axis averages only. The reflection proof of FW43 (9) gives floors $1/4,1/64,1/256$ for the based unit third, last two and all three squared windings. For the final step take the square root of the last two squares as a test on the fixed plane. All subproducts inherit the last floor by pointwise boundedness. Telescoping replaces these by the polynomial or straight averages. Each one-step energy is $o(1/s)$ by FW43 (7) on a length-$s$ average. Squared increments of products cost at most three times the sum, so Rayleigh powering gives $H_e(s;B)\ge1-o(1)$ for all seven characters.

For the twist bound each single entry in the distance test has second moment at least $1/5$ eventually. Apply [WS45 §3](thcheck45.md) with the preceding marked bounds. In the straight case use its single-entry variant with thresholds $1/8,1/4$ on $|F|$. The small starting set costs $O(H_0(2s;B)-1+e^{-cP})$ by neutral covariance and projection with all eight nonnegative closures. Off that set the flip forces a marked half, which costs $O(e^{-cP} M_s(B))$ by the other half's trace norm. Thus
$$
 (W_{0i}/W)(2s;B)\le C\{u^2+e^{-cP}(1+u)\}
$$
using $H_0(2s;B)-1\le u^2$ and $M_s(B)\le8(1+u)$. No finite-temperature probability was replaced by a stationary one on an exponentially rare set.

## 3. Pressure and powers

I found no failing step in TH46 lines 7–81 given the cited transfer, path and moment inputs. The bounded-aspect proof there covers all its stated rectangles. Its inequality $2w\le s/32$ leaves room even for runs in a side of length $s/4$, the transverse mode count uses $N\ge s$, and $2s\le\beta^2$ eventually. Using $j/64$ above preserves the shortest-side fit as the ratio shrinks. The following spells out the normalization and the extra range of the secant.

For a positive transfer with nonnegative eigenvalues the logarithm of its sequence norm is decreasing in the exponent and convex in its reciprocal by Hölder. The per-site log pressure is this quantity divided by the spatial volume. Sending a length-$s$ axis to infinity, monotonicity in the side shortened to $j$ gives
$$
 \frac{\log\lambda_B}{js^2}\ge\frac{\log\lambda_{s^3}}{s^3},
 \qquad M_s(B)\le M_j(s^3)\le8(1+\delta),\qquad
 \delta=H_0(j;s^3)-1 .
$$
This comparison would reverse if one interchanged which period is shortened. The seven witnesses imply $u\le8\delta+o(1)$. Put $\eta=e^{-cP}$. At fixed sufficiently small $\delta$ we have $M_{2s}(B)\le16$. Deletion bounds each nonzero electric closure by one incident twist. The coefficient in $H_0-H_e$ is $1/4$ on exactly four closures and zero elsewhere by [LC43 (2)](liftcheck43.md). Thus $H_e(s;B)\ge H_e(2s;B)\ge1-C'(u^2+\eta)$. Subtraction from the total gives $u\le8\delta+7C'(u^2+\eta)$, hence $u\le16\delta+14C'\eta$ by the preliminary small branch. Inverting the eight characters after subtracting the common value one bounds every nonzero electric ratio at $s$ by $O(\delta+\eta)$, since $M_s(B)\ge1$. Each edge touches a long axis, so after permutation and deletion every nonempty flux ratio on $(j,s,s,s)$ has this bound. Changing the cut preserves ratios of partition integrals and changes the Perron normalization. Restore the $j$ cut, where the identity share in $M^+$ is $M_j(s^3)/8\le1+\delta$. With the other 63 shares this proves (1) for small $\delta$. In general deletion gives $M^+\le8M\le64H_0$, enough above the threshold. The lower bound follows from the ordinary neutral summand.

For any $v\le n$ even, $4\le k<v$ integral, define $g_k(v)=\log M^+_k(v^3)$. The pressure proof of CS43 (8) gives exactly
$$
 g_k(n)\le(n/v)^3\left(\frac{1-k/n}{1-k/v}\right)^3 g_k(v).
$$
Indeed all 64 closure integrals have weight $1/8$, so after any cut every magnetic row supplies one neutral projector with integer multiplicities. Deletion and inclusion of the ordinary row sandwich the common partition between $W/8$ and $8W$, giving precisely the ordinary Perron pressure at infinite time. Take that limit first. The initial difference between the one-short pressure and the infinite-time pressure is $g_k(v)/(kv^3)$. In extending another axis from $v$ to $n$ the pressure at its shortened value $k$ is at most the initial one-short pressure by monotonicity in the other axes. The inverse-period secant therefore multiplies the difference by at most $1+(1-v/n)/(v/k-1)$. Three extensions and monotonicity at the final short time give the claim. Odd $k$ is allowed here because transfer positivity follows from the crossing and repeated tangential signs in LC43 §1 even on odd transverse periods. The site reflections used in §2 required even periods. This proves the first part of (2). For (3) run precisely the same secant on the ordinary pressure. Here $h_k(n)\le\log M_k(n)$ and $\log M_k(v)\le h_k(v)+\log8$ suffice. This saves the extra magnetic factor eight whenever one can afford an additive error.

Put $\alpha=j/s\le1/4$, $Y_v=M^+_{\alpha v}(v^3)-1$ for $v/s$ dyadic powers of two. With $X\le1$ take $C_1$ large enough using (1) that $128^2Y_s\le X$. For $v\le n'<2v$ or $n'=2v$, extension at $\alpha v$ costs at most $64Y_v$ in log, hence $128Y_v$ in excess if $Y_v\le1/128$. At $2v$ double the time and square the remainder after deleting just one ordinary vacuum. Thus $128^2Y_v\le X^{v/s}$ by induction. With largest $v\le n$, $r_n^{\alpha v}\le128Y_v$, giving (2) for the norm. For the heat use largest $v\le\min(n,b/\alpha)$ and $p=b/(\alpha v)\ge1$. If $p\le2$, power first at $v$, then extend at $b\le v/2$. This costs at most
$$
 8(n/v)^3Y_v^p\le64(n\alpha/b)^3\,128^{-2p} X^{b/j}.
$$
If $p>2$, necessarily $n<2v$. Power first to $2\alpha v$, extend to $n$ at log cost at most $64Y_v^2$, then take power $p/2$ of the resulting excess at most $128Y_v^2$. Both give (2). No trace on changed spatial periods was raised to a power before restoring its own Perron normalization.

## 4. Calibration, controls and sources

TH46 lines 83–118 use a fixed positive translation width. The prediction of a time translate by $i$ is $R^i g_0$ on the same stationary slice, so the average multiplier really is $B_m(R^m)$. The bound on $g_0$ from VH45 (9)–(10) uses widths only in the three spatial axes, which omitting the time average leaves unchanged. Integrating the parallel component gives $(\sin z-z\cos z)/z^2$, with limit zero at zero. Its squared supremum is attained strictly below the Cauchy bound since $\sin(zv)$ cannot be proportional to $v$ on an interval at positive $z$. The factor $x^4$ makes the convergence of $fB_m^2$ uniform even at zero. A first crossing of the limiting multiplier exists by the norm and calibration. For each $z$ strictly before it the reserve is positive by compactness. This does not require monotonicity after the first crossing. Taking $z\uparrow\xi$ only after the exponent test justifies TH46 (5). For (6) note that $T\le L/4$, $t$ is even, and the $o(z^T)$ error can be absorbed in the maximum even when the smaller term alone could not absorb it. For (GA30.5) choose an even logarithmic period as stipulated there, or round upwards by one step using monotonicity.

For lines 122–132 the random flip turns the original density proportional to $T^{t/2}(x,y)K(x,y)$ into $K(x,y)^2$, with the original mixture weights proportional to the individual closure integrals. The independent swap has numerator $\int uv=\operatorname{Tr}\Pi_0 T^{2t}$ and denominator $(\operatorname{Tr}\Pi_0 T^t)^2$. The factors of $\lambda^{2t}$ cancel. The mean of the deficit is $1-p$, its variance at most $1-p$. Repeating an endpoint pair gives zero deficit. A neutral bit multiplies both twisted and ordinary traces by the same factor, leaving every ratio unchanged. With energy $L^{-2}$ it costs nearly $\log2$ at logarithmic physical time. A single mode at $2\pi/(as)$ costs $-\log(1-e^{-\pi/2})$ at $s/4$. These controls test different inferences, without asserting a Wilson realization.

Read TH46 at SHA-256 6f66e0ffd514ec21367f7478b528371b923269b298592eb0f56259dea84155f1 and reproduced its finite log. Inputs include [AH45](stripcheck45.md), [WS45](thcheck45.md), [TH45](theta45.md), [TH44](theta44.md), [MC35 §4](matching35.md), [GA30](activation30.md) and those above. Confirmed the copies of FK36, CW36, FW43, AT43, LC43, CS43 and [the prior handoff](sources45.md) against GitHub blobs at ad926229e4293bb7aefe485c945b394c352513da. Alongside [the round digest](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round46.md), default-branch code and open PR searches combining “pressure” and “electric twist” returned no matches. A literature search on SU(2) finite-volume electric and magnetic flux returned [T. G. Kovács and E. T. Tomboulis](https://arxiv.org/pdf/hep-lat/0002004), p. 2 on the flux transform. Screening only. I also read M98999 through line 129 and M17011 through line 86 in the [unofficial mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P). The displacement bound of TH46 line 128 has the factor 12 and denominator $x$ as stated, with the integral over $v>\log x$. No archive comparison, Lean replay, arithmetic or empirical input.

[Finite diagnostics](thcritic46.py) test the pressure factor, short-side placements, power margins and closure mixture. They do not establish an asymptotic Wilson estimate. The needed ordinary neutral upper at the crossing and any opposing marginal twist lower remain open.
