# TH46. Neutral pressure from a shorter side at the same period

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, theta46. Exploratory argument on the branch inputs below. The upper estimate is conditional on an auxiliary neutral heat, still unknown at the stationary crossing. No empirical, phase, arithmetic or continuum premise. Same-family work, without independent or formal certification.

## 1. Comparison

Use the supplied four-dimensional isotropic pure Wilson SU(2) action $\beta\sum_p(1-\operatorname{Re}U_p)$, half trace, probability Haar. Take infinite time first for each ordinary stationary law. On the physical slice over the even spatial rectangle $B$ write $\lambda_B$ for the ordinary unnormalized Perron value, $R_B=T_B/\lambda_B$, and
$$
 H_e(j;B)=\operatorname{Tr}\Pi_e R_B^j,\qquad
 M_j(B)=\sum_e H_e(j;B),\qquad h_j(v)=\log H_0(j;v^3).
$$
Use [LC43 §1](liftcheck43.md) and [TH44 §1](theta44.md). The common heat $M^+_j(B)$ sums all 64 flux integrals on $(j,B)$ with coefficient $1/8$, divided by $\lambda_B^j$. It has nonnegative eigenvalue weights with integer multiplicity including **one designated** ordinary vacuum. Keep $\beta$ fixed across all periods.

Fix $0<\epsilon<1$, let $\beta,s\to\infty$, $8\mid s$, $s\le\beta^{2-\epsilon}$. There are $c,C>0$ depending only on $\epsilon$ such that for every even $s/4\le j\le s$,
$$
 h_j(s)\le \log M^+_j(s^3)\le
 C[h_j(s)+e^{-c\min(s,\beta)}].                                   \tag{1}
$$
In particular set $t=s/4$, $X=C_1[h_t(s)+e^{-c\min(s,\beta)}]$ with $C_1$ sufficiently large. On **every** even $n\ge s$ at this coupling,
$$
 \begin{aligned}
 h_t(n)&\le (n/s)^3 X,\\
 X\le1\quad&\Longrightarrow\quad
 r_n^t\le X,\qquad
 h_b(n)\le \max(1,n/b)^3 X^{b/t}\quad (b\ge t),
 \end{aligned}                                                    \tag{2}
$$
where $r_n$ is the ordinary neutral norm off its Perron vacuum and $b$ is integral. One can add $\log8$ on the right for the full log heat. No spatial divisibility beyond evenness of $n$.

The point in (1) is the period. Magnetic interpolation from the ordinary cube at $s/4$ and $s$ would lose its entire small power at $s/4$. We instead pay for seven charged directions on the **rotated** rectangle. The first estimate on their losses can be arbitrarily coarse provided it vanishes. We then square the unknown neutral excess using a second period.

## 2. Two winding inputs on a rectangle

For even spatial sides in $[s/4,s]$, uniformly over their choices, write $u=H_0(s;B)-1$. We use
$$
 H_e(s;B)\ge1-o(1)\quad(e\ne0),\qquad
 \frac{W_{0i}}{W}(2s;B)\le C_2[u^2+e^{-c\min(s,\beta)}(1+u)] .     \tag{3}
$$
Here the twist contains the time axis and any single spatial axis $i$. These estimates use [AT43 (2)](thin43.md), [FW43 §§4–6](fan43.md) and [AH45 (3)](stripcheck45.md) with bounded changes of aspect. We detail the changes because equality of two transverse periods and $r\le x$ were in the previous statements.

For each winding let $x,y,z$ denote respectively its length, detour period and averaging period. Use $L_\beta=\log(2\beta)$, $\gamma=\epsilon/8$, $w=\lfloor\min(s/64,\beta^{1-\gamma})\rfloor$, $K=x/w$. Partition $x/2$ into lengths $[w,2w]$ by assigning the remainder to the last block and reflect. Thus $KL_\beta^4/\beta=o(1)$ and the tested block lengths are at most a quarter of the shortest period. The [TH45 §2](theta45.md) use of AT43 (1) applies with an auxiliary even time $N\ge s$ uniformly in $N$. The short rectangle argument uses its two run lengths and the fit margin in the supporting spatial directions, with no equality required. A fixed sufficiently large normalization degree gives $o(1)$ first-norm error for the product against its unit version. The nonempty derivative price is at most $D_*=\exp(C_\epsilon K L_\beta/\beta)-1$. In the two-cut Fourier sum the centered frequencies are divided by $z,N$ respectively. Nonzero spatial frequency gives maximum at least $1/z$ and the fraction up to $v\ge1/z$ is at most $9v^2$. Therefore the squared error against the average over $z$ is $O(D_*(1+\log z))=o(1)$, and its one-step energy at most $D_* /(2z)$ by FW43 (7). Send $N\to\infty$ at fixed box.

