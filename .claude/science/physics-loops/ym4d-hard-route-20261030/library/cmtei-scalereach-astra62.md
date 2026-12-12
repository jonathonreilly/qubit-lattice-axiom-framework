# Row 2268 · How far does the one-loop Wilson stiffness reach?

## GUIDE criteria fixed before reading computational results

**GUESSED, diagnostic model.** Write $s=\log r$ and $h=4/g^2$. Compare the one-loop curve $h_1(s)=\beta-g_1s$ with the scalar flow $dh/ds=-g_1-c/h$, starting at the same $\beta$. Take $B=100$. Use the conventional four-dimensional pure SU(2) two-loop coefficient for $c$, checking the convention against a primary source. This tests the proposal to propagate a bounded *additive* one-loop error by weak-coupling iteration. Whether this scalar flow describes the slab Hessian is a separate question.

- Run the comparison at bare stiffnesses $10^3,10^5,10^8$. Record $h_1-h$ when the model reaches $h=\beta/2$ and when it reaches $h=B$. Evaluate the hitting times by the separated flow equation to avoid constructing an exponentially large lattice.
- A deficit exceeding one stiffness unit before or at $h=B$, growing with $\beta$, flags the bounded-error iteration for a signed two-loop analysis. A deficit bounded at $h=\beta/2$ also leaves a fixed-fraction range worth testing. If the coefficient has the opposite sign, or the deficits stay small in both columns, this particular falsifier supplies no adverse sign evidence.
- Repeat with $c=0$. A nonzero deficit exceeding $10^{-9}$ in that control invalidates the computation. The GUIDE supplies no Wilson inequality, counterexample, or proof step.

The source revision for this probe is `fe1f8d0ba89a346ebf4b846df728d6b48fbf3d90`.

**CITED.** Jaffe and Witten ask for a nontrivial quantum Yang–Mills theory on $\mathbb R^4$ with a positive mass gap for each compact simple gauge group. This probe treats one lattice observable for SU(2). [Jaffe and Witten, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)

The repository-relative lane path is `.claude/science/physics-loops/ym4d-hard-route-20261030`. The local links carry repository-relative source paths in their titles. Numbered line references use this revision.

