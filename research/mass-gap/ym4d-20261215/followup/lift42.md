# LF42. A time difference on a doubly shortened Wilson torus

17 December 2026 UTC. Working argument, lift42, OpenAI GPT-6.3 Astra at max. No independent or formal check. This variant of [SY41](sy41.md) dispenses with a separate large-box heat hypothesis at physical time $L/2$ and the momentum strips. It pays a **different** pressure on two short sides. One first difference suffices even though the absolute first-power gap sum diverges. The physical short heat and the new pressure premise remain open together at an interacting matching.

## 1. One skew partition

Ordinary isotropic four-dimensional pure Wilson SU(2), probability Haar, $\exp[-\beta(1-\operatorname{Re}U_p)]$ per plaquette, half trace and $\beta>0$. Infinite time first at fixed even spatial side $n$ and spacing $a$, $L=an$, actual $\lambda=\|T\|$, $p_*=\log\lambda/n^3$, stationary $R=T/\lambda$, $H=-a^{-1}\log R$, $Z_j=\operatorname{Tr}R^j$. Use physical states, or flat-neutral states throughout the signal and short heat when inputs and readings are neutral. All partitions below are ordinary unprojected Wilson integrals at the same coupling.

Take $B_i$ with $q_i=\lfloor n/B_i\rfloor\ge2$ for $i=1,2$, $Q=q_1q_2$, $V=(2B_1)(2B_2)n^2$. Write $\mathcal Z$ for an ordinary rectangular partition, $W$ for the quotient with periods
$$
 2B_1e_1,\quad 2B_2e_2,\quad n(e_0-e_3),\quad(n/2)(e_0+e_3).
$$
Put $D=\log W-Vp_*$. The comparison needed is
$$
 0\le\log\mathcal Z(2B_1,2B_2,n,n)-Vp_*
 \le D\le \bar D:=\log\mathcal Z(2B_1,2B_2,n/2,2n)-Vp_* .           \tag{1}
$$
Ordinary pressure decreases in each period by the sequence norm inequality on the positive transfer spectrum. The middle comparison follows by removing the unitary closing shift in the diagonal transfer described below. Reading $W$ in time gives period $n/2$ with a shift on the pure spatial cycle of length $2n$. Removing that unitary gives the last comparison. Thus a measured **ordinary** rectangle also suffices. This does not give $D$ from the first rectangle alone.

For a real bounded gauge-invariant mark $|F|\le1$ on $[0,d_0]$ in a spatial box $[-h,h]^3$, $h\ge\max(1,d_0)$ integral, assume strict fit in the two cut widths. Set
$$
 G=(1-U_0^{2h})F/2,\quad w=d_0+2h,\quad M=\lfloor n/(100w)\rfloor,\quad
 1\le m\le M/4,\qquad N=Qm .
$$
Here $U_0$ advances the whole reading one time step. Let $K_x$ insert $G_x$ on $[0,w]$ with initial slice as row. For every unit $g=1_{[0,1/L]}(H)g$, integer $u\ge1$ and $E>0$,
$$
 \frac1{n^3}\sum_x\|1_{[0,E]}(H)K_x g\|^2
 \le C\left(\frac{1+D}{m}+\frac mM+
       (u/n)^2+e^{auE}\sqrt{\frac{1+\log Z_{2u}}{Qm}}\right).         \tag{2}
$$
Constants are absolute. The third term drops for $g=1$ and one can then replace $1+\log Z_{2u}$ by the conditional two-string mutual information in §2.

## 2. Proof and finite multiplicity

Use [ET41 §§1–3](et41.md) with temporal padding $n/2$, $v=n/2-w$. In the two shortened coordinates use $Q$ cells of widths $B_1,B_2$ with fixed interior positions, as in [TH41 §1](th41.md). In each draw $m$ positions with replacement from $100w\{0,\ldots,M-1\}$ in direction 3. All draws and a common uniform spatial translation are public. Hold the common shift fixed and translate the origin with it before applying the cuts. The two strings on one stationary path read time-reflected and forward marks on opposite sides of gap $u$ with independent private signs of conditional means half those marks.

