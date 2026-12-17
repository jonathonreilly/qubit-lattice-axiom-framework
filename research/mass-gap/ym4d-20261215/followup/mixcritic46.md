# MX46. Local information from another cube at the same coupling

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, mixcritic46. Same-family exploratory work. No independent or formal verification. Use the supplied isotropic pure four-dimensional Wilson SU(2) measure, probability Haar, half trace, any finite positive coupling, without changing it between volumes. Take stationary time first on each even spatial side. No arithmetic or empirical premise.

## 1. Two finite estimates

Write $P_n$ for stationary time on side $n$, $Q_s$ for ordinary probability on the $s^4$ torus, $n\ge s\ge8$ even, $b=s/2$. Write $R_s$ for the physical stationary transfer on side $s$ at the ordinary Perron normalization $\lambda_s$, and
$$
 Z_t(s)=\operatorname{Tr}R_s^t,\qquad h_t(s)=\log\operatorname{Tr}\Pi_0 R_s^t,
 \qquad C_s=\log Z_b(s).
$$
These heats include the vacuum. Thus $\log Z_t\le h_t+\log 8$ by the nonnegative closure integrals in [LC43 §1](liftcheck43.md). For any record in the strict interior of an embedded four-box of side $b$,
$$
             D(P_n\Vert Q_s)_{\rm record}\le16 C_s .                \tag{1}
$$
Take two records in this same box in time slabs of widths $d_1,d_2$ with empty separation $u\ge1$. If $1\le j\le b$ and $2u\ge j$, then
$$
 I_{P_n}(\text{first};\text{second})
   \le32 C_s+2\log Z_j(s)+\log Z_{2u}(s)\le35\log Z_j(s).            \tag{2}
$$
In particular one can use $u=j/2$ for even $j$. The widths are arbitrary subject to the fit, which leaves the other gap at least $b$. One may take **all** local links in each record and independent private channels on the two records. No common random seed conveying extra information is included. For shared public choices apply the estimate conditionally at each fixed choice. These are bounds on the original stationary law, with a different spatial period on the right.

**Pressure.** Let $p_s$ be log partition per site on $s^4$, $p_*$ on $(b,s,s,s)$, and $p_\infty(n)=n^{-3}\log\lambda_n$. Coordinate pressure is increasing and convex in the reciprocal period by the positive transfer and sequence Hölder, also after a perpendicular period goes to infinity. This is the ordinary version of the secant in [TC46 §3](thcritic46.md). In particular $p_*-p_\infty(s)=2C_s/s^4$ and $p_*-p_s=(2 C_s-\log Z_s(s))/s^4$. Begin with time infinite at $s$. In extending each spatial coordinate to $n$, the pressure at its shortened value $b$ is at most $p_*$ by monotonicity in the other axes. The secant between $1/s$ and $1/b$ gives an increase of at most a factor $1+(1-s/n)\le2$ in the deficit from $p_*$. After three steps,
$$
 0\le p_s-p_\infty(n)\le p_*-p_\infty(n)\le 2(2-s/n)^3 C_s/s^4 .
$$
Put $q=\lfloor n/b\rfloor$.

**Packing with a remainder.** For a bounded strictly positive insertion $f$ in a $b^4$ cell, bounded away from zero, put one translate in each of $q^3 M$ disjoint cells on $(Mb,n,n,n)$, $M$ even. Work first with gauge-invariant insertions. In one spatial axis the unnormalized marked integral has the form
$$
            \operatorname{Tr} D^{n-qb} A_1\cdots A_q .
