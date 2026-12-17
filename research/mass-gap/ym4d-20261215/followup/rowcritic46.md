# RC46. Transferring conditional row entropy and testing a whole momentum band

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, rowcritic46, fresh same-family probe for lead46. Working arguments only. Starting [head](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/ad926229e4293bb7aefe485c945b394c352513da), [prior search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round46.md), [handoff](sources45.md). Read [RR46](rows46.md) at SHA256 `2759c04892d2f73c377063d0c1b4900e15ba01858d8b24ee2c885a047b63f4b1`. I find no failing implication in that version. Below I remove the fourth-power term by changing which measure bears the conditional entropy calculation. No upper heat estimate or vacuum conclusion follows.

## 1. Scope and estimates

Keep RR46's ordinary isotropic pure Wilson SU(2), half trace, probability Haar, $\beta>0$, stationary time first, spatial period $n$ even, $L=na$, $R$ the actual stationary physical transfer, $H=-a^{-1}\log R$, $Z_j=\operatorname{Tr}R^j$. For any real gauge-invariant $|F|\le1$ on $[0,h_0]\times[-h_0,h_0]^3$ with $ah_0$ between fixed positive constants, let $g$ be its prediction at time zero and $\nu_g$ its spectral measure for $H$. For $u\ge1$ integral and $E\ge0$ set
$$
 T=2au,\quad Q_*=\max(1,L/(1+T)),\quad D=1+\log Z_{n/2},\quad
 J=\frac{1+\log Z_{2u}}{L^2}\left(1+\frac{e^{TE}}{Q_*}\right).
$$
Let $Y=1_{[0,E]}(H)g$, $v=e_y\pm e_z$ for distinct spatial axes, and let $\omega_v$ denote the translation eigenvalue of $U_v$. All spectral projections below commute. For all integers $M\ge2$, $p\ge2$ even and $b=1+aM$,
$$
 \|1_{\{|1-\omega_v|\ge4/M\}}Y\|^2
 \ \lesssim\ p b D/L+p^2b^2 J+4^{-p}.                               \tag{1}
$$
For any integer $k\ge1$ with $ak$ bounded, uniformly even at small overlaps,
$$
 W=\|(1-U_y^{2k})^2Y/4\|^2
 \ \lesssim\ p D/L+p^2 J+4^{-p}.                                    \tag{2}
$$
The bounds concern sufficiently large $L$ and the constants use only the stated support and step bounds. Thus for $W>0$ the last error can be absorbed with $p=O(\log(2/W))$. A return ratio after an arbitrary wait with the surviving norm retained as in [VH45 (4)](visible45.md) may lower bound $W$ before choosing $p$.

At the [MC35](matching35.md) dyadic calibration with $q_m\ge q>0$, margins and $\zeta$ of VH45, at all sufficiently large cutoffs either
$$
  \log Z_{n/2}^0\ge c_q L
  \quad\text{or, simultaneously for every integer }u\ge1,\quad
  \log Z_{2u}^0\ge c_q\min\{L^2,L^2 Q_*\zeta^T\}.                   \tag{3}
$$
Here $Z_j^0$ includes the vacuum in the flat-neutral sector. Indeed take $2k=m$ and include the other two differences in $F$. VH45 (10)–(11) gives fixed positive $W$ at $E=-\log\zeta$. Choose fixed $p$ large and use $Z_j\le 8Z_j^0$ from [J9](joint9.md). In the second branch this initially gives the lower bound with $1+\log 8$ added to its left. Absorb that cost when the right side before constants is sufficiently large. When it is bounded, use [VC45 (2)](vhcheck45.md), $\log Z_{2u}^0\ge\log(1+c_q L^3\zeta^T)$ and $Q_*\le L$. This proves (3) including arbitrarily late times. In particular under $D=o(L)$ the lower exponent at $T\sim C_*\log L$ is $\min(2,3-C_*|\log\zeta|)$ up to $o(1)$. The linear alternative in (3) remains open.

## 2. Change measure before applying reflection

Let $P$ be the stationary law and $Q$ ordinary torus probability. In RR46 §2 allow any mark $G$ of the form $\sum_l c_l U_v^l F$ with $\sum|c_l|\le1$, real coefficients, $|l|\le K$. Use $s$ even at least $10^4(h_0+K+1)$ and at most $n/1000$, $r=\lfloor n/(100s)\rfloor$, sign means $\rho G$ with $0<\rho\le1/4$. Reverse $z$ for the minus direction. Suppose the mixed moment on the ordinary torus for every nonempty subset of a reflected row has RR46 (5) with $\epsilon^{|S|}$ replacing $(Ck/s)^{|S|}$.