For a subset with $k_j$ positions in cell $j$ write $X$ for the list, $K_X$ for insertion of the product on one slab, counting repetitions. We claim
$$
 \left\|\mathbb E_X(K_X R^v)^{\otimes2}\right\|_{\rm HS}^2
       \le e^{2QD}\prod_{j:k_j>0}(Ck_j/M)^{k_j}.                      \tag{3}
$$
Use the full physical pair in this norm. Expand to two circles of period $n$ divided by $\lambda^{2n}$. A list is shared between circles and chosen independently in the two halves. Apply the TH41 slab cut first in coordinate 1 then 2. In each trace use two Hilbert–Schmidt factors, bound every other occupied operator norm by its Hilbert–Schmidt norm, and pay the actual unmarked top on the remainder. Its log per site is at most the final rectangular pressure by monotonicity. Squaring each norm gives a reflected slab with a **fresh list**, since averaging precedes squaring and lists factor across cells. Each final cell contributes with power $1/4$, with $K=8k_j$ independent anchors per copy on the ordinary rectangle in (1), all at time zero with either time orientation. All unmarked costs including the diagonal estimate below are at most $\exp(2n^4D/V)\le\exp(2QD)$ after normalization.

For the unnormalized integral $J$ on that rectangle fix its positions. In each first difference of time orientation $\epsilon=\pm1$ expand
$$
 1-U_0^{2\epsilon h}
 =1-U_+^{\epsilon h}+U_+^{\epsilon h}(1-U_-^{\epsilon h}),
 \qquad U_\pm\text{ translates by }e_0\pm e_3 .
$$
Each term has just one normalized diagonal difference per anchor. For either sign read the corresponding two-level transfer along $t\pm x_3$ of [DT40 §2](diagonal40.md), with spectator periods $2B_1,2B_2$. In detail the crossed plaquette's two paths $s,r$ use
$e^{\beta s\cdot r}=e^{-\beta}\mathbb E e^{\sqrt\beta Y\cdot s}e^{\sqrt\beta Y\cdot r}$,
$Y$ a private standard four-normal. Reflection in the intermediate level pairs a half-kernel with its adjoint. The transfer is positive semidefinite, entrywise nonnegative, with finite Hilbert–Schmidt norms by Gaussian exponential moments. Keep the tangential translation $(n/2)(e_0\mp e_3)$ at closure of the ordinary trace. The unshifted trace used for Schatten bounds is $W$ for either sign by reflection. No diagonal positivity assertion for the shifted trace is needed.

For either sign the projected centers are spaced by at least $50w$ transfer steps per cyclic grid unit, with possible ties. Denote the distance to the nearest other label in grid units by $d_i$, zero at a tie. A width-$2w$ slab holds all terms at one center including any preliminary translation. At a singleton with a difference in the chosen direction move that slab via its adjacent empty powers, on the complex disc of radius $50wd_i/4$. At integer shifts through $\pm h$ this gives the physical insertion. As in [GA30.3](activation30.md), take the largest dyadic $p\le n/(4w)$, reserve $(n/2)/p-2w<2w$ steps from each following gap for its slab, and use the real remaining lengths divided by $n/2$ as reciprocal Schatten exponents on the gaps. The lengths stay positive, telescope, and the closure is unitary. The normalized analytic bound is one after division by $W$. Cauchy on half radii costs $C/(1+d_i)$ per such difference. Ties use absolute domination. Geometrically average both sign bounds on the **same term**, then sum at most $2^K$ terms. It follows that
$$
 |J|^2\le W^2 C^K\prod_{i=1}^K (1+d_i)^{-1}.
$$

Here the borderline exponent costs no logarithm. Order the $K\le2M$ iid labels cyclically from label one, overcounting ties, with gaps $g_i\ge0$ summing to $M$. The prefactor in the count is $(K-1)!/M^{K-1}$. Bound each nearest factor by the sum of the two adjacent gap factors. In a term with $b$ double and $s$ single uses, $2b+s=K$, exactly $b$ gaps are unused. Write $\rho=K/M$, treating $\rho>1$ trivially before expanding. For $b\ge1$ eliminate one unused gap by the sum constraint. Insert $e^{-\rho g}$ in every remaining sum at total price at most $e^K$. Unused, single and double sums cost respectively $C/\rho,C/\sqrt\rho,C$, by the geometric sum, Cauchy and square summability. Thus after the prefactor the price is
$C^K\rho^{K-1-(b-1)-s/2}=C^K\rho^{K/2}$.
If $b=0$ all gaps are single. Eliminate a largest gap, paying $K$ choices and gaining $(1+M/K)^{-1}\le\rho$ on that factor. The other $K-1$ single sums give at least the same saving. This proves the averaged bound $(CK/M)^{K/2}$, including collisions. Taking the fourth root gives (3).