For the three windings use detours $1\to2$, $2\to3$, $3\to2$ based at zero. The third stays inside the positive half of axis 2 and the last two lie in plane 1 at zero. FW43 (9) applies at the two reflection planes in each individual axis. With $f_i$ the unit readings, $\pi f_3^2\ge1/4$. Inserting the reflected copy of $f_3^2\le1$ across axis 2 gives $\pi(f_2^2 f_3^2)\ge(\pi f_3^2)^2/4$. Using $|f_2f_3|$ on plane 1 gives $\pi(f_1^2 f_2^2 f_3^2)\ge1/256$. Every subproduct of squares has this floor. Replacing by the polynomial spatial averages loses $o(1)$ by telescoping. Each product has energy $O(D_*/s)$ by the squared increment inequality. The seven choices are in the seven distinct characters. Powering the Rayleigh bounds proves the first part of (3).

For the second take $D=\lfloor y/(2w)\rfloor$, $a=1+\lfloor\log_2w\rfloor$ and $\rho=c'\min(s,\beta)$ with $c'>0$ sufficiently small. The $a$ overlapping starting heights per strip of AH45 fit in $y$. There are $zD$ disjoint strip and level supports and $aD$ signs for the increment test. We have $aD=o(\rho)$, $\rho\le zD$, $K/D=O(1)$ and
$$
                    \frac{\rho(2s)K}{\beta zD}\le C c'.
$$
In AH45 §2 the only transverse length in the exponential parameter and number of factors is now $z$. Indeed at a given strip and level, independent height draws on the two sides give mean overlap $O(K)$, while conditioning on both heights costs at most $O(K L_\beta)$ in the higher moment scale $O(K L_\beta+w)$. Each draw is shared across its own winding. The ordered derivative series converges since $L_\beta^2(K L_\beta+w)/\beta=o(1)$. With $h=\rho/(zD)$ the logarithmic charge through $2s$ is
$$
  O_\epsilon\big(s zD(\beta^{-12}+h^2 K/\beta)\big)+aD\log2 .
$$
It is at most $\rho/32$ for small $c'$ eventually. The probability floor at each height uses the first paragraph and FW43 (9) for one winding. The marked norm, neutral covariance and positive closure estimates of [WS45 §3](thcheck45.md) therefore give the right side of AH45 (3) with time $2s$. Use $H_0(2s;B)-1\le u^2$. These comparisons use the ordinary Perron normalization even for the twist.

## 3. Closing the rotation estimate

Put $\delta=H_0(j;s^3)-1$ and cut $(j,s,s,s)$ along any one of the three length-$s$ axes, so $B=(j,s,s)$ up to permutation. Ordinary log pressure per site decreases in each period by positivity of the transfer spectrum. Take its limit in the cut axis, with the shorter spatial side $j$ compared with $s$. Thus
$$
 \lambda_B^s\ge\lambda_{s^3}^{\,j},\qquad
 M_s(B)=W(j,s,s,s)/\lambda_B^s\le M_j(s^3)\le8(1+\delta).
$$
Consequently $0\le u\le8\delta+o(1)$ by the seven lower witnesses of (3). Write $\eta=e^{-c\min(s,\beta)}$. When $\delta$ is sufficiently small, $u\le1$, hence $M_{2s}(B)\le16$. Every nonidentity electric twist on $(2s;B)$ is bounded by any of its elementary incident twists by deletion. The exact electric Fourier difference for $e\ne0$ is the sum of the four surviving twist integrals with coefficients $1/4$ in units of $\lambda_B^{2s}$. Therefore
$$
 H_e(s;B)\ge H_e(2s;B)\ge 1-C_3(u^2+\eta).