Write $P_i,Q_i$ for laws of the first $i$ rows, $d_i=D_{\rm KL}(P_i\Vert Q_i)$, $d_0=0$, and $U$ for fair product on one row. All sign probabilities are positive. With $f_i=dQ_i/d(Q_{i-1}\otimes U)$, the chain rule and Jensen applied to the likelihood give
$$
 \begin{aligned}
 D_{\rm KL}(P_i\Vert P_{i-1}\otimes U)
 &=d_i-d_{i-1}+\mathbb E_{P_i}\log f_i \\
 &\le d_i-d_{i-1}+d_i+\log\mathbb E_{Q_i}f_i .
 \end{aligned}
$$
Now $\mathbb E_{Q_i} f_i$ is the mean conditional squared density **under $Q$**. Walsh orthogonality and RR46 (4) on that same ordinary torus bound it by $\mathbb E_Q\prod_j(1+\rho^2G_{ij}\theta G_{ij})$. Expand and use the mixed moment estimate, including $Z_{n/2}^2/Z_n\ge1$ for the empty term. Since $d_i\le\log Z_n$ by [TR42 (1)](tensor42.md) and data processing,
$$
 D_{\rm KL}(P_r\Vert U^{\otimes r})\le
 \log Z_n+2r\log Z_{n/2}+r^2\rho^2\epsilon .                         \tag{4}
$$
Indeed the cumulative $d_i-d_{i-1}$ terms leave $d_r$ and each other $d_i$ cancels $-\log Z_n$. There is no squared product of reflected marks. In particular for the original first difference one can replace RR46 (6) by
$$
 \|1_{[0,E]}(H)(1-U_v^k)g\|^2\lesssim
 k/s+D/r+(1+\log Z_{2u})(1+e^{TE}/Q_*)/r^2.
$$
Take fixed $\rho=1/4$. The $x$ split uses $q\asymp Q_*$ planes, zero split cost when only one fits. The same right side with $\epsilon$ in place of $k/s$ bounds the squared projected prediction of the general $G$. This step uses [VH45 (5)–(6)](visible45.md) on ordinary slices exactly as in RR46.

## 3. A filter without zeros at unwanted roots of unity

On $|z|=1$ take
$$
 A_M(z)=\left|M^{-1}\sum_{j=0}^{M-1}z^j\right|^2,\qquad
 f_p(t)=\sum_{j=0}^p (1-2j/p)_+\binom pj t^j(1-t)^{p-j}.
$$
Then $0\le f_p\le1$, $f_p(t)\ge1-2t$ and $|f_p'|\le2$ on $[0,1]$, the last by differentiating to get $p$ times a convex average of adjacent coefficient differences. Thus $f_p(A_M)\ge1/2$ for $|1-z|\ge4/M$. The Laurent polynomial $f_p(A_M)$ has degree at most $K=p(M-1)$ in both directions. Its zero at $1$ has order at least $p+2$, since $1-A_M$ has a double zero there and $p-j\ge p/2+1$ for every nonzero summand.

