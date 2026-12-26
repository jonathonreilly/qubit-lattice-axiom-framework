# TS204b. A single exterior cumulant order and a small-coupling bound

26 December 2026 UTC. Same-lineage working proof for ordinary pure isotropic four-dimensional Wilson SU(2), probability Haar, both spatial halves, integrated time links and true Perron division. We sum the changes of the base law **before** taking a positive part. One may choose a single order of the exterior cumulant for the entire path. The initial interval admits an absolute exponential bound at many increasing orders. The central integral is open.

## 1. Telescoping at a moving real base

Use the exact parity cover of [RJ204b §2](jets204b.md), even side $s\ge6$, even period $B\ge4$, $V=s^3$, $M_t=Vt$. Use the coupling $x$ itself from $0$ to $\beta$. At period $t$ put
$$
 \ell(x)=\sum_e \ell_e(x),\qquad \ell_e(x)=\log\phi(xa_e),\qquad
 \Delta=\ell(\beta)-\ell(x),\qquad
 d\nu_{t,x}=e^{\ell(x)}dY/F_t(x) .
$$
Here $e$ runs over the $M_t$ selected links, $Y$ is the product Haar exterior before weighting and $F_t$ omits the action constant. The six-staple length $a_e$ lies in $[0,6]$. Thus $|\ell'_e|\le6$, $|\Delta_e|\le6(\beta-x)$. For $Q$ an integer, brackets with multiplicity indicate repetitions in a joint cumulant under this **one** exterior law. Set
$$
 T_{t,Q}(x)=\frac{\kappa_{\nu_{t,x}}(\ell'(x),\Delta^{[Q]})}{Q!},
 \qquad T_Q=(2T_{B,Q}-T_{2B,Q})/V .
$$
For **every** $0\le Q<B/2$, including a choice depending on the finite box but constant along the path,
$$
 h=\frac{2G_B-G_{2B}}{V}
   =\int_0^\beta T_Q(x)\,dx
   \le \mathcal T_Q:=\int_0^\beta [T_Q(x)]_+\,dx .                     \tag{1}
$$

**Proof.** Define $J_q(x)=[w^q]\log\int e^{\ell(x)+w\Delta}\,dY$. Then $J_0=\log F_t(x)$ and $J_q=\kappa_{\nu_{t,x}}(\Delta^{[q]})/q!$ for $q\ge1$. The derivative of the log is
$$
 (1-w)\frac{E_{\nu_{t,x}}\ell'(x)e^{w\Delta}}
                   {E_{\nu_{t,x}}e^{w\Delta}}
 =(1-w)\sum_{q\ge0}w^q T_{t,q}(x).
$$
All expansions are germs at zero at fixed finite size. Summing coefficients through $Q$ gives $(\sum_{q=0}^Q J_q)'=T_{t,Q}$. At $\beta$ only $J_0$ survives. At zero $J_0=0$ and for $q\ge1$ the input is the Haar cumulant of the sum of local functions $\ell_e(\beta)$ divided by $q!$.

Here is the cancellation at zero. Make a graph on the $q$ occurrences of stars, joining repeated stars or stars whose sets of exterior links intersect. Disconnected lists give zero joint cumulant by independence. Every exterior link of a star has time base at distance at most one from its selected link's base. Hence adjacent base displacements in time have representatives in $[-2,2]$. For $q<B/2$ a connected list lifts uniquely in the time direction once its first base is lifted. Indeed for $q\ge2$ we have $B>4$, and each simple cycle has displacement a multiple of the period of magnitude at most $2q<B$. The spans of the lifted bases and of all the used link bases are at most $2(q-1)$ and $2q$, respectively. Consequently all identifications of exterior links are preserved. The one-star case is immediate. Keep space periodic. The mask repeats with period two, so each rooted list at $B$ gives precisely two rooted lists at $2B$ with identical Haar integrals, and reduction recovers them all. This proves $2J_{q,B}(0)=J_{q,2B}(0)$. The Perron terms cancel, giving (1).

The same proof with coefficients $1,-2,1$ at $B,2B,3B$ gives exactly $K/V$ of [HT203 (1)](heat203.md) at $a=B,b=2B,d=3B$. Hence the integral of this signed combination divided by $B$ equals the retained scalar integral there up to its stated exponential error. No identification of the integrands is needed.

## 2. Two intervals requiring no high-order hypothesis

There is an absolute $0<r<1$ such that for all allowed $Q$,
$$
 \int_0^{\min(r,\beta)} |T_Q(x)|\,dx
 \le C B\,2^{-B/2}\left(\frac{1+\beta}{r}\right)^Q .                 \tag{2}
$$
Fix $x$ in this interval. For $|w|\le r/(1+\beta)$ and $|u|\le r$, let
$$
 f_e=\exp(\ell_e(x)+w\Delta_e+u\ell'_e(x))-1,\qquad
 P_t(z)=\int\prod_e(1+z f_e)\,dY .
$$
Then $\|f_e\|_\infty\le e^{18r}-1$. The graph of distinct overlapping stars has degree at most $d=90$ since each star uses at most eighteen links and each exterior link belongs to at most six stars, by the unique selected link on each incident face.

For clarity, the ratio induction of [FZ202 §1](zeros202.md) works uniformly here. Restrict the product to any subset $S$ and delete one star $v$. In the difference $P_S-P_{S\setminus v}$ group expanded terms by the connected component $C$ of $v$. Each gives the integrated product on $C$ times $P_{S\setminus N[C]}$, removing $C$ and all its neighbors by Haar independence. For $|z|\le2$ induction gives
$$
 \left|P_S/P_{S\setminus v}-1\right|
 \le\sum_{j\ge1}d^{2(j-1)}[2(e^{18r}-1)]^j 2^{(d+1)j}<1/2
$$
for sufficiently small absolute $r$. The walk around a spanning tree bounds the count at size $j$, and the smaller-set ratios pay for all deletions after the first. Start at the empty set. Summing analytic logarithms of these ratios gives $|\log P_t(z)|\le C M_t$.

All coefficients of $2\log P_B-\log P_{2B}$ below degree $B/2$ in $z$ vanish. Indeed give each star its own variable. A log coefficient with disconnected support vanishes since restricting to its support factors the integral, including with repeated powers. The same lifting argument applies to every connected support. Equivalently sum its coefficient over each possible root in that support and divide by the support size. Cauchy at radius two and evaluation at one now cost $C VB\,2^{-B/2}$. Extract $[uw^Q]$ there by Cauchy on the two remaining disks. This gives (2) after division by $V$ and integration. In particular (2) is exponentially small in $B$ whenever $Q\log((1+\beta)/r)\le B\log(2)/4$.

At the other end set $M=M_{2B}$. Expanding the reciprocal in §1, a term of degree $Q$ uses one expectation of $\ell'\Delta^{j_0}/j_0!$, $j_0\ge0$, and a product of expectations of $\Delta^{j_i}/j_i!$, $j_i\ge1$ for $i>0$, with sign $(-1)^{\#\{i>0\}}$. There are $2^Q$ such compositions. Thus
$$
 |T_{t,Q}(x)|\le 6 M_t(12M_t(\beta-x))^Q,\qquad
 \int_{\max(0,\beta-1/(24M))}^\beta |T_Q(x)|\,dx\le C\,2^{-Q}/V .    \tag{3}
$$
The same termwise bound applies to the unbiased sum with independent exteriors for separate expectations, one common exterior inside each expectation. Up to $Q+1$ draws per batch suffice. The size factor in (3) precludes a general interior estimate by this argument. For the three periods use $M=M_{3B}$ and enlarge absolute constants.

## 3. Scale and tests

At fixed sufficiently large cutoff $m$, $\beta=O(\log m)$, take $s=mL$, $B\sim C_*m\log L$ and $Q=\lfloor\alpha B/m\rfloor$ with fixed $\alpha>0$. Equations (2)–(3) suffice on their intervals. It remains to obtain
$$
 \int_r^{\beta-1/(24M)} [T_Q(x)]_+\,dx
 \le\exp(-\gamma B/m+o(B/m)),\qquad 0<\gamma<3/C_*                  \tag{4}
$$
on unbounded sizes at each cutoff, interpreting an empty interval as zero. This choice retains one order diverging in the volume limit. One may also choose any other $Q$ in (1) satisfying the sufficient condition after (2). By $G_B/V\le h$, the seam comparison and [FR62 (5)–(6)](force62.md) under the phase, exterior and reflection inputs of RJ204b §4, (4) would give centered physical edge at least $\min(\gamma,1/C_*)$. For the three periods require the [CR203 (1)](critic203.md) overlap. No bound on (4) for the interacting path is proved.

* **Wilson comparison in a different order.** On the massless power diagonal in [RJ204b §5](jets204b.md), with the [TA200 (5)](thermal200.md) chart and pressure assumptions there, $h\gtrsim B^{-3}$. Since $\beta\le m^5$, the same $Q=\lfloor\alpha B/m\rfloor$ costs $o(B)$ in the logarithm of (2) apart from its exponential saving. For $\log L\sim(\log m)^2$ the error in (3) is also $o(B^{-3})$. Thus the middle positive integral in (4) is at least of order $B^{-3}$ and violates every fixed positive physical rate on this diagonal. This does not exchange its limits with the logarithmic calibration.
* **Boundary of the lift.** On a ring of independent Haar signs use the local action $x\sum_i \sigma_i\sigma_{i+2}$. The graph splits into two cycles. Its log integral is $t\log\cosh x+2\log(1+\tanh(x)^{t/2})$ by expansion in even edge sets. The doubled log difference starts with $4x^{B/2}$, so $Q=B/2$ already requires the initial term for this range-two control.
* **Gapped real test.** On independent ordinary nearest-neighbor sign rings per spatial site use $x\sum_i\sigma_i\sigma_{i+1}$ and endpoint $\beta=\operatorname{arctanh}(e^{-E/m})$, fixed $E>0$. The transfer ratio is $\tanh x$. Write $h(x)=2\log(1+\tanh(x)^B)-\log(1+\tanh(x)^{2B})$. The integrand is $(\beta-x)^Q h^{(Q+1)}(x)/Q!$. On $|z-x|\le R=1/4$, $|\tanh z|\le\exp(-c e^{-2x})$ from the quotient of $\cosh(2\operatorname{Re}z)\mp\cos(2\operatorname{Im}z)$. Also $e^{-2\beta}=\tanh(E/(2m))\ge E/(4m)$ at large $m$. For $y=\beta-x$, Cauchy therefore bounds the integrand in absolute value by
$$
 C(Q+1)R^{-1}(y/R)^Q \exp(-c' E e^{2y}B/m)
$$
at large $B/m$. Since $\log_+(y/R)\le C_R e^{2y}$, a sufficiently small fixed $\alpha>0$ in $Q=\lfloor\alpha B/m\rfloor$ gives an exponential upper in $B/m$ at fixed $m$.
* **Arbitrarily slow signs.** Give the independent sites energies on the midpoint grid in $(0,1)$ and scale each site's coupling linearly along the common unit interval to its own endpoint above. Then at least order $Vm/B$ sites have $EB/m\le1$ when $1\ll B/m\ll V$. Each contributes a positive constant to the unnormalized doubled heat. Thus (1)'s full positive integral is at least order $m/B$ for every permitted $Q$. This compares abstract transfers only. The site-dependent endpoints have no uniform coupling bound.

[Finite diagnostics](telescope204b.py) check nonwrapping, the first missed initial term and the mixed-order integral by rational series. Independent verification, a nontrivial total match and the physical gap remain open.