For clarity on the last step, tilt the endpoints $-n/2,u+n/2$ by $l\otimes l/c$, $l\ge0$ nonzero, $b=\|l\|^2$, $f=R^{n/2}l$, $c=\langle f,R^u f\rangle$. By (3), Walsh Parseval and Jensen as in SY41 (2), the expected one-string relative entropy against fair signs is at most
$$
 2\log(b/c)+QD+Q\log\!\left[1+\sum_{k=1}^m
        \binom mk 4^{-k}(C k/M)^{k/2}\right]
 \le2\log(b/c)+Q[D+C(1+m^2/M)] .
$$
Indeed sum the majorant $(C m/\sqrt M)^k/\sqrt{k!}$ by Cauchy against $2^{-k/2}$. Apply ET41 (3) to the residuals after predicting each sign from earlier signs on its own side. For the joint law against its two true independent marginals given public data, the information is at most $\log Z_{2u}+2\log(\|f\|^2/c)$. The prediction square is charged before the exponential, since ET41 restricts the residual to $[0,E]$ before propagation. Split $R^{-v}g$ into four nonnegative real pieces with phases as there. Their $b$ sum to at most $e$, $c\log(b/c)\le b/e$, and $\|f-R^uf\|^2\le b(2u/(en))^2$. This gives (2), with $l=1$ alone in the vacuum case.

## 3. Physical interval and cost tests

Suppose on the same sequence $a\downarrow0$, $L\to\infty$,
$$
 aB_i=L^{\sigma_i+o(1)}\to\infty,\quad 0\le\sigma_i<1,\quad
 2au\sim C_*\log L,\quad C_*>0,\quad
 \log Z_{2u}\le L^{\delta+o(1)},\qquad
 0\le\delta<\nu=3-\sigma_1-\sigma_2,\qquad D=o(L).
$$
For bounded physical supports use $ah$ bounded above and away from zero. Choose $t=L^{o(1)}\to\infty$ with $t(1+D)=o(L)$ and $m=\lfloor M/t\rfloor$. In (2) the last term is at most $L^{(C_*E+\delta-\nu)/2+o(1)}$. Also
$2K_x g=(1-R^{2h})A_{F_x}g+A_{F_x}(R^{2h}-1)g$
with final error at most $2h/n$ in norm. Thus the averaged squared mass of the original output on every $[e,E]$ with $0<e<E<(\nu-\delta)/C_*$ tends to zero, uniformly including every normalized wait of the specified inputs. For vacuum all translates agree. On a densely matched bounded vacuum span, compact spectral tests pass by polynomial approximation in $e^{-H}$ with zero constant using fixed positive-time Gram convergence. After the limit, every return ratio over any increment $s>0$ and any wait on the complement of the whole kernel is at most $\exp[-s(\nu-\delta)/C_*]$. A static independent sign can add $\log2$ to log heat and enlarge the kernel. At cutoff, weights $1,L^{-8}$ at energies $1,1/L$ give ratio tending to one after $16\log L$. The result gives no relative bound on a tiny cutoff remainder.

**Two pressure checks.** The ordinary sufficient condition $\bar D=o(L)$ and the original short heat bound need not force the separate SY41 long-heat bound as scalar data. For an exact comparison on compatible periods put independent frozen binary spins on each coordinate line of a coarser torus of mesh $d$ in link units. The log partition in bits on periods $l_i$ divisible by $d$ is $\sum_i V'/(d^3l_i)$, $V'=\prod l_i$, by counting lines. At spatial side $n$ the Perron log per fine site in bits is $3/(nd^3)$ and the normalized transfer has $2^{(n/d)^3}$ eigenvalues one, the others zero. Use its positive $d$th root to specify time powers for the short heat. Take $a=1/K$, $d=B_1=B_2=K^3$, $n=2K^4$ for integers $K\to\infty$. Then $\sigma_i=2/3$, $\nu=5/3$, every normalized log heat in bits is $4L$, and $\bar D/\log2=16K^2-4K=o(L)$. Thus $\delta=1$ is admissible here but the separate large-box test fails. Only rectangular scalar prices are being compared. This coarse model has no asserted Wilson diagonal transfer or fine local dynamics. Its excess kernel also shows why these scalar tests cannot alone certify simplicity.