$$
Here $D$ is the ordinary unmarked transfer with the other periods as they stand. $A_i$ includes *all* insertions in that slab, using the two half weights. Hölder bounds this by $(\operatorname{Tr}D^s)^{(n-qb)/s}\prod_i\|A_i\|_{\rm HS}$. Explicitly, use operator norm for a zero remainder and Schatten exponent $s/(n-qb)$ for a positive remainder. With exponent 2 on the slabs the reciprocal sum is $n/s\ge1$. Multiply all finite exponents by $n/s$ for Hölder and then enlarge the norms to the stated ones by monotonicity. The time step uses $Mb/s$ instead. Each squared norm is the marked integral at period $s$ with that slab and its reflected copy. The unmarked term has the same volume as its marked companions. The exponents sum to $n/s$ and the marked exponent alone is $q/2$. Repeat on every resulting factor along the remaining spatial axes and along time, whose remainder is zero. No unmarked remainder becomes marked. The total exponent of final $s^4$ integrals is $n^3 Mb/s^4$, and the total marked exponent is $q^3 M/16$. Each marked integral contains 16 images of one insertion, so its ratio to the unmarked integral is at most $Q_s f^{16}$ by Hölder and the coordinate reflections. This step uses $q,M\ge2$ even when the spatial remainder is nonzero. The construction requires no periodicity of the insertion and no independence of cells.

On the original large torus Jensen bounds the log expectation of the product below by $q^3 M$ times the expectation of $\log f$. Divide, let $M\to\infty$, and multiply by 16. Thus
$$
 P_n(16\log f)-\log Q_s f^{16}
 \le (n/(qb))^3 s^4[p_s-p_\infty(n)] .
$$
The coefficient of $C_s$ is bounded by $2[(n/(qb))(2-s/n)]^3=2[2(n/b-1)/q]^3\le16$, including nonzero remainders. The entropy variational formula proves (1). For a raw test in that formula average the test over vertex gauges **before** exponentiation. Its expectation is unchanged and its exponential expectation can only decrease. The same action of the finite product of gauge groups on the record is available on both boxes. Independent auxiliary coins pass by data processing.

**Two blocks.** Use finite-valued observations first. Let $K_a,L_c$ be the nonnegative $R_s$-normalized slab kernels for outcomes $a,c$, summing to $R_s^{d_1},R_s^{d_2}$. For raw observations first average each channel over vertex gauges. Their vertex sets are disjoint, so both joint laws are unchanged, and the kernels act on the physical space. A zero-width record gives a multiplier. Write $v=s-d_1-d_2-u\ge j$, and use kernels relative to stationary probability $\pi_s$. Put $d(x)=\sqrt{R_s^j(x,x)}$, $\|d\|^2=Z_j(s)$. For $v\ge j$,
$$
  R_s^v(x,y)\le d(x)d(y)
$$
by spectral Cauchy and monotonicity of the diagonal. For odd $j$ as well, the diagonal is the sum of the nonnegative eigenvalue powers times squared eigenfunctions by the positive continuous kernel expansion on the compact slice. Set $w_a=K_a^*d$, $t_c=L_c d$, $w=\sum_a w_a$, $t=\sum_c t_c$. Then
$$
 Q_s(a,c)\le\langle w_a,R_s^u t_c\rangle/Z_s(s).
$$
Use product reference probabilities $\mu_a=\langle w_a,w\rangle/\|w\|^2$, $\nu_c=\langle t_c,t\rangle/\|t\|^2$, omitting null entries. This product is the image of independent densities $w^2/\|w\|^2,t^2/\|t\|^2$ through the channels $w_a/w,t_c/t$. The unnormalized upper bound above uses the same channels on the density $w(x)R_s^u(x,y)t(y)/Z_s(s)$. Hence by conditional Cauchy,
$$
 \sum_{a,c}\frac{Q_s(a,c)^2}{\mu_a\nu_c}
 \le \|w\|^2\|t\|^2 Z_{2u}(s)/Z_s(s)^2\le Z_j(s)^2 Z_{2u}(s).
$$
For any product reference $U$, $I_P\le D(P\Vert U)\le2D(P\Vert Q)+\log\int(dQ/dU)^2 dU$ by Jensen on the likelihood. This proves (2). Taking the supremum over finite partitions proves the raw statement. Paying $Z_u$ by cutting the short gap in two would give a different exponent.

## 2. Transfer at small neutral heat

Suppose $s\to\infty$, $C_s$ is bounded and $r^s\to0$, where $r$ is the norm of $R_s$ on its neutral vacuum complement. In particular these hypotheses hold if $h_j(s)\to0$ for any $1\le j\le s/4$, since $r^j\le e^{h_j(s)}-1$ and $Z_b(s)\le8 e^{h_j(s)}$. For gauge-invariant real $|F|\le1$ of time width $d=o(s)$ with spatial support strictly inside a side-$b$ box,
$$
                       P_n F-P_s F=o(1)                              \tag{3}
