# GP274. One randomized reading with controlled cancellation at every delay

29 December 2026 UTC. Exploratory argument on the [HM273 §§1–2](match273.md) matched subspace including its [AP233 §1](pins233.md) bounds. [Exact controls](match274.py). The extra randomness specifies a measurement, with no change of dynamics. All claims on this subspace are conditional on the history, limit and reconstruction inputs there.

## 1. A bounded reading

Use [UV235](outside235.md)'s four-dimensional isotropic Wilson SU(2) law at its chosen $x_N$, probability Haar, face cost $x_N(1-\operatorname{Tr}U_p/2)$ once per positive square, no selection. Use stationary time at fixed spatial side with both spatial halves, integrated time links and each cylinder's own Perron divisor. Send space to infinity through multiples of eight at each depth. Fix the ancillary history and the single HM273 joint depth subsequence **before** the randomness below.

Take countably many real continuous separately gauge invariant output cylinder tests $f_i$ bounded by one with dense linear span on each finite list. Include the products on independent histories of the same field, integer spatial translates, offsets, smears and rounded shifts of HM273. Use positive time margins for the whole backward neighborhoods. Include a total list of the buffered generators. Other words may be moved into the future for the static test. Write $F_i$ for conditional readings given the field and $H_i$ for the joint limiting variables from the conditional means of these readings on translation invariants at each cutoff. Let $v_i$ denote the centered buffered vectors. A scalar constant together with the $v_i$ spans densely. Choose integers $d_i\ge i$ bounding physical support diameter in a cube, number of output links, level and number of histories, with slack. This is required eventually at each fixed $i$.

Let $p_i=2^{-i}\exp(-e^{d_i})$. Choose independent standard real Gaussians $a_i$ once, and $B=1+\sum 2^{-i}|a_i|<\infty$ almost surely. At truncation $K$ choose test $i$ with probability $p_i|a_i|/B$ for $d_i\le K$. Use the remaining probability to idle. On selection draw its histories and a sign of conditional mean $\operatorname{sgn}(a_i) f_i$, otherwise a fair sign. Use fresh choices, histories and coins at each site and on both reflected halves. Use the **same** $a,B$ across those draws and across field replicas. Center at fixed $a$, since center variation between seeds could invent a static sector. The conditional raw mean is
$$
              S_K=B^{-1}\sum_{d_i\le K}p_i a_i F_i .
$$
The absolute tail costs at most $\exp(-e^K)$ and at most twice this after centering in buffered norm by contraction. Thus $v=\sum p_i a_i v_i/B$ exists and requires no domain assertion for the generator. For implementation truncate the denominator also at $i=J$, with error $O_a(2^{-J/2})$ almost surely by summability of $\sum2^{-i/2}|a_i|$.

## 2. Every wait on the matched space

Let $\mathsf H$ generate physical time on this match and choose $P=I$ or $P=\mathbf1_{(0,\infty)}(\mathsf H)$. Put
$$
 L(t)=\sum_i p_i^2\|P e^{-t\mathsf H/2}v_i\|^2,\qquad
 R(t)=\|P e^{-t\mathsf H/2}v\|^2 .
$$
Except for a null set of seeds, simultaneously for both choices and **all** $t\ge0$ with $L(t)>0$,
$$
 \frac{c_a L(t)}{(1+|\log L(t)|)^4}
         \le R(t)\le C_a L(t)(1+|\log L(t)|)^2 .                    \tag{1}
$$
At each fixed such time the random variable $B^2R/L$ has law $\sum_j\lambda_j g_j^2$ with independent standard normals, $\lambda_j\ge0$, $\sum\lambda_j=1$, by diagonalizing the real trace class covariance. Its mean is one. Its Laplace transform is at most $(1+2s)^{-1/2}$ for $s>0$ by multiplying the factors, so its lower tail at $x>0$ is at most $\sqrt{ex}$ by taking $s=1/(2x)$. For each $j\ge0$ take the two endpoints of the nonempty interval where $2^{-j-1}\le L(t)\le2^{-j}$, including infinity by strong convergence when applicable. The failure probabilities at thresholds $(j+1)^{-4}$ and $(j+1)^2$ are summable by the lower bound on survival and Markov. Almost surely only finitely many fail and all the ratios tested are strictly positive and finite. Monotonicity of each return and the factor two on each interval prove (1), adjusting constants. Here $L\le1$ by raw norm contraction.

More precisely $\nu=\sum p_i^2\langle v_i,E_{\mathsf H}(\cdot)v_i\rangle$ is equivalent to the spectral measure of $v$ almost surely. Indeed the matrix of densities of $p_i p_j\langle v_i,E_{\mathsf H}(\cdot)v_j\rangle$ relative to $\nu$ is positive with trace one almost everywhere by countable tests. Use the real part for real coefficients. The positive square root gives measurable Gram vectors $u_i$ with $\sum\|u_i\|^2=1$. The squared norm of $\sum a_i u_i$ gives the density of the measure of $Bv$, by convergence in second norm over seed and $\nu$, hence first norm of squares. At almost every energy this norm is positive for almost every seed by the same Gaussian argument. Fubini gives the assertion. Any spectral projection null on every $v_i$ kills the centered matched space by totality. This controls spectral support, not cyclic multiplicity.