**CHECKED by the author, floating-point GUIDE.** The pure SU(2) coefficients in the length convention $dg/ds=b_0g^3+b_1g^5+\cdots$ give $g_1=8b_0=11/(3\pi^2)$, $c=32b_1=17/(3\pi^4)>0$. The primary calculation measures a first derivative at a nonzero background angle, varies both walls, and includes boundary improvement. Here the observable is a second derivative at the identity with one wall varied. I use the coefficients only in the diagnostic. [Narayanan and Wolff, eqs. (2.1)–(2.12)](https://arxiv.org/pdf/hep-lat/9502021) · [Ulli Wolff, eqs. (5)–(9)](https://arxiv.org/pdf/hep-lat/9411018)

| Bare $\beta$ | $h_1-h$ at $h=\beta/2$ | $h_1-h$ at $h=100$ | $c=0$, both columns |
|---:|---:|---:|---:|
| $10^3$ | 0.108514 | 0.360335 | 0 |
| $10^5$ | 0.108538 | 1.081422 | 0 |
| $10^8$ | 0.108538 | 2.163088 | 0 |

The fixed-$B$ column crossed the one-unit threshold. With $a=c/g_1$, separation of variables gives $g_1s=\beta-h-a\log[(\beta+a)/(h+a)]$. Thus each $h=100$ hit precedes the proposed upper endpoint. The half-bare column exceeds the eventual stiffness error budget of 0.01 and tends to $a\log2$. On a sufficiently short fixed fraction the model deficit can be arbitrarily small. The table was produced in the row's scratch directory with inherited niceness 15, background thread QoS, one BLAS/OpenMP thread and peak RSS 17,285,120 bytes. Author replay reproduced the CSV byte for byte. Simpson quadrature of $c/(g_1+c e^{-z})$ from $z=\log h$ to $z=\log\beta$ agreed with the listed calculation before rounding to within $2.7\times10^{-15}$ (peak RSS 18,071,552 bytes). The inherited niceness remained 15 when the sandbox rejected an additional increment. [Script](../ym4d-cmtei-scalereach/guide.py ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtei-scalereach/guide.py") · [Full output including hitting times](../ym4d-cmtei-scalereach/guide.csv ".claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtei-scalereach/guide.csv")

## Signed stiffness on a larger finite-volume range

**PROVED (author's analytic proof).** Let $m=3$ be the spatial dimension, $N=n^m$, and set

$$
 L_\beta=\log(2+\beta),\qquad T=\frac{r^4 N L_\beta}{\beta^{1/3}} .
$$

For the Wilson slab,

$$
 \left|H_r(n;\beta)-\beta-F_r(n)\right|\ \longrightarrow\ 0
 \qquad(\beta\to\infty,\ 1\le r\le n,\ T\to0).                 \tag{1}
$$

The convergence is uniform over any envelope $T\le t_\beta\to0$. In particular take

$$
 R_m(\beta)=\left\lfloor\left(\frac{\beta^{1/3}}{L_\beta^2}\right)^{1/(m+4)}\right\rfloor .
                                                                    \tag{2}
$$

All $r\le n\le R_3(\beta)$ satisfy (1) uniformly, including $r=n=R_3(\beta)$, of order $\beta^{1/21}/L_\beta^{2/7}$. The same proof gives (1)–(2) for compact U(1) and for $m=4$ with $N=n^4$. Constants can depend on these fixed dimensions. I take $\epsilon=1/100$, attained on (2) above an absolute, non-explicit $\beta_0$. This is a polynomial, spatially restricted extension. The requested domain allows arbitrarily large $n$ at *each* height.

### Electric energy controls the chart

Use the temporal frame based at the moving wall $t=r$, with the common right frame of the far-wall variables $w$ fixed by $w_o=1$. Write $b_i(t,x)=\exp u_i(t,x)$ for the interior links and $w_x=\exp\phi_x$ in principal logarithms. At zero source let $S=\sum_p(1-\operatorname{Re}U_p)$. A plaquette term is half a squared quaternion chord. In the harmonic lift the moving endpoint is $\exp(\delta_{i1}\theta X)$ and the interior links are right-translated by $\exp(\delta_{i1}t\theta X/r)$. Haar invariance gives $J=-\beta S'_0,\ K=\beta S''_0$ and $H=(r/N)(\mathbb E_\beta K-\mathbb E_\beta J^2)$. For SU(2) a colour rotation reversing $X$ gives zero mean score. For U(1) complex conjugation gives the same conclusion. At the flat point the magnetic plaquettes are identities for every $\theta$, consecutive interior electric forces cancel and the far-wall force sums a periodic difference to zero. Consequently the point is stationary for every small $\theta$. In particular $K(0)=\beta N/r$, and $J$ and $K-K(0)$ have zero constant and linear terms. Write $Q_J,Q_K$ for their respective quadratic terms. If $A$ is the positive rooted Hessian of $S$, the Gaussian here has covariance $A^{-1}/\beta$. Its Wick identity gives $F=(r/N)(\mathbb E_G Q_K-\mathbb E_G Q_J^2)$, including the mixed insertions. [Signed-susceptibility note, lines 14–34, 62](cmteh-signedsusc-opus.md#L14 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-signedsusc-opus.md:14") · [Physical Hessian and normalization, lines 19–50](cmte-slabkernel-astra62.md#L19 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-slabkernel-astra62.md:19")

Put $\xi=(u,\phi)$ and $E=|A^{1/2}\xi|$. The endpoint link at $t=0$ is $w_xw_{x+i}^{-1}$ and the zero-source endpoint at $r$ is 1. Cauchy–Schwarz along each electric column bounds the square of the chord from 1 to any entry by $2r$ times that column's energy. Thus the maximum interior chord is at most $C\sqrt{r S}$, the $\ell^2$ norm of all interior chords is at most $Cr\sqrt S$, and the $\ell^2$ norm of spatial differences of $w$ is at most $C\sqrt{rS}$.

For a scalar function $f$ on the torus, Fourier Cauchy–Schwarz bounds $|f_x-f_o|^2$ by $C\sum_{y,i}|f_{y+i}-f_y|^2$ uniformly in $n$. Indeed, with $u(p)=\sum_i|e^{ip_i}-1|^2$, the Fourier factor is at most $4N^{-1}\sum_{p\ne0}u(p)^{-1}$. A folded index shell of radius $j$ has $O(j^{m-1})$ points and $u(p)\ge c j^2/n^2$. Summation gives a uniform bound for $m>2$. Apply this to the real components of $w$, including for U(1). All principal logarithms have norm at most $C\sqrt{r S}$ by the chord-to-angle bound. In a fixed small chart the log is Lipschitz, hence $\|\nabla\phi\|_2\le C\sqrt{rS}$ there. The linear column argument with endpoint $\phi_x-\phi_{x+i}$ gives, on the whole tangent space,

$$
 \|\xi\|_\infty\le C\sqrt r\, E,\qquad
 \|u\|_2+\|\nabla\phi\|_2\le Cr E .                             \tag{3}
$$

Here $\|\xi\|_\infty$ is the largest slot length. Vanishing $E$ forces every slot to vanish after rooting, proving positivity. The same bound on point evaluation gives Gaussian coordinate $L^p$ norms at most $C_p\sqrt{r/\beta}$ at every fixed $p$. [Related fixed-height energy comparison, lines 57–75](cmtei-widestiffness-astra62.md#L57 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-widestiffness-astra62.md:57")

### Comparing the two measures

Set $M=rN$. Collect the plaquette chords into a real vector $P(\xi)$, so that $S=\|P(\xi)\|_2^2/2$ and $\|DP(0)\xi\|_2=E$. On a small chart,

$$
 \|P(\xi)-DP(0)\xi\|_2
 \le C\|\xi\|_\infty\big(\|u\|_2+\|\nabla\phi\|_2\big).          \tag{3a}
$$

Indeed, each interior plaquette is a word of bounded length with bounded second derivatives, and each link occurs a bounded number of times. For the endpoint chord use
$(e^{\phi_x}-e^{\phi_y})e^{-\phi_y}$. Integrating the derivative of the exponential along the segment from $\phi_y$ to $\phi_x$ gives $\phi_x-\phi_y$ with error $O(\|\phi\|_\infty|\phi_x-\phi_y|)$. Multiplication by the incident interior link adds at most $C\|\xi\|_\infty$ times the link and difference lengths to the error. Squaring and summing the resulting local bounds proves (3a), also for $r=1$.

Fix a sufficiently large absolute $D$ and put $q=D\sqrt{ML_\beta/\beta}$. Work with $T\le1$. Then $r^{3/2}q=D\sqrt{T}\,\beta^{-1/3}\to0$. On $\mathcal B=\{E\le q\}$, (3) and (3a) imply $|S-E^2/2|\le C r^{3/2} E^3$. Conversely $S\le c q^2$ implies $E\le q$ for sufficiently small absolute $c>0$. To see this, the group chord estimates put the field in the small chart and give $\|\xi\|_\infty\le C\sqrt{rS}$ and $\|u\|_2+\|\nabla\phi\|_2\le Cr\sqrt S$. Now (3a) gives $E\le\sqrt{2S}+C r^{3/2}S$. This direction controls configurations outside the chart as well.

The group partition is at least $\exp(-CML_\beta)$ by restricting each of its $O(M)$ free slots to a ball of radius $\beta^{-1/2}$. Each Haar ball costs at most $C L_\beta$ in the negative log of its mass, and $\beta S=O(M)$ there. Therefore $\mathbb P_\beta(\mathcal B^c)\le\exp(CML_\beta-c\beta q^2)$. Under the Gaussian, $\beta E^2$ is a sum of $O(M)$ independent squared standard normal variables, so $\mathbb P_G(\mathcal B^c)\le\exp(CM-c'\beta q^2)$ by its exponential moment. Increasing $D$ makes both probabilities $O(\beta^{-p})$ for any prescribed fixed $p$.

The log Haar density relative to its value at zero costs $O(\sum_j|\xi_j|^2)$ on $\mathcal B$. The bulk sum is bounded by $Cr^2 E^2$ and the wall sum by $CNr E^2$, so their sum is $O(ME^2)$ for $n\ge r$. On $\mathcal B$ the unnormalized log density ratio, up to its constant, is bounded in absolute value by

$$
 \eta=C(\beta r^{3/2}q^3+M q^2),\qquad
 r^3\eta\le C_D\left(T^{3/2}+T M/\beta^{2/3}\right).            \tag{4}
$$

Here $M\le\beta^{1/3}$ when $T\le1$. Conditioning both laws on $\mathcal B$ puts their density ratio between $e^{-2\eta}$ and $e^{2\eta}$. The bound multiplies the Gaussian moment of the *whole squared score*, which preserves its off-site signs.

### Size of the score that multiplies the comparison error

At zero source, after the linear change from the rooted section to the mean-zero wall section, decompose each interior tangent link as $Y_i(t)=v_i(t)+(1-t/r)(1-T_i)\phi$, where $T_i$ is a spatial shift and $v$ has zero endpoints. At momentum $p$, set $a_i=e^{ip_i}-1,\ u(p)=a^*a$. The Gaussian energy splits by the telescoping time cross term and zero curl of a gradient. The wall precision is $u(p)/r$ at $p\ne0$, and the interior time-sine block is $(\lambda_j+u(p))I-aa^*$ with $\lambda_j=4\sin^2(\pi j/(2r))$, $1\le j<r$. At $p=0$ omit the constant wall spin only. Rooting and subtracting the spatial mean give linear sections of the same common-frame quotient. Stationarity makes the Hessian and its source derivatives forms on that quotient. [Mode derivation and twist derivatives, lines 21–50](cmte-slabkernel-astra62.md#L21 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-slabkernel-astra62.md:21")

In unit Gaussian coordinates the evaluation map to all $Y(t)$ at a momentum has Hilbert–Schmidt norm at most $Cr$. For $v$ its squared norm is bounded by $C\sum_j\lambda_j^{-1}\le Cr^2$, by the sine chord bound. For the wall interpolation one sums $r(1-t/r)^2$, since the difference costs $\sqrt{u(p)}$. The flat curl composed with this map has operator norm at most one by its contribution to the energy. The magnetic derivative of the quadratic energy pairs that curl with the differentiated curl, whose Hilbert–Schmidt norm is at most $Cr$ since the angle speeds are bounded. The interior electric bracket pairs adjacent $Y$'s with coefficient $O(1/r)$, costing at most $Cr$ in Hilbert–Schmidt norm. The endpoint bracket is $r^{-1}(\operatorname{ad}X\,\phi,T_1\phi)$. Symmetrizing the shift against the skew colour matrix costs $|\sin p_1|$. Thus its whitened norm is at most $C|\sin p_1|/u(p)\le C/\sqrt{u(p)}$. These are the first derivatives of the quadratic energy. They follow by differentiating the magnetic covariant curl and the real trace of the electric word $e^{-Y(t)}e^{Y(t+1)}e^{\delta_{i1}\theta X/r}$, including the quadratic bracket in the endpoint word $w_xw_{x+i}^{-1}$. At $p=0$ the bound $Cr$ suffices. [Explicit quadratic form, lines 23–32, and separate norm calculation, lines 101–105](cmte-slabkernel-astra62.md#L23 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-slabkernel-astra62.md:23")

Consequently $\sum_p\|\widehat B(p)\|_{\rm HS}^2\le C(r^2 N+\sum_{p\ne0}1/u(p))\le Cr^2N$, where $\widehat B=A^{-1/2}A'_0A^{-1/2}$. Gaussian pairing of the centred quadratic gives $\|Q_J\|_{G,2}\le Cr\sqrt N$. Local second derivatives and (3) give $\|Q_K\|_{G,1}\le CMr$. Thus $(r/N)(\mathbb E_G|Q_K|+\mathbb E_G Q_J^2)\le Cr^3$. One can check the score estimate separately in four dimensions using $(r/N)\mathbb E_G Q_J^2=(r/N)\mathbb E_G Q_K-F_r(n)$ and the cited bound $|F_r(n)+g_1\log r|\le C_{\rm W}$. The proof above also covers five dimensions without using this four-dimensional logarithm. [Gaussian bound, lines 109–116](cmte-slabkernel-astra62.md#L109 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-slabkernel-astra62.md:109")

For the replacement of the group insertions, their local third derivatives with the factor $\beta$ removed are bounded on the chart, since the words have bounded length and all lift speeds are at most one. Taylor expansion, Minkowski's inequality and the one-slot Gaussian sixth moments from (3) give

$$
 \|(J-Q_J)1_{\mathcal B}\|_{G,2}
 + \|(K-K(0)-Q_K)1_{\mathcal B}\|_{G,1}
 \le d_\beta=C M r^{3/2}/\sqrt\beta .                            \tag{5}
$$

Only the sum of the linear Taylor terms has to vanish. In the curvature, the cost of (5) is bounded by $C(r/N)d_\beta(1+r\sqrt N+d_\beta)$ using Cauchy–Schwarz on the score square. For uniformity under (1), use $d_\beta=CT/(r^{3/2} L_\beta\beta^{1/6})$, and $(r/N)r\sqrt N\,d_\beta\le C T^{3/2}$. The cost of replacing the conditional densities is $O(r^3\eta)$ plus $O(\eta)$ times the Taylor cost. Both laws' exterior contributions are $o(1)$. Indeed $|J|+|K|\le C\beta M$ on the group, and the Gaussian quadratics have each fixed moment norm at most $C_p Mr$ by (3) and their local coefficients. With $M\le\beta^{1/3}$, a fixed choice of the tail power above absorbs these factors by Cauchy–Schwarz. Subtract $K(0)$ exactly before comparing expectations. Since $r/N\le1$ and $e^{2\eta}$ is bounded for $T\le1$, these estimates give $|H-\beta-F|\le C(T^{3/2}+T\beta^{-1/6}+\beta^{-1})$ for all sufficiently large $\beta$ and $T\le1$, on taking a sufficiently large fixed tail power. This proves (1). Finally $r^4 n^m\le n^{m+4}$ gives $T\le 1/L_\beta$ on (2). No lattice sum was numerically evaluated for the proof.

## The first height with unrestricted side

Take $r_+=\lfloor\beta^{1/400}\rfloor+1$. This height is in the requested interval for all sufficiently large $\beta$. Equation (1) applies to some sides at $r_+$. When the lower endpoint is an integer, its unrestricted-side estimate is also open. The first missing quantifier strictly above that endpoint is **every** $n\ge r_+$. The following two tests distinguish a false auxiliary estimate from the open stiffness inequality.

**PROVED (Wilson probability of the global chart).** Fix an interior layer and one spatial direction, with $r\ge2,\ n\ge3$. Conditional on all other framed links and wall frames, one link occurs in at most $D_m=2m$ plaquettes. Its conditional density relative to Haar is bounded below by $e^{-2D_m\beta}$, since every half-trace lies between $-1$ and 1. Let $a>0$ be the Haar probability of distance at least one radian from 1. Successive conditioning, without any independence assumption, gives

$$
 \mathbb P_\beta(\text{every one of these }N\text{ links is within one radian of }1)
 \le (1-a e^{-2D_m\beta})^N .                                    \tag{6}
$$

At $r=r_+$, $n=\lceil e^{(2D_m+1)\beta}\rceil$, the right side tends to zero. The small chart used for the one-block density comparison is contained in this event. On this admissible sequence its complement has Wilson probability tending to one. Thus the complement estimate really fails for the Wilson **chart event**. Equation (6) places no sign on the curvature.

**PROVED (a height obstruction even on the cube).** In the rooted tangent Gaussian the component of $\phi_{o+e_i}$ along a unit colour has variance

$$
 \frac{r}{\beta N}\sum_{p\ne0}\frac{|a_i(p)|^2}{u(p)}
     =\frac{r}{m\beta}(1-N^{-1}).                                \tag{7}
$$

Indeed this is a nearest-neighbour difference in the mean-zero section. The summands add to one when summed over directions, and the cubic torus permutes those directions. In the rooted Wilson chart the same component of the principal log belongs to $[-\pi,\pi]$ with probability one. At $r=\lceil\beta\log(2+\beta)\rceil$ the Gaussian probability of this interval tends to zero uniformly in $n\ge r$, since a centred normal density is at most the inverse of its standard deviation times $1/\sqrt{2\pi}$. The total variation distance on a *single component* tends to one, also at $n=r$. A different gauge or a comparison confined to gauge-invariant derivatives could evade (7).

### The signed estimate left after integrating the interior

**PROVED (identity and size of its Gaussian wall term).** In the harmonic lift set $j_\beta(w)=\mathbb E_\beta[J\mid w]$. Define

$$
\begin{split}
 C_r&=\frac rN\{\mathbb E_\beta[K-K(0)]-\mathbb E_G Q_K\},\\
 D_r&=\frac rN\{\mathbb E_\beta\operatorname{Var}_\beta(J\mid w)
               -\mathbb E_G\operatorname{Var}_G(Q_J\mid\phi)\},\\
 I_n&=\frac1N\sum_{p\ne0}\frac{\sin^2p_1}{u(p)^2}.
\end{split}
$$

In $\mathbb E_G[Q_J\mid\phi]$, the term with two interior $v$'s has constant expectation and the mixed term has zero expectation. In the pure wall term the magnetic curl of the interpolated gradient vanishes. Adjacent interpolated electric gradients are parallel and their bracket vanishes. The endpoint bracket from the Hessian remains. For SU(2) the eigenvalues of $\operatorname{ad}X$ on complexified colour are $0,\pm2i$, by quaternion multiplication. The two nonzero whitened wall eigenvalues are opposite, of magnitude $2|\sin p_1|/u(p)$. Pairing the centred Gaussian square gives

$$
 \frac rN\operatorname{Var}_G(\mathbb E_G[Q_J\mid\phi])=4r I_n .
$$

The low-momentum part of $I_n$ in $|p|\le\delta$ is $O(\delta)$ in three spatial dimensions by the same shell sum as in (3). Away from zero it is a Riemann sum. Its limit is finite and strictly positive since the integrand is positive on an open set. Thus even at $r_+$, omitting the conditional-mean variance on the Gaussian side changes the answer by order $r_+$, uniformly for $n\ge r_+$ as $\beta\to\infty$. [Wall insertion and separate position-space check, lines 29–45, 381–396](cmtei-widestiffness-astra62.md#L29 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-widestiffness-astra62.md:29")

**First unproved Wilson estimate.** At $r=r_+$ the floor with $\epsilon=1/100$ requires

$$
 \boxed{\quad
 \frac rN\operatorname{Var}_{\beta,w} j_\beta(w)-4r I_n
     \ \le\ \frac1{100}+C_r-D_r
 \quad\text{for every }n\ge r .\quad}                            \tag{8}
$$

Integrating the interior links gives the marginal law of the far-wall frames. The outer Wilson variance in (8) is taken under that law. The law of total variance and the contact identity show that left minus right in (8) equals $\beta+F_r-H_r-1/100$. This identifies the sign and the required accuracy. Estimating this combination is the remaining problem. In particular taking absolute values of the two variances separately costs order $r$ already on the Gaussian side.

Equivalently, in the corrected-score notation of row 2246, $J+\delta_\beta V_r=\sum_x A_x$, $\xi_r=r\sum_y[\operatorname{Cov}_\beta(A_0,A_y)-\operatorname{Cov}_G(A_0^{(2)},A_y^{(2)})]$, and $H_r=\beta+F_r+b_r-\xi_r$. The precise one-sided budget is $\xi_r\le b_r+1/100$. The available all-$n$ bound $|b_r|\le20/K_r$ has the height hypothesis $r\le\beta^{1/(2\cdot10^9)}$, which excludes $r_+$. A proof can bound the combination in (8) directly. A split proof must also pay for its contact or local remainder. [Row 2226, lines 39–48, 187–193, 203–228](cmteg-longstep-astra62.md#L203 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-longstep-astra62.md:203") · [Row 2246, lines 97–107](cmteh-signedsusc-opus.md#L97 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-signedsusc-opus.md:97")

## What happens under repeated scale changes

**PROVED (conditional test of the target, already within weak coupling).** Suppose there is a differentiable decreasing stiffness $x(s)$ with $x(0)=\beta+O(1)$, satisfying, uniformly down to $x=\sqrt\beta$,

$$
 -x'(s)=g_1+c/x+O(x^{-2}),\qquad c>0 .
$$

Suppose the cube observable satisfies $H_{\lfloor e^s\rfloor}(\lfloor e^s\rfloor;\beta)=x(s)+O(1)$ there, with constants independent of $\beta,s$. Under **both hypotheses** the proposed lower bound fails on cubes for every fixed $B,\epsilon$. Inverting the differential equation gives $ds/d(-x)=1/g_1-c/(g_1^2x)+O(x^{-2})$, with uniform remainder for sufficiently large $\beta$. Integration to $x=\sqrt\beta$ gives the hitting time $s_\beta$ satisfying

$$
 g_1s_\beta=\beta-\sqrt\beta-\frac{c}{2g_1}\log\beta+O(1).
$$

Take $r=n=\lfloor e^{s_\beta}\rfloor$, so $\log r=s_\beta+o(1)$. Both height restrictions in the question hold for large $\beta$, including $\log r\le(\beta-100)/g_1$. Using the finite-box Gaussian estimate $F_r(r)=-g_1\log r+O(1)$ yields

$$
 \beta+F_r(r)-H_r(r;\beta)=\frac{c}{2g_1}\log\beta+O(1).
$$

In particular a bounded change of scheme or finite shape constant cannot absorb the drift in these hypotheses. Only the integration and implication are proved here. The one-wall matching and a uniform flow with this coefficient and remainder for the physical theory are open inputs. Perturbative coefficients at fixed volume do not justify integrating a truncated differential equation for this many scales. [Uniform Gaussian estimate, lines 109–116, 147–174](cmte-slabkernel-astra62.md#L109 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-slabkernel-astra62.md:109") · [Wolff, eqs. (5)–(9), for the different boundary observable](https://arxiv.org/pdf/hep-lat/9411018)

**PROVED (budget for a shorter exponential range, conditional).** Write $e_t(n)=H_t(n)-\beta-F_t(n)$. One sufficient local estimate is

$$
 |e_u(n)-e_t(n)|\le C/\beta,\qquad t\le u\le 2t,\quad n\ge u
                                                                    \tag{9}
$$

for integers $t,u$ on a weak prefix $r_+\le t\le u\le e^{a_0\beta}$ with some $a_0>0,\ C>0$. If also $\sup_{n\ge r_+}|e_{r_+}(n)|\le\epsilon/2$, (9) would prove $|e_r(n)|\le\epsilon$ for every $r_+\le r\le e^{a\beta},\ n\ge r$, for all sufficiently large $\beta$ and $0<a<\min(a_0,\epsilon\log 2/(2C))$. Indeed, double $t$ from $r_+$ at fixed $n$, ending with one possibly shorter step. The sum costs at most $C(1+\log(r/r_+)/\log2)/\beta$. Both the unrestricted start and the first instance $r_+\to2r_+$ of (9) remain unproved. The finite-volume result gives neither of those uniform estimates. No positive $a$ is claimed for the Wilson measure.

**PROVED (decrement over the additional heights, using the CITED Gaussian estimate).** Set $n=R_3(\beta)$ and compare the heights $r_+$ and $n$ on that same torus. They both satisfy (2) for sufficiently large $\beta$. Applying (1) at the two ends gives

$$
 H_{r_+}(n;\beta)-H_n(n;\beta)
   =F_{r_+}(n)-F_n(n)+o(1)
   =g_1\log(n/r_+)+O(1).
$$

The last equality uses the uniform bounded remainder in the Gaussian logarithm. The stiffness loss over the additional range therefore diverges. At its upper end $H_n(n;\beta)=\beta-g_1\log n+O(1)$ and $H_n(n;\beta)/\beta\to1$. [Gaussian estimate (7), lines 109–116](cmte-slabkernel-astra62.md#L109 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-slabkernel-astra62.md:109")

**PROVED (two heights and the tolerance, using the CITED Gaussian limit).** On (2), at fixed $\beta,n$, the two-sided result gives

$$
 H_d-H_{64d}\ \ge\ F_d-F_{64d}-2/100\qquad(64d\le n).
$$

The cost is paid only at the endpoints. A lower bound at both heights alone gives no upper bound on the stiffness being subtracted. For the direct comparison, the row's wide-aspect Gaussian limit $g_1\log64$ has margin $g_1(\log64)/3-1/50$ above $\kappa\log64$, exceeding $2/100$ by the slope bound at row 2246, line 92. The tolerance therefore preserves a proved positive margin for sufficiently large $d,n/(64d)$, using the cited Gaussian limit. In the smaller range where the row's trial-field estimate (A) also applies, its literal sufficient condition (O) follows if the Gaussian margin exceeds $40/K_d+40/K_{64d}+2/100$. The reported limiting cube margin of about $0.0843$ exceeds $2/100$ numerically. A uniform certified ratio-64 Gaussian margin at intermediate and cube-ending aspects remains open. A local two-height decrement can also survive an accumulated deficit. Indeed the diagnostic flow satisfies $h(s)-h(s+\log64)=g_1\log64+c\int_s^{s+\log64}dt/h(t)$. [Row 2246, lines 68–93](cmteh-signedsusc-opus.md#L68 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-signedsusc-opus.md:68") · [Joint wide-aspect limit, lines 225–228](cmte-slabkernel-astra62.md#L225 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-slabkernel-astra62.md:225")

## Tests

- **T1, four-dimensional U(1) — PROVED on (1).** Complex conjugation reverses the source. In the harmonic lift magnetic phases cancel and each selected electric angle shifts by $\theta/r$. The quadratic Maxwell score is zero, while the Wilson cosine changes the electric Hessian to second order in $\theta$. Thus $F^{U(1)}=-(2rN)^{-1}\operatorname{Tr}(A^{-1}A_{E,1})$, with $0\le A_{E,1}\le A$. The normal space has at most $3rN$ scalar dimensions. Hence $\beta-3/2-o(1)\le H^{U(1)}\le\beta+o(1)$ on the proved window. This is a bound on the compact interacting measure there, including its contact term. [Abelian determinant, lines 356–365](cmte-slabkernel-astra62.md#L356 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-slabkernel-astra62.md:356")
- **T2, five-dimensional SU(2) — PROVED on (1) using the CITED Gaussian asymptotic.** Use $m=4,\ N=n^4$ in the proof. The bulk Gaussian integrand has order $|p|^{-3}$ in four spatial momentum dimensions, integrable at zero. The cited finite-slab estimate bounds the end and quadrature errors by $O((1+\log r)/r)$ for $n\ge r$, including the zero sector $O(r^3/n^4)$. There is a common limiting contact. For fixed step ratio $s$ and $d\to\infty$, $H_d(n)-H_{sd}(n)\to0$ whenever $sd\le n$ and $T(\beta,sd,n)\to0$, with the $r/n^4$ normalization. A finite-spacing increment can be nonzero. The four-dimensional model coefficient $c$ was not used in this test. [Five-dimensional estimate, line 367](cmte-slabkernel-astra62.md#L367 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-slabkernel-astra62.md:367") · [F3 test, lines 33–37](cmteg-longstep-astra62.md#L33 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-longstep-astra62.md:33")
- **T3, coexistence twins — CITED scope test.** Row 1948 constructs a weight $e^{bx+JV_p(x)}$ matching an arbitrary finite set of Wilson log modes. Row 1953 uses a mixture of two exponentials at coexistence with prescribed, arbitrarily large head slope. The estimate (1) uses the exact Wilson chord-squared action and its angle derivatives. Neither matching finitely many modes nor prescribing a large head implies those identities. We make no stiffness or phase-separation claim for the twins. In particular weak bare head size alone would not exclude the second construction. [Row 1948, lines 231–265, 341–399](gap-select-astra62.md#L231 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-select-astra62.md:231") · [Row 1953, lines 19–39, 173–202](gap-wpar-astra62.md#L19 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-wpar-astra62.md:19")

## No-Go Discipline Gate

**N1 and N4. Methods examined and the observable each controls.** The conclusions below concern the indicated estimates.

| Route | What the check gives | First missing input for this slab |
|---|---|---|
| Flat-saddle Laplace comparison, attempted | PROVED (1) with a score-square comparison cost of $O(r^3\eta)$. | A high-probability single chart fails by (6) at $r_+$ for admissible sides and by (7) on much taller cubes. A local comparison still has to sum its signed errors. |
| Spatial blocks and pressure, attempted | PROVED test of the inference. The even $2\pi/n$-periodic pressure perturbation $f(\theta)=\lambda(1-\cos n\theta)/(rn^2)$, $\lambda>0$, has supremum $2\lambda/(rn^2)$ and $r f''(0)=\lambda$. Even its partition multiplier $e^{-Nf}$ has nonnegative circle Fourier coefficients, by expanding the exponentials of $e^{\pm in\theta}$. | A uniform real pressure error larger than this scale can miss the required curvature. The multiplier is a test function. The actual Wilson block estimate differentiates an auxiliary tilt once. The bound leaves the signed sum of cross-block covariances open. [Row 2226, lines 117–142, 165–193, 217–228](cmteg-longstep-astra62.md#L217 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-longstep-astra62.md:217") |
| Conditioning the interior, attempted | PROVED the reduction to (8), including the explicit positive $4rI_n$ before subtraction. In a spatial decomposition, the conditional block means likewise have a joint variance on the remaining boundaries. | A signed estimate under the actual marginal of the wall or block boundaries. Fixed flat-pin estimates do not apply to that marginal. [Row 2246, lines 97–107](cmteh-signedsusc-opus.md#L97 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-signedsusc-opus.md:97") |
| Exact blocking and the gradient estimate, checked against row 2189 | CITED. At $y_{1770}=2^{2^{41}}$ (bare coefficient $4y_{1770}$) the gradient estimate covers $2^{36}$ exact seven-path blockings. It controls an integrated squared first derivative on a specific finite tower. The note exhibits a quadratic return with zero drift in the leading coefficient. | Its own (2189.12) still needs a signed small-momentum variance difference under a *fixed-output* law. There is also no identification of that derivative with $H$ in (8). [Row 2189, lines 467–495, 529–558, 567–593](gap-wpar-astra62.md#L529 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-wpar-astra62.md:529") |
| Background-field RG, checked against the primary statements | CITED. Bałaban's small-field theorem assumes weak effective couplings and uses the minimizing regular background. The full density includes boundary and large-field terms. The final stability theorem states the weak-coupling-sequence hypothesis explicitly. The Sussman–Alpoge account sums histories. Its (RF10) concerns the reference coefficients $b_l^0$, and (RF23) for a formed weak prefix retains $\sum(b_l-b_l^0)$. [Bałaban, CMP 109, Thm. 1 and (1.1)–(1.4)](https://doi.org/10.1007/BF01215223) · [CMP 119, (2.19)–(2.23)](https://doi.org/10.1007/BF01217741) · [CMP 122, p. 355, Thm. 1](https://doi.org/10.1007/BF01238433) | Already for a single blocked slab one needs the two angle derivatives of the *matched one-wall partition* after integrating boundary fields, cutoffs and histories. A bounded error on a bulk head or an integrated density does not evaluate that response. For iteration the differences then need the appropriate cumulative error budget. [Release outline, RF10](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L20348-L20363) · [RF23](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L20760-L20779) · [Representation theorem, CA-I](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L61095-L61126) |
| Strong-side cluster expansion, checked against row 2194 | CITED. The rooted Kotecký–Preiss bound applies on even rectangular tori to a single-scale density with a small Wilson head and connected potentials small in supremum over the full group product. | Exhibiting such a density for an actual blocked marginal, together with its wall insertions and scalar normalization. An order-one value of a single stiffness would not itself verify the hypotheses. [Row 2194, lines 15–34, 44–61, 173–195](gap-effkp-astra62.md#L25 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-effkp-astra62.md:25") |

**N2–N3. Dependencies and assumptions.** The single-height target is exactly (8). Chart exclusion, pressure accuracy and the conditional variance are tests of particular ways to reach it. No independence among these obstacles is required. Iteration adds control of the change with height. The model-to-Wilson matching, the cumulative two-loop remainder and the ratio-64 Gaussian margin at all aspects are open wherever used hypothetically. The finite-volume theorem uses none of them.

**N5–N6. Range of the evidence.** The genuine measure-level failures concern a global chart and a single unwrapped Gaussian coordinate. The Gaussian wall calculation determines a conditional variance at all sides. The cancellation with the other Wilson terms is open outside (1). The positive interacting lemma reaches the named height $R_3(\beta)$ on the cube, beyond $\beta^{1/400}$, and also applies to the anisotropic boxes specified by $T$. Its logarithmic reach is $O(\log\beta)$.

**N7–N8. ARGUED alternative and CITED prior comparison.** A gauge-covariant local blocking with one and two wall insertions could track $C_r-D_r$ and the wall-field variance together. A single step would need to control the change of the *subtracted* response under the same physical boundary tilt, through integrations over the actual coarse fields. The fixed-height all-side contact comparison and the paid rough-cut contribution of row 2275 give reasons to try this. They leave its smooth-cut signed covariance open. Row 2246 already identified the zero-momentum residual. Equation (1) extends the finite window. Equations (6)–(8) identify a false global-chart premise and the size of a term a replacement must retain. There is no theorem here excluding a multiscale proof. Under rule 13 this is a K3 failure of the global-chart method for the target. There is a named-scale finite-box lemma. The all-side scale crossing recorded for this round is unsuccessful. [Row 2275, lines 141–150, 221–239, 292–310, 368–379](cmtei-widestiffness-astra62.md#L221 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtei-widestiffness-astra62.md:221") · [Rule 13(c), (g)](../FINISH.md#L70 ".claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md:70")

**Verification.** The proofs of (1)–(7), the reduction to (8) and the conditional implications are analytic. The Wilson inequalities (8)–(9) remain open in their stated unrestricted ranges. No enumeration, numerical lattice determinant, finite certificate or GUIDE value is a premise. The row's new statements received no independent review and no Lean kernel check. The designated remote memory preflight was denied before launch. No Lean job ran and there is no new axiom output. Row 2246's earlier kernel receipt covers its listed arithmetic only. [Prior receipt and theorem scopes, lines 120–138](cmteh-signedsusc-opus.md#L120 ".claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-signedsusc-opus.md:120")

RESULT: PROVED by hand the two-sided Wilson comparison with error tending to zero whenever $r^4 n^3\log(2+\beta)=o(\beta^{1/3})$, including $r=n=R_3(\beta)$ in (2), with tolerance $1/100$ for sufficiently large $\beta$. PROVED failure of the global-chart premise on allowed volumes. The unrestricted signed bound for $B=100$ remains open, including on any nonpolynomial height range and at the crossing to fixed stiffness. The first unproved step is (8) at $r=\lfloor\beta^{1/400}\rfloor+1$ for every $n\ge r$, equivalently $\xi_r-b_r\le1/100$. The two-loop drift gives a conditional obstruction, with no Wilson counterexample established.