$$
uniformly in even $n\ge s$. This uses no estimate of charged winding lifetimes. In particular it works for arbitrarily large $\beta$ and also without assuming $\beta$ tends to infinity.

**Why charged states do not prevent this comparison.** Abbreviate $R=R_s$, $A=F-P_s F$, $K=K_A$ the slab insertion normalized relative to the stationary law. Thus $\|K\|\le2$, $g=K1$ is bounded by 2, centered and neutral. The flat sign restricted to the local box is a vertex gauge. There exist integers $p\ge1$, $p=o(s)$ with $r^p\to0$, for instance $p=\max(1,\lceil s/\sqrt{|\log(r^s)|}\rceil)$ eventually, taking 1 at zero.

Fix $0<c<1$. In a common orthonormal eigenbasis of the transfer and flat characters, consider a unit vector $\psi$ with eigenvalue $\ell$ satisfying $\ell^s\ge c$. Since $|\psi|$ is neutral and the kernel is nonnegative,
$$
  1-o(1)\le\ell^p\le\langle |\psi|,R^p|\psi|\rangle
       \le(\pi_s|\psi|)^2+r^p .
$$
Thus $\||\psi|-1\|_2=o(1)$ uniformly on this set. On a stationary path the mean square change of $\psi$ over $l$ steps is $2(1-\ell^l)$. Conditional Jensen therefore gives
$$
 \|K\psi-\psi g\|_2\le2\sqrt{2(1-\ell^d)},\qquad
 \|R^p(\psi g)-\psi R^p g\|_2\le2\sqrt{2(1-\ell^p)} .
$$
Both vanish. Also $\|\psi R^p g\|_2\le2\||\psi|-1\|_2+2r^p$. Hence $\|R^p K\psi\|_2=o(1)$.

Average $A$ over $\lfloor s/8\rfloor$ consecutive time shifts fitting in the half box. In the second moment under $Q_s$ the pairs whose starting times differ by less than $d+p$ have vanishing total fraction. For all others the numerator is $\operatorname{Tr}(K R^l K R^v)$, $l\ge p$, $v\ge 3s/4$ eventually. The part with $\ell^s\ge c$ is $o(1)$ since $\sum\ell^v\le Z_b(s)=O(1)$. The rest is bounded by $4 c^{1/4} Z_b(s)$ since $v-b\ge s/4$. The divisor is $Z_s(s)\ge1$. Send $c$ down to zero. The average tends to zero in $Q_s$ probability. By (1) and the binary inequality $P(B)\log(1/Q(B))\le D(P\Vert Q)+\log2$, the same is true in $P_n$. Boundedness and stationary time give (3). This proves convergence for individual bounded readings, uniformly over the stated supports by the same sequence argument. It gives no rate at fixed positive aspect for $d$.

## 3. A finite low-band test from the auxiliary cube

Let $S=as\to\infty$, $a\downarrow0$, $j=2u\le s/4$, $T=aj$, $H=1+\log Z_j(s)$, $B=1+C_s$, $Q_*=\max(1,S/(1+T))$. Take a real gauge-invariant $|F|\le1$ in $[0,h_0]\times[-h_0,h_0]^3$ with $ah_0$ bounded above and below by positive constants. On the **original** stationary law write $g$ for the time-zero prediction, $P_E=1_{[0,E]}(-a^{-1}\log R_n)$. Use $v=e_y\pm e_z$ with $x,y,z$ distinct spatial axes. For $k\ge1$ and even $l\ge10^4(h_0+k+1)$ with $l\le s/1000$, $r=\lfloor s/(100l)\rfloor$,
$$
 \|P_E(1-U_v^k)g\|^2\ \lesssim   k/l+B/r+H/r^2+
          \sqrt{e^{TE}H/(Q_*r^2)} .                                \tag{4}
$$
The implicit constant can depend on the support bounds. The last term has a square root because only two local strings were observed.