$$
Subtract all seven lower bounds from $M_s(B)$. This gives
$$
 u\le8\delta+7 C_3(u^2+\eta).
$$
Choose the fixed small threshold on $\delta$ so the preliminary bound gives $7C_3u\le1/2$ eventually. Then $u\le16\delta+14 C_3\eta$. The preliminary $o(1)$ is gone. All eight $H_e(s;B)$ are between $1-C_3(u^2+\eta)$ and $1+u$ by positivity of the closure integrals. Fourier inversion now bounds every nonzero incident twist ratio of the original rectangle by $C_4(\delta+\eta)$, dividing by $M_s(B)\ge1$. Every pair of axes touches at least one length-$s$ axis, so the three possible cuts and deletion cover all nonempty fluxes. Return to the $j$ cut **before** taking the final normalization. The identity integral contributes $M_j(s^3)/8\le1+\delta$ to $M^+_j(s^3)$ and each other integral contributes at most $C_4(1+\delta)(\delta+\eta)$. This proves (1) for small $\delta$. Above the threshold use $\log M^+_j\le\log64+h_j(s)$ and enlarge the constant.

## 4. Passing to the original box

By [CS43 (8)](seed43.md), for $v\ge s$ even, $1/4\le\alpha\le1/2$, $\alpha v$ integral and $n\ge v$ even,
$$
 \log M^+_{\alpha v}(n^3)
 \le 8(n/v)^3\log M^+_{\alpha v}(v^3).                           \tag{4}
$$
The same secant proof works on this whole range. At infinite time the initial pressure drop plus the one-side secant numerator is $\log M^+_{\alpha v}(v^3)/(\alpha v^4)$. Each of the three spatial extensions multiplies it by at most $1+(1-v/n)/(\alpha^{-1}-1)\le2$. Bound the shortened pressure by its value before extension. Thus (4) needs no upper restriction on $n/v$.

Write $Y_v=M^+_{v/4}(v^3)-1$ for dyadic multiples $v$ of $s$. When $Y_v\le1/128$, (4) on side $2v$ gives excess at $v/4$ at most $128Y_v$. Squaring the entire remainder after removing one vacuum gives $Y_{2v}\le(128Y_v)^2$. Thus for $C_1$ large in (2), $X\le1$ gives $128^2Y_v\le X^{v/s}$ by induction, starting from (1). For the norm choose the largest dyadic multiple $v\le n$, apply (4) at $v/4$, and obtain $r_n^{v/4}\le128Y_v$. For any $b\ge t$ choose the largest dyadic multiple $v\le\min(n,4b)$. Then $v/4\le b$. If $b\le v/2$, power at $v^3$ by $4b/v$ first and apply (4) at $b$. This gives $h_b(n)\le8(n/v)^3Y_v^{4b/v}\le(n/b)^3X^{b/t}$. If $b>v/2$ we necessarily have $n<2v$. Power at $v^3$ by two, apply (4) at $v/2$ on side $n$, convert the log bound $64Y_v^2$ to excess at most $128Y_v^2$, and power the remainder by $2b/v$. Thus $h_b(n)\le[128Y_v^2]^{2b/v}\le X^{b/t}$. The first bound in (2) for any $X$ follows directly from (4).

In particular at $a=1/m$, $L=n/m\to\infty$, choose $t/m\to\infty$, $t\le b$ with $b/m\sim C_*\log L$. A bound $X\le e^{-E t/m}$ with fixed $E>0$ gives a neutral physical edge at least $E$ on the cutoff complements and neutral log heat at most $L^{3-C_*E+o(1)}$. This suffices for [GA30.5](activation30.md) when $C_*E>2$. It is enough that $h_t(s)\le e^{-(E+o(1))t/m}$ with $s=o(m\beta)$, using every slightly smaller rate. No such upper has been established at the crossing.

## 5. Necessary heat at the stationary calibration

Use [MC35 §4](matching35.md) at the actual coupling, $m\to\infty$ dyadic, $n/m^2\to\infty$, $q_m\ge q>0$ and all the support and averaging hypotheses of [VH45 §§1,3](visible45.md). Set
$$
 A=\max_{z\ge0}\left(\frac{\sin z-z\cos z}{z^2}\right)^2,\qquad
 M=A^2\kappa_3\kappa_2^2,\qquad f(x)=x^4(1-x)^2,