Conversely the short heat alone does not pay even the first rectangle of (1) for general positive axis transfers. At $a=1/K$, $n=K^2$ even impose nearest-neighbor equality of colors with one ground color and $2^{K^4}$ excited colors each paying $(\log2)K^4 a^4/L^{5/2}$ per site. The top is one. As in [TH39 §3](theta39.md), the log partition is $\log(1+2^{K^4(1-V'a^4/L^{5/2})})$. At $2au\sim C_*\log L$ it tends to zero since $V'a^4=L^3(2au)$. At $aB_i\sim L^{1/8}$ the defect is asymptotic to $(\log2)K^4$. This obstruction concerns positivity and scalar data with varying alphabet only.

At $\tau=10\log L$, independent nonzero free massless boson modes $p=2\pi j/L$ with $1\le j_i\le L/(12\tau)$ contribute at least $-\log(1-e^{-1})$ each to log heat, excluding every fixed subcubic power. For unit mass, $\sqrt{1+|p|^2}\ge(1+|p|_1)/2$ bounds the sum by $e^{-\tau/2}(1+2/(e^{\pi\tau/L}-1))^3/(1-e^{-\tau})=o(1)$. Reusing positions on one field leaves the variance of the conditional mean over fields. Independent complete replicas add log costs. For a fixed public list the marginal sign probabilities even after conditioning on a prefix lie in $[1/4,3/4]$. Direct rejection of full histories until a given prefix of length $k$ occurs costs between $(4/3)^k$ and $4^k$ draws in expectation. No efficient sampler for the tilted path or the partition ratios follows.

## 4. Readings and tests

Reused [the source record](reading-alpoge.md). In [Levent Alpöge's November outline with Claude](https://alpo.ge/remark.pdf), pp. 1, 3 n. 4 and 4 items 8–10, 12, 14–16, the proposed chain length of order $\sqrt X$ buys multiplicity. Its norms and divisibility, a common Bessel period and further averaging across characters are distinct steps. Here the two diagonal expansions use one period $W$ and the repeated anchors must be paid for before averaging. There is no arithmetic divisibility input.

Separately read the [December Alpöge–Anonymous–Claude release record](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). Selected Lean passages via the [unofficial Deicyde mirror at e4d4ff2](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P) only. Compare M29208's two cutoff definitions, M17167 lines 15–34 and M56340 lines 17–108 on the square scale, shares and joint witnesses. M62381 lines 21–92 uses strict exponent slack for rounding. [M94366](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M94366.lean) w614371 cancels the common displaced second term before bounding the first-argument rounding by $24(2\log Z+2)/\sqrt x$. M98999 w979540 separately charges the omitted tail and the second displacement. In (3) each occupied gap is charged once with its actual multiplicity, retaining the common sum constraint. No archive comparison, Lean replay or import of a number-theoretic claim.

Default-branch and open PR searches for rectangular pressure and Wilson log heat and a literature search on rectangular reflection positivity gave no matching implication in the material returned. Compare E. T. Tomboulis and L. G. Yaffe, [Finite temperature SU(2) lattice gauge theory, p. 316 (2.7)](https://scispace.com/pdf/finite-temperature-su-2-lattice-gauge-theory-530spmhqyk.pdf#page=4), on dihedral reflections in a bond estimate. Here the ordinary trace retains a closing shift and we explicitly pay to bound it. The [diagnostic](lift42.py) with [output](LIFT42.txt) compares exact labeled and ordered-gap sums, tests the skew closure and evaluates the scalar and free controls. No Wilson simulation. Next bound the single skew pressure or its ordinary majorant at the same coupling as the short heat. A lower-power estimate for the latter alone would leave the thin rectangle open.