**Marginal cost.** Use [RR46 §2](rows46.md) with pitch $4l$, $r$ rows of $r$ sites, fixed strength $\rho=1/4$, mean $\rho G$, $G=(1-U_v^k)F/2$. Along $x$ put $q'\asymp Q_*$ planes in the strict half box with gaps at least $j$, allowing just one if needed. For instance use pitch $j+4h_0+4$, taking $\max(1,\lfloor s/(8(j+4h_0+4))\rfloor)$ planes. Every cyclic gap between multiple slabs on the $s$ torus is then sufficient. All $N=q'r^2$ observations fit, including the reflected string across a time gap $u$ since $2h_0+u<s/2-2$ eventually. Write $D_*$ for the marginal sign divergence to independent fair signs.

For a split into these planes the product domination in [TR42 (2)](tensor42.md) on $Q_s$ gives cost $q'\log Z_j(s)$ plus the transfer cost $16C_s$ in (1). Indeed the torus probability of a word is at most $Z_j(s)^{q'}/Z_s(s)$ times a product probability by the same $d(x)d(y)$ bound as above. Compare the $P_n$ word to that product, then minimize over products. A singleton costs zero.

In each unconditional plane use [RC46 §2](rowcritic46.md). For the prefixes of $i$ rows put $d_i=D(P_i\Vert Q_i)$ for the induced laws from $P_n,Q_s$. Then $d_i\le16 C_s$. With $U$ fair on one row and $f_i=dQ_i/d(Q_{i-1}\otimes U)$ the chain step is at most
$$
 d_i-d_{i-1}+d_i+\log\mathbb E_{Q_i} f_i .
$$
This follows by writing the step as $d_i-d_{i-1}+\mathbb E_{P_i}\log f_i$ and applying the entropy inequality. Conditional reflection and the diagonal displacement [RR46 (4)–(5)](rows46.md) **both under $Q_s$** bound the last log by $2C_s+Cr k/l$. Indeed the Walsh squared density is bounded in mean by the reflected row product with coefficients $\rho^2$, and the nonempty subsets cost $Z_b(s)^2/Z_s(s)$ once times $(C k/l)$ per site. The ratio is at least one. There is no reflection of the law conditioned on fixed earlier outcomes. Summing gives
$$
                 D_*/N\lesssim k/l+B/r+H/r^2 .
$$

**Two strings.** On $P_n$ use [ET41 §2](et41.md) with constant endpoint function. For each sign subtract its marginal conditional mean $p_i$ given its own predecessors. Mirror the entire string across the gap using independent private coins. The sum of squared norms of the cut predictions of the $p_i$ is at most $2D_*$ by binary Pinsker. Write $V_i$ for the cut prediction of the residual. The expected average paired residual product is $N^{-1}\sum_i\langle V_i,R_n^u V_i\rangle$. Under independent strings the products are martingale differences bounded by 4, so by the exponential moment bound $e^{8Nt^2}$ for their sum and entropy duality this expectation is at most $\sqrt{32I/N}$ with $I$ the two-string information. On the low band its lower bound is
$$
 e^{-auE}\left(\rho^2\|P_E(1-U_v^k)g\|^2/8-2D_*/N\right)
$$
by translation and the elementary squared triangle inequality. Use (2) and $2au=T$. The predictors and propagation are those on $n$, including when $n/s$ diverges.

## 4. Two consequences

**Calibration.** Under [TH46 §5](theta46.md) at the MC35 stationary calibration, take $a=1/m$, $S=s/m\to\infty$, $0<z<\xi$. For all even $n\ge s$ satisfying that calibration, at all sufficiently large cutoffs and uniformly for even $2\le j\le s/4$,
$$
 \begin{split}
 &h_{s/2}(s)\ge c_z S\quad\text{or}\quad
 h_j(s)\ge c_z\min\{S^2,S^3 z^T\},\\
 &\hspace{40pt}h_j(s)\ge c_z\min\{S,S^3 z^T\}
                         \quad\text{in either case}.               \tag{5}
 \end{split}