Its coefficient absolute sum is bounded by an absolute $C_0$. Indeed write $B=1-f_p(A_M)$ and use normalized circle measure. Then $\|B\|_2\le2\|A_M\|_2\le2/\sqrt M$, since $0\le A_M\le1$ and its integral is $1/M$. Angular differentiation gives $\|B'\|_2\le2\|A_M'\|_2\le2\sqrt M$ by the degree of $A_M$. Cauchy with weights $1+l^2/M^2$ and Parseval give
$$
 \sum_l|\widehat B(l)|\le
 (\sum_l(1+l^2/M^2)^{-1})^{1/2}(\|B\|_2^2+M^{-2}\|B'\|_2^2)^{1/2}\le C.
$$
Use $c_l$ given by $f_p(A_M)/C_0$. They annihilate moments through $p+1$ by angular differentiation.

Choose $s$ at the stated lower limit rounded up to even. When $s>n/1000$, (1) is trivial after increasing the constant since $pb/L$ is bounded below. Otherwise $r\gtrsim L/(pb)$. In the mixed moment of (4) keep every reflected copy intact. Move each original unfiltered slab by a signed integer $l$ along $v$, using the same analytic function on radii $s/4$ as RR46 (5). Both signs fit in the empty gaps. On the Taylor series at zero the functional $\sum_l c_l f(l)$ kills degrees through $p+1$ and costs at most $K^j$ on degree $j$. Cauchy on radii $s/8$ therefore costs $\sum_{j>p+1}(8K/s)^j\le4^{-p}$ per original copy, with only the single plain trace ratio. This proves (1) via (4).

For (2) let $d=\max_\pm|1-\omega_{e_y\pm e_z}|$. The multiplier squared is at most $\min(1,(kd)^4)$ by $U_y^{2k}=U_{e_y+e_z}^k U_{e_y-e_z}^k$. This vanishes at $d=0$, including the simultaneous sign reversal of both unit axial eigenvalues. Bound it by $C\sum_{j\ge0}2^{-4j}1_{\{d\ge2^{-j}/k\}}$. Apply (1) to both directions at $M=4k2^j$ and sum. A single large translation instead of the filter can miss every nontrivial root of its order.

## 4. A quantitative undifferenced test

Here take the additional input [ZR46 §4 (5)](zero46.md) for the raw cube average. Put
$$
 U=\min\{(L/D)^{1/3},J^{-1/4}\}.
$$
Whenever $U$ is sufficiently large,
$$
 \int_{[0,E]}\min(1,x)\,d\nu_g(x)\ \lesssim\ U^{-2}\log^3(2U).          \tag{5}
$$
Indeed choose dyadic cube side $B\in[U/2,U]$, padding $h_0$ up to even if necessary. Use ZR46's even pitch $d$ with $ad$ bounded above and away from zero and its parameter $s=B/c_0\le L/D$ eventually. The squared spectral multiplier of the cube average is at least $1/2$ if all six $|1-\omega_{e_i\pm e_j}|<4/M$ for $M=\lceil100Bd\rceil$. Each even axial step factors into two diagonal powers, so $|1-\omega_i^{jd}|\le4jd/M$ for $0\le j<B$. Thus the product of the three averaged factors differs from one by at most $12Bd/M$. On this set apply ZR46 (5) and divide by the squared multiplier. On its complement apply (1) in each direction with $p=2\lceil\log(2B)\rceil$. Since $b\lesssim B$, $D/L\le U^{-3}$ and $J\le U^{-4}$, this proves (5). RR46 (1) implies $U\to\infty$ uniformly for $E$ bounded a fixed distance below its stated edge. Equation (5) needs no positive-time matching. Its left side is zero on extra invariant mass. A hidden level of energy $L^{-2}$ and unit weight can also pass its scale, since $U\le L^{1/3}$. This separate derivation of the fixed-band conclusion relies on ZR46. RR46 itself uses PL42 instead.

## 5. Adversarial reading of RR46

* Lines 3–20. In temporal gauge the crossing convolution on spatial links has factors $e^{\beta s\cdot t}$ on unit quaternions, up to the retained Wilson constants. Its power series is positive semidefinite term by term. Haar integration over slice gauges projects onto the physical space and commutes with this convolution. The two spatial half weights agree. The positive continuous kernel on compact links gives the simple top at finite cutoff and convergence of finite cylinder pairings as the time circle grows. The stationary kernel is obtained by dividing by that top and conjugating by its positive eigenvector. In the squared-density or trace formula the eigenvectors cancel or give the stationary endpoint measures. The neutral heat comparison uses just the identity term among eight positive twist integrals, without a seed.
* Lines 24–50. All endpoints clear the two cuts since the row span is below $n/20$ and the radius $h_0+k$ is below $s/10^3$. For a Walsh monomial on current labels the independent signs give exactly the conditional product of their means after the path is fixed. A unit test of previous signs, averaged over its coins at fixed path, is a contraction by conditional Jensen. At finite time period both spatial halves are independent and reflected copies conditional on the common plane links, giving the stated Cauchy inequality. Taking stationary time first is valid at fixed sizes of all finite tests. No positivity of the measure after conditioning on a sign is required.
* Lines 52–61. The active marks are separated from both their own and other mirrors in $y+z$. There are $n/2$ two-level steps even when $4$ does not divide $n$. For the split face the Gaussian formula is $e^{-\beta}\mathbb E e^{\sqrt\beta N\cdot(s+t)}=e^{\beta s\cdot t}$, prior to the action constant. Reflection fixes each endpoint of the two paths, so no order reversal is needed in their common coordinates. Gaussian exponential moments dominate each finite Hilbert–Schmidt integral. The closing shift is unitary and can be retained in an empty gap chosen outside the short occupied arc. The plain periods give pure $2n$ in $z$ by subtracting twice the second generator from the first. At length $n/2$ in $y$ dropping the translation increases the trace, by positivity of the transfer powers. In the $z$ reading the squared-sum inequality then gives $(\lambda^{n/2} Z_{n/2})^2$. The actual partition remains $\lambda^nZ_n$. This agrees with [H16](physical16.md) and [NT39](tensor39.md). For the padding in [GA30.3](activation30.md) repeated doubling ends at a Hilbert–Schmidt square with integral total padding. Self-adjointness is needed only after squaring an insertion. On the stated discs $s/2-w>w$ covers the reserved length even for nonintegral padding. At least two insertions keep the holomorphic trace well-defined, and the common seam unitary has zero reciprocal exponent. Sliding a reflected mark with the original would invalidate this derivative calculation.
* Lines 63–86. On the same time half, [TR42 (1)](tensor42.md) bounds the squared stationary likelihood by $Z_n$ in integral. The pointwise square of a single reflected factor exceeds its linear truncation by at most $\rho^4$, and the truncation is bounded below by $7/8$. This pays exactly the order quoted there. The comparison in §2 avoids this price by paying the prefix entropy instead. For the $x$ split the gap length $2u$ permits two powers of length $u$ and $\int R^{2u}(x,x)d\pi(x)=Z_{2u}$. After time reflection the later raw cut is connected to the earlier string only through the zero cut, so conditional Jensen applies to the difference of predictions. The exponential loss belongs only on that difference. One admissible $as$ grows like the minimum of $\log(2L)$, $(L^2/A)^{1/4}$ and $(L/D)^{1/2}$ with $A=1+\log Z_{2u}$, rounded in lattice steps. Taking $ak$ of order $\sqrt{as}$ works also at $\delta=2$. All factors from $q$ and the pitches are subpower apart from $L^3$ in the total count.
* Lines 88–97. Apply [PL42 (1)](plane42.md) to the **future** copy for the $2h$ shift. A past shift toward it would give a different pairing. In PL42 its width parameter is $h$ and the averaging width is $3h$, so for fixed physical $b$ the required $3000h\le k$ holds eventually. On energies above $E$ the norm cost is bounded by $2e^{-ajE}$. On $[e_0,E']$ the positive multiplier is at least $e^{-ajE'}(1-e^{-2ahe_0})$. This yields exactly the iterated limit in the text, including the strict upper margin.
* Lines 99–107. Uniform polynomial approximation at $e^{-x}=0$ with zero constant suffices for compact energy tests and the uniformly bounded vectors. Totality then kills the entire open positive spectral interval. A cutoff bit of weight $L^{-8}$ can dominate after $16\log L$ even though the weight vanishes. A common invariant factor changes the state space. Neither control supplies a counterexample within the specified Wilson action. The independent bits at energy $\mu$ have exact log heat $\lfloor L^3\rfloor\log(1+e^{-T\mu})$, giving the stated separation. Rejection costs assume the private conditional coins and fresh full paths. Identical copied rows are a control outside that hypothesis.

The [runner](rowcritic46.py) and [log](ROWCRITIC46.txt) test the conditional-law charge and exact integer polynomial cancellations, including a resonant translation that misses $-1$. No empirical inference or independent verification. Targeted search on skew torus reflection positivity and entropy found related geometry in Marek Biskup's [Reflection Positivity and Phase Transitions, §5.4](https://www.math.ucla.edu/~biskup/PDFs/private/2008-2010/Biskup-LNM08.pdf). No external inequality used. I did not obtain a saving of the full $x$ split. In particular ordinary torus diagonal reflection has a second-cut translation, so the coordinate reflection in (4) cannot simply be replaced by that diagonal reflection. Next test whether the long neutral heat forces the first branch of (3) or whether the remaining plane-to-plane dependence can be bounded without paying $\log Z_{2u}$ on every plane.