For $P=I$ write $g$ for the bottom on the nonempty complement of the constant. For integral $t\to\infty$,
$$
                 R(t+1)/R(t)\longrightarrow e^{-g}.                 \tag{2}
$$
This follows by concentrating the exponentially reweighted finite measure at its lower edge, using its positive mass below $g+\epsilon$ for every $\epsilon>0$. It includes $g=0$ whether there is an extra static vector or arbitrarily slow positive spectrum. A strict upper below one even on an unbounded subsequence of the ratios would give a gap and simplicity on this subspace. The corresponding estimate on every surviving vector then follows by spectral projection. No such upper is proved.

The same ratio limit uses $S_{K(t)}$ for each return with $K(t)=\lceil2\log(t+2)\rceil$. Its absolute error is $O(\exp(-(t+2)^2))$ by contraction. This is negligible relative to (1) since $L(t)\ge c e^{-Et}$ for some finite $E$ by nonemptiness. Take depth first for each $t$. For the positive part alone one can instead difference the centered returns at $t,t+1$ and use the argument with $(1-e^{-\mathsf H})^{1/2}v_i$. Neither reading requires a simultaneous growing-time cutoff limit. The word truncation has logarithmic support width and index count. Sampling accuracy can remain exponentially expensive. For instance an unbiased centered reading is half the product of differences of two independent field pairs of reflected signs, each pair sharing its field. Its absolute value is at most two, so $4/(\epsilon^2\eta)$ independent trials rounded up suffice for absolute precision $\epsilon$ at failure $\eta$, by Chebyshev. Relative precision still pays the inverse squared return in this bound.

## 3. A scalar count of static directions

The zero-energy Gram including constants is the Gram of $1,H_i$ by HM273 §2. Its span closure equals $L^2$ of the profile $H=(H_i)$. To see product closure, approximate $H_i$ at cutoff by the spatial average of the corresponding $F_i$ on an $l^3$ grid of integer pitch greater than $8d_i$, at squared cost $O_i(l^{-2})$ by AP233. Products approximate products by boundedness. Project to cutoff invariants, which already fix the products of the conditional means. Each projected product of averages lies in the closure of the tested conditional means by independent history copies on the common field, integer shifts, and uniform approximation of finite output tests. Pass to depth at each $l$, then $l\to\infty$. Polynomials are dense by compactness of the countable product. Thus the dimension including the constant is the support cardinality of the profile, counting infinite support as infinity.

For almost every seed $Y_a=\sum p_i a_i H_i/B$ has that same support count. The map is continuous and almost surely separates any fixed countable dense subset of the support by conditioning on one Gaussian at a differing coordinate for each pair. The images of support points belong to the support. At integer $l\ge2$ take the mean $X_l$ of the sign observations at $K(l)$ on an $l^3$ unit physical pitch spatial grid. In the joint limit
$$
                       E|X_l-Y_a|^2\le C/l^2.                       \tag{3}