$$
No winding input, upper bound on $s/\beta$, or upper heat premise is required. Choose $z<z'<\xi$. The strict reserve gives fixed positive projected mass on $[0,|\log z'|]$ on $n$ for the calibrated prediction. Absorb the other two differences and one factor $(1-U_y^m)/2$ into $F$. Since $m$ is even, $U_y^m=U_{e_y+e_z}^{m/2}U_{e_y-e_z}^{m/2}$. The remaining difference and the triangle inequality force a fixed lower bound on the left of (4) for one choice of $v$, $k=m/2$. Choose $l$ at a sufficiently large fixed multiple of $m$, rounded up to even. Then $r\asymp_z S$, and the $k/l$ cost can be absorbed. Hence either $B\gtrsim_z S$ or $H\gtrsim_z\min(S^2,S^2 Q_* (z')^T)$. Use $\inf_{T\ge0}(z'/z)^T/(1+T)>0$. This gives (5) initially with $1+\log8$ added on the left.

To see that no additive term is needed, consider any putative sequence defeating the first alternative and with the ratio of $h_j(s)$ to the second lower bound before constants tending to zero. If the target tends to infinity the preceding bound suffices. Otherwise pass to a bounded-target subsequence, where $h_j(s)\to0$. By (3) the actual bounded pairing $(J_0 D)D$ of [MC35 (9)](matching35.md), rescaled by its fixed sup bound, transfers to $s$ with $o(1)$ error. All widths are $O(m)=o(s)$. The strict reserve in TH46 §5 at $z$ therefore still gives fixed positive projected mass there. The spatial norm argument needs only the stated support margins, which now hold on $s$. The three-difference Gram estimate [VC45 (2)](vhcheck45.md) on $s$ gives $h_j(s)\ge\log(1+c'_z S^3 z^T)$, sufficient on this bounded subsequence. This also proves the full cubic lower $h_j(s)\gtrsim_z S^3 z^T$ whenever $h_j(s)\to0$. The final line of (5) uses monotonicity in the period. No crossing on $s$ was postulated.

**Positive bands.** Suppose $T\sim C_*\log S$, $H=o(S^2)$, $H\le S^{\delta+o(1)}$, $0\le\delta\le2$, $B=o(S)$. Then for each bounded local reading as in §3,
$$
 \nu_{g,n}([e_0,E'])\to0,\qquad
                0<e_0<E'<(3-\delta)/C_* .                         \tag{6}
$$
Indeed choose $al\to\infty$ subpower slowly enough for $H/r^2+B/r\to0$, then $ak\to\infty$, $k=o(l)$. For $E$ strictly between $E'$ and the displayed edge, (4) tends to zero. To remove the difference use [PL42 (1)](plane42.md) on the same pair as [RR46 §3](rows46.md) at fixed physical wait $t>0$, $i=\lceil t/a\rceil$, $h=i+2h_0+1$. The pairing $\langle U_v^k g,R_n^i(1-R_n^{2h}) g\rangle$ is $O(\sqrt{h/k}+\sqrt{Bk/s})$. Specifically use PL42's $J=1$, separation and pitch $k$ in $y$, taking its even time offsets in $[0,s/4]$. Both anchors, including the translated partner in $z$, fit strictly inside the same half box after translation. The diagonal product estimate there is on $Q_s$ with prefactor $Z_b(s)^2/Z_s(s)$, and (1) pays $16C_s$ in its likelihood step. The left side uses $P_n$ time stationarity. All constraints $3000h\le k$, $k=o(s)$ hold eventually. Replacing the shifted vector by $g$ costs $o(1)+2e^{-tE}$ by (4). Here $Bk/s=o(1)$ follows from $B/r=o(1)$ and $k=o(l)$. The positive multiplier on the indicated band is at least $e^{-ai E'}(1-e^{-2ahe_0})$. First take the cutoff limit and then send $t$ to infinity.

With positive-time Gram matching on a total bounded family, continuous compact positive-energy tests pass as in RR46 §4. The limiting transfer contracts by at most $e^{-\tau(3-\delta)/C_*}$ over any fixed physical increment $\tau>0$ after every waiting time on the complement of the whole kernel. This implication does not establish its heat inputs, a nontrivial matching, totality or rank one of the kernel. An unseen invariant still violates simplicity and is missed by (6).

## 5. A sufficient test at one long period

Suppose $S=as\to\infty$, $a\downarrow0$, $n\ge s$ even, and at the given coupling
$$
 \exists E>0,\qquad
          h_j(s)\le\log(1+e^{-E a j}),\qquad 1\le j\le s/2             \tag{7}
$$
for one integer period at each sufficiently large cutoff. The period can vary and be as long as the half side. This implies a unique invariant vector up to scalar and positive spectral edge at least $E$ **on a total bounded local matching with its normalized constant**. No continuum construction or proof of (7) is supplied.

Indeed $r^j\le e^{-Eaj}$, $r^s\le e^{-ES}\to0$, and $Z_b(s)\le16$. Apply (3) to a bounded gauge-invariant local mark and to its reflected pair at each fixed positive physical separation $t$, rounding to lattice steps. The two expectations and hence the centered pairing change by $o(1)$, because the full pair has time width $O(1/a)=o(s)$. For a complex mark use conjugation on reflection and apply (3) to both real components. On $s$ the centered prediction is neutral and orthogonal to the constant. Thus the centered pairing is bounded by the squared sup norm of the mark times $e^{-E a\lfloor t/a\rfloor}$. In a positive-time matching including the means this gives a bound $C_F e^{-Et}$ for the limiting centered pairing **for every fixed $t>0$**. Testing at growing integers after the limit excludes all spectral mass in $[0,E)$ on each such centered vector. Totality excludes this interval on the full orthogonal complement of the constant. Its return ratio over every fixed increment $\tau>0$ is at most $e^{-E\tau}$ after any wait whenever defined. This argument does not interchange cutoff and waiting time. It makes no assertion about extra sectors omitted in the matching. The same proof works given only $Z_b(s)=O(1)$ and a physical neutral gap on $s$ bounded below by $E$. A nontrivial local calibration and (5) constrain which periods can satisfy (7).

## 6. Checks on the comparisons

The separate common-flux proof [LT46](transport46.md) at SHA-256 `ddcf12bcfbf6bf7062f97cd11f1bdcf32e6d7d299adeba78c008206af160618f` has a stronger rate and larger supports in its stated range. I found no failing step. After changing a seam the relative link sign is closed *inside* the filled insertion box, hence a vertex sign there. This suffices even if the support graph alone contains cycles. At fixed spatial triple all magnetic insertion norms cost at most one by domination at the same ordinary Perron top. Changing the time length can change the denominator by a power of that top, already removed in the normalized expectation. Changing the cut can change the top itself. One must compare only the two lengths at a time in the same cut. The designated term is then the same stationary expectation, with all other diagonal entries charged by the positive remainder. The extra factor $1/128$ survives raising the remainder to any power at least one, so it is available in the geometric sum for LT46 (2). A winding reading need not be fixed by the relative link sign. With only bounded neutral heat there is no general reason for a common-flux remainder to be small.

Three controls isolate the roles of the hypotheses. With a two-state symmetric chain of one-step eigenvalues $1,1-s^{-2}$ and the sign flip as the flat action, $h_j=0$ but $Z_s\to2$ and the charged sign persists through the full side. Ordinary thermal and stationary expectations cannot be compared by deleting every charged term. With a neutral copy of the same chain, $C_s$ is bounded while the time mean of that bit has variance tending to one. Dropping $r^s\to0$ from the concentration proof fails. Finally a shared external fair bit supplied to both observations gives mutual information at least $\log 2$ even on a one-state transfer. This violates (2) if shared randomness is silently included. These are algebraic controls, not Wilson realizations.

Inputs and searches as in the [round digest](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round46.md), the transfer arguments cited above and [GA30](activation30.md). The [finite checks by lead46](mixcritic46.py) and [output](MIXCRITIC46.txt) test the packing remainder, a product reference for two unequal records with the explicit majorant charge, and charged persistence. No independent check or simulation. The outstanding upper is a small neutral remainder on a growing physical side, or the two weaker budgets in (6) plus a separate zero-energy estimate.