$$
with value zero at $z=0$ and $\kappa_j$ as in VH45. The expression before squaring equals $\tfrac12\int_{-1}^1 v\sin(zv)\,dv$. The maximum exists by continuity and decay, and $A<(1+1/\pi)/6$ by strict Cauchy at every $z>0$ as in VH45. Each vector in MC35 is parallel to its argument with squared norm at most $A$, so the unsmoothed bilinear mark has modulus at most $A$.

First omit just the temporal translations in the average. Applying VH45 (9)–(10) to this mark after translating back by $2m$ gives the spatially filtered prediction $g_0$ with $\|g_0\|^2\le M$. For the prescribed fixed translation width $\sigma\in(0,1/4)$ set $J=\lfloor\sigma m\rfloor$ and
$$
 B_m(x)=(J+1)^{-1}\sum_{i=0}^J x^{i/m},\qquad
 B(x)=\int_0^1 x^{\sigma u}\,du .
$$
Use $x^0=1$ also at zero. By the stationary Markov property $g=B_m(R_n^m)g_0$ is exactly the averaged prediction. Hence $q_m=\langle g_0,(f B_m^2)(R_n^m)g_0\rangle$. The functions $fB_m^2$ converge uniformly to $fB^2$ on $[0,1]$ by ordinary Riemann convergence away from zero and the factor $x^4$ near zero.

Let $\xi$ be the smallest $x\in[0,1]$ with $M f(x)B(x)^2=q$. Such a point exists by compactness and the calibration. For **each** $0<z<\xi$,
$$
 \|1_{\{R_n^m\ge z\}}g\|^2\ \ge\
 \frac{q-M\max_{[0,z]}f B_m^2}{f(2/3)}\ \ge c_z>0
$$
eventually, since the omitted part of the calibration is at most the subtracted term. In particular $z=z_0$ given by $M f(z_0)=q$, $0<z_0<2/3$, is admissible since $B<1$ on $(0,1)$ and $f$ is maximized at $2/3$. Applying VH45 (3) at $E=|\log z|$ gives VH45 (1) with $z$ in place of $\zeta$. Taking fixed $z\uparrow\xi$ **after** the exponent comparison, [GA30.5](activation30.md) on the original box requires
$$
                         C_*|\log\xi|\ge3-\delta_{\rm GA}.         \tag{5}
$$
Here $\xi>z_0>\zeta$ of VH45. No positive lower mass precisely at $\xi$ is needed. This is a lower constraint at the crossing and gives no upper estimate there.

For $s\le n$ in §1 let $T=t/m=s/(4m)$. For any such fixed $z$, if additionally $s\le c_*(z,\epsilon)m\beta$ with $c_*$ sufficiently small, then
$$
 h_t(s)\ \ge\ c'_z\max\left\{
 z^T,\ \min\left(\frac{T^3}{L^2},\frac{T^3 z^T}{(1+T)^2}\right)
 \right\}.                                                         \tag{6}
$$
Indeed $g$ is centered and neutral, so $r_n^m\ge z$. Thus $X\ge z^T$ by (2), also immediate for $X>1$. The first line of (2) and VH45 (1) as just improved give the second term up to constants. The error $\eta=o(z^T)$ since $|\log z|T=o(s)$ and $|\log z|T\le c\beta/2$ for small $c_*$. This absorbs the error in both conclusions. For $T\gg1$ and $L^2 z^T\le (1+T)^2$, (6) retains a factor of order $T$ over the one-mode bound. The heat in (6) is auxiliary. The pressure and critical-time test (5) use the original side.

## 6. Costs, controls and reading