$$
Fresh choices and histories cost at most $l^{-3}$ in conditional variance. For each $F_i$ sum the AP233 covariance bound $C\min(1,d_i^2/|z-z'|_\infty^2)$ after removing invariants, using the norm bound for close pairs. This costs $C d_i^2/l^2$ in the variance of the average. Apply Minkowski, $\sum d_i p_i|a_i|/B\le1$ and the tail estimate. These uses require only fixed lists at fixed $l$ before depth tends to infinity.

On $n=\lfloor\sqrt l\rfloor$ independent fields count the largest subset of the $X_l$ mutually separated by more than $l^{-1/2}$. Its **expected** size tends to the dimension. For finite dimension $D$, at most $D$ selected points can have errors $\le l^{-1/2}/3$ from their own $Y_a$. The expected number of exceptions is at most $9Cn/l$. For any $k$ different support points take $k$ fixed mutually separated neighborhoods of masses at least $\eta>0$. The probability of all being hit and of no exceptional samples is at least $1-k(1-\eta)^n-9Cn/l$. This proves the matching lower bound, also for infinite dimension. At fixed $l$ the inner depth limit of the packing statistic exists because the observed grid has a finite alphabet. In particular the probability of packing at least two tends to zero or one. The positive masses need not admit any uniform lower bound.

## 4. A finite Wilson upper for the whole profile

Here is an alternative to sampling invariant components. It uses no comparison of typical torus and infinite-volume readings. At depth $N$, put $m=m_N$, $s=8\lceil m^5/8\rceil$, $u=m^{-9/2}$. Use the ordinary periodic four-cube of side $s$, **four independent fields** and the actual $x_N$. Keep $i$ with $d_i\le\log m$ whose local support at this depth fits in the cube of radius $d_i m$ around the chosen origin, enlarging the original $d_i$ to include placement. Every fixed $i$ eventually qualifies. At each lattice site $x$ use the translates $F_i^j(x)$ of the same conditional readings on fields $j=1,2,3,4$. Define
$$
 Q_x=\sum_i p_i^2(F_i^1(x)-F_i^2(x))(F_i^3(x)-F_i^4(x)),
 \qquad J_m=(u s^4)^{-1}\log E\exp(u\sum_x Q_x).
$$
Then $J_m\ge0$ by Jensen. For **any** two translation-invariant Gibbs laws $\mu,\nu$ at that coupling,
$$
 \sum_i p_i^2|\mu F_i-\nu F_i|^2
   \le J_m+C\left(\frac{x_N}{s u}+\frac{m\log m}{s}\right)
   =J_m+o(1).                                                     \tag{4}
$$
Indeed restrict $\mu\otimes\nu\otimes\mu\otimes\nu$ to links based in the box and identify periodic coordinates. Even given exterior links the log density ratio to periodic Wilson law is bounded above by $C x_N s^3$ including normalization. Only seam faces change and each action is bounded by $2x_N$. Apply the entropy inequality. Away from a seam of width $O(m\log m)$ the expected product equals the square in (4) by independence and stationarity. The omitted fraction costs the second error by boundedness.

Conditioning on invariant events of positive mass preserves Gibbs specifications since the events are exterior measurable modulo null sets by translating local approximations. Thus if $\liminf J_m=0$ along the fixed HM273 subsequence, every limiting $H_i$ is constant. For example apply (4) to conditioning above and below two fixed thresholds of a nonconstant limiting coordinate, choosing continuity points of positive tail mass. This contradicts the upper on a further subsequence. A **single** square $(F^1-F^2)^2$ would already have positive mean for an independent fluctuating reading, making the zero test fail. Four replicas remove that bias but leave exponential tilt fluctuations. No sampler or bound tending to zero for $J_m$ is claimed.

### Direct draws in the four-field test

One can use the actual randomized histories in (4) without evaluating their conditional expectations. At each lattice site independently choose $i$ with probability $p_i^2$ on the included list, otherwise score zero. Given a choice, use four signs, one per field, with fresh histories and coins as in §1 but mean $f_i$ without the seed sign. Use the same $i$ for all four. Take the product of the first and second pair differences. At fixed fields these scores are conditionally independent across sites, bounded by four in absolute value, and have conditional means exactly $Q_x$. If $\widetilde J_m$ denotes the normalized log moment with the scores replacing $Q_x$, then
$$
                   0\le\widetilde J_m-J_m\le8u .
$$
Indeed each conditional log moment has second derivative equal to a tilted variance, bounded by sixteen. Taylor's formula and conditional multiplication give the inequalities before the field average. Thus real history draws give the same zero test. A shared history between sites would invalidate the product step. Relative error $\epsilon$ for the exponential mean at failure probability $\eta$ costs at most $\lceil e^{4us^4}/(\eta\epsilon^2)\rceil$ independent four-field trials by Chebyshev, since the exponential is bounded by $e^{4us^4}$ and its mean is at least one. This bound is extremely large.

## 5. Failure tests and decision

A gapped return $2^{-t}$ with an added $2^{-k}(3/4)^t$ tends to ratio $3/4$ for every fixed $k$, despite a long apparent faster decay. A sum $\sum_{j\ge1}2^{-j}(j/(j+1))^t$ gives ratio one with no static atom. The continuous density $(E-\mu)e^{-(E-\mu)}$ above $\mu\ge0$ has return $e^{-\mu t}/(1+t)^2$, failing the strict test exactly at $\mu=0$. HM273's pair with an invisible static sign in either marginal has distinct product means $\pm a^2$. Keeping only the marginals loses a direction. An independent factor outside the entire matched algebra still escapes **every** assertion above.

Compared Rajarshi Bhattacharjee, Rajesh Jayaram, Cameron Musco, Christopher Musco and Archan Ray, [Improved Spectral Density Estimation via Explicit and Implicit Deflation](https://arxiv.org/pdf/2410.21690), pp. 34–35 Lemma 11 and (37), pp. 54–56 Lemmas 20–21 and (78). The finite spherical vector there uses a normalized Gaussian in finite dimension, and the additive estimate cannot bound arbitrary vanishing weights here. We used the Gaussian representation with a summable list and proved (1) directly. Default branch and open PR searches on Wilson random projection static trace, support estimator vacuum, quantization positive transfer and matched universal kernel spectrum did not supply this statement.

**Decision.** Use (2) to audit proposed scalar late-time bounds and (3) when the joint diagonal of HM273 is impractical. A nonzero variance of the limiting profile would disprove simplicity in this match. None of these detection results excludes a hidden slow weight. Prioritize the full thermal estimate and the independent problem of interacting identification and totality. No independent or formal standing.