The closure sum in (3) is on a common period. The eight sector traces are neither independent measurements nor freely normalized shares. For a positive measurement of the true neutral heat, draw a $t$-circle on $s^3$ with the eight positive electric closures mixed with their actual partition weights. Its opposite-slice density is proportional to $K(x,y)^2$ for $K=T_{s^3}^{t/2}\Pi_0$ **after randomizing one endpoint by an independent uniform flat flip**. Indeed the initial density is proportional to $T^{t/2}(x,y)K(x,y)$ and $K$ is orbit invariant. With two independent pairs read $2uv/(u^2+v^2)$ for $u=K(x,y)K(x',y')$, $v=K(x,y')K(x',y)$, taking zero at a zero denominator. Swapping the second endpoints gives mean $p=H_0(2t)/H_0(t)^2$ as in [LC43 §3](liftcheck43.md), hence $h_t(s)\le-\log p\le2h_t(s)$. The deficit read lies in $[0,1]$. For deficit mean $\ge p_0>0$, $\lceil1/(\nu\alpha^2 p_0)\rceil$ independent pairs of circles suffice by Chebyshev for relative tolerance $\alpha$ and failure probability $\nu$. This can be exponential in $T$. Conditioning on the same endpoints twice does not produce the swap law. Independent replicas multiply $p$ and add log heats. No sampling or exact marginalization algorithm of low cost is assumed.

A fixed massive oscillator has exponentially small excess at large physical time. A massless Bose field with zero mode omitted has order $(L/\log L)^3$ active modes at logarithmic time and violates GA30. Even one oscillator of energy $2\pi/(as)$ contributes a fixed positive excess at $s/4$. A hidden neutral bit of energy $L^{-2}$, or a static one, cancels out of every elementary twist ratio while adding almost $\log2$ to short log heat. It violates the exponential auxiliary premise if also present there. These controls do not realize the Wilson geometry. [Finite diagnostics](theta46.py) test Fourier inversion, projection and independent swaps, the powers in (2), the spherical average and controls. They cannot establish a Wilson expectation.

The [November outline by Levent Alpöge with Claude](https://alpo.ge/remark.pdf), p. 1, p. 3 n. 4 and p. 4 items 8–10, 12, 14–16 describes multiplicity from iterated theta lifts, separate loss and divisibility estimates, a Bessel period common to different characters, and additional averaging. Here the common flux integral is retained under rotation. Repeated powers act on the whole positive remainder, whereas it is the shared total over the seven complementary directions that absorbs their errors in §3. There is no arithmetic divisibility estimate in this argument.

Separately I consulted the [December Alpöge–Anonymous–Claude distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html), lines 0–4, and [Andrew Sutherland's project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html), lines 1–23. Proof excerpts below refer to the [unofficial mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P), without an archive comparison, Lean replay or independent verification. See also [the earlier reading](reading-alpoge.md). M29208.lean lines 18–39, 50–55 defines the nonnegative bounded-total shares, finite exceptions to saturation, the displaced and exact tests and the Frobenius example. M98999 lines 12–17, 46–81 and 82–129 first bounds a single share, splits at the cutoff, retains a common displaced term and pays separately for the tail and relative displacement, assuming the displaced test and $0<\delta\le1/2$. Following its invocation of w075831 into M17011 lines 11–38, 40–86, the positive-part cubic difference costs at most three times the exponential-argument difference before its factor four. With $1\le x\le x'$ and $0\le g(v)\le\log(4)e^v$, the remaining integral costs at most $12\log(4)(x'-x)/x$. M94366 lines 10–45 separately cancels a common term before bounding square rounding. The relevant distinction here is between the unchanged ordinary normalization under powering and the one-sided Perron comparison required when rotating. No arithmetic theorem is used. The OpenAI project is a separate line.

Alongside the [round digest](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round46.md), targeted default-branch searches for twist with marginal, winding with neutral heat, and center vortex with reflection positivity returned no matching code. Open PR results included #10172 and #10139 for the middle query. A literature search for SU(2) vortex free energy lower bounds and transfer comparisons returned [E. T. Tomboulis's decimation proposal](https://arxiv.org/abs/0707.2179) and [Takuya Kanazawa's comparison](https://arxiv.org/abs/0805.2742). Screening only, no claim imported.

I did not obtain a conflicting marginal twist lower bound. A direct next test at $t/m\sim C_*\log L$ in range with $\log L=o(\beta)$ is $1-p\le L^{-2-\nu}$ for some fixed $\nu>0$ on $s=4t$ at the **original** coupling. By (2) this would suffice for GA30 and a uniform neutral gap. More generally one exponential rate at an earlier growing $t/m$ as in §4 suffices at later logarithmic times. None of these upper premises, total matching, exclusion of additional invariant mass outside the matched neutral space or continuum existence is proved here.
