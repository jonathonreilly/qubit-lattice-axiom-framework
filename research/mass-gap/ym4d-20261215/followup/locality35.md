# LI35. Removing the whole remote predictor at positive energy

16 December 2026 UTC. Working argument on the supplied ordinary isotropic Wilson SU(2) model. No independent review. The physical heat bound and the real-time identification below are **open**. Compared to [GA30](activation30.md), one can use every subvolume power of log heat, and obtain the edge $(3-\delta)/C$ in place of $3(1-\delta)/C$, **if** one has the indicated real-time locality. A second version needs only fixed-array matching, with a different information input. No separate rotation or boost argument is needed in this step.

## 1. Finite inequality on the true transfer

Work on the physical subspace at positive coupling, with normalized Perron transfer $R$, vacuum $\Omega$, physical energy $H=-a^{-1}\log R$, and $Z_j=\operatorname{Tr}R^j$. Equivalently use the stationary reversible representation. Wilson's positive Fourier coefficients give injectivity on the physical subspace (the crossing convolution is injective before gauge projection and the half weights are strictly positive). Let $A_i$, $1\le i\le N$, be translates of a bounded gauge-invariant **time-zero** real read of magnitude at most one. We also denote its multiplication operator by $A_i$. Choose the sites on a spatial grid of separation at least $D$ in physical units. The records $X=(A_i)$ and $Y$ have the joint law of this array at times $0$ and $u$ lattice steps apart on the ordinary infinite-time cylinder. Let $P_i=\mathbb E[A_i\mid A_1,\ldots,A_{i-1}]$ be the actual bounded past-in-the-order predictor on the first slice. Write $B_i=A_i-P_i$.

Take $0\le \chi\le1$ smooth with compact support strictly inside $(0,E)$, and write $\chi(x)=\int k(s)e^{isx}ds$. Put
$$
 b=\langle A_i\Omega,\chi(H) A_i\Omega\rangle,\qquad
 d_i=\left|\int k(s)\langle\Omega,[P_i,A_i(s)]\Omega\rangle ds\right|,
 \quad A_i(s)=e^{isH}A_i e^{-isH}.
$$
Then, at any integer $u\ge1$,
$$
 \frac12 e^{-2auE}\sum_i (b-d_i)_+^4
 \ \le\ I(X;Y)\ \le\ \log Z_{2u}.                                  \tag{1}
$$
**Derivation and precise power.** The upper estimate is the data processing and squared-kernel calculation in [TP35](theta35.md), §1, with no heat comparison to an independently normalized law. For the lower estimate put $I_i=I(A_i;Y\mid A_{<i})$. By binary relative entropy applied conditionally as there,
$$
 \|\mathbb E[B_i\mid Y]\|_2^2\le 2 I_i,\qquad
 0\le\langle B_i\Omega,R^u B_i\Omega\rangle
   \le \sqrt{2I_i}.
$$
Indeed the last expression bounds the pairing of the conditional expectation with the same residual evaluated on $Y$, whose squared norm is the mean conditional variance and is at most one. Since $\chi(-H)=0$, the reversed commutator term integrates to zero. Thus $d_i=|\langle P_i\Omega,\chi(H) A_i\Omega\rangle|$. Cauchy in the $\chi(H)$ form gives
$$
 (b-d_i)_+^2\le b\,e^{auE}\langle B_i\Omega,R^u B_i\Omega\rangle .
$$
Hence $I_i\ge e^{-2auE}(b-d_i)_+^4/(2b^2)$ when $b>0$. In particular if $d_i\le b/2$, $I_i\ge b^2 e^{-2auE}/32$. The chain identity sums these costs on **one** pair of slices. There is no factorization of the Wilson field. For $b=0$ the lower test is vacuous.

For the full information with the **raw** later slice as output, one has directly $\|R^u B_i\Omega\|^2\le 2I_i$. The corresponding lower bound on each term is $e^{-2auE}(b-d_i)_+^2/(2b)$ when $b>0$. A single record of any finite number of commuting local readings at a site can replace $A_i$, taking $A_i$ to be a bounded real function of that record.

## 2. Exactly what locality buys

In a matched local theory, if $A_i$ is in a fixed time-zero ball of radius $r$ and all the other readings are supported in balls at distance at least $D-2r$ from it, their entire bounded measurable algebra commutes with $A_i(s)$ for $|s|<D-2r$ in light-speed units. Consequently
$$
 d_i\le 2\int_{|s|\ge D-2r}|k(s)|ds .                              \tag{2}
$$
Using the predictable algebra **as a whole** removes any count of earlier readings. There is no assumption of a factorization of its state or decay of its ordinary spatial correlations. An arbitrarily small positive $b$ only requires a larger fixed $D$.

Here are two distinct orders of limits.

* **Heat on growing tori.** Use physical side $L=na\to\infty$, $a\downarrow0$, $2au\sim C\log L$, $C>0$. Suppose $\log Z_{2u}\le L^{\delta+o(1)}$, $0\le\delta<3$. Require convergence of local spectral tests $b$ and, for each such fixed $\chi$, that the limsup of the **mean** $d_i$ on a grid of $N\asymp_D L^3$ tend to zero as $D\to\infty$. The last assumption follows from (2) in the iterated order of first taking a matched relativistic continuum at each fixed spatial torus, for finite-alphabet readings with joint spectral matching as specified below, then increasing the torus, with the same heat bound in limsup. On a diagonal sequence it needs its own proof. If $b$ has positive limit, fix $D$ so large that at least half the readings have $d_i\le b/2$ eventually. Then $\log Z_{2u}\gtrsim_b N e^{-2auE}$. This contradicts the upper bound for $CE<3-\delta$.
* **Local information in infinite space.** For each finite grid of $N$ sites in a physical cube of side $L$ at fixed separation $D$, first take the matched infinite-volume and cutoff limit, keeping $L$, the grid, and $t=au>0$ fixed. The side of the Wilson torus in this limit is unrelated to $L$. Use finite-alphabet reads and assume convergence of their joint outcome probabilities and the positive-time pairings of their bounded functions to the spectral pairings of a local commuting time-zero algebra in the same positive-energy representation. For a fixed array a subsequence of predictor coefficients converges, with any zero-probability entries immaterial by the norm contraction. Formula (1) with its precise lower bound passes to this limit since mutual information is continuous for fixed finite alphabets. Alternatively prove it directly in the limiting joint probability law. Equation (2) now applies without any uniform real-time estimate at finite cutoff. If $b>0$, then for every sufficiently large fixed $D$ and all $t>0$,
$$
 \liminf_{L\to\infty} N^{-1} I(X;Y)\ge b^2 e^{-2tE}/32.             \tag{3}
$$
  Thus an upper estimate of order $e^{-2mt+o(t)}$ as $t\to\infty$ on this information per site for all sufficiently large fixed $D$ excludes $(0,m)$ for the read. Equivalently for the exclusion, an upper bound $L^{\delta+o(1)}$ on the **local** information at $2t=C\log L$ gives the same edge as in the first case. No bound on the full heat of an infinite spatial volume is taken here. One cannot simply interchange the limits of finite-volume entropy densities.

For fixed arrays, spectral tests of bounded functions follow from positive-time Gram convergence at positive integer physical times by polynomial approximation in $e^{-H}$ with no constant term, since $\chi$ vanishes at infinity. The commutator argument may then be run in the limit on the resulting bounded operators. A general Euclidean cylinder involving several times is **not** automatically a bounded local real-time operator, and even convergence of every fixed product does not justify (2) for a moving predictor.

The conclusion extends by linear span and spectral calculus to the closed linear span of the vectors from these time-zero readings and their real time translates. Density in the claimed physical sector must be proved or imposed. There is no division by the amplitude of a surviving packet uniformly in the cutoff. Every fixed nonzero spectral weight in an open positive interval suffices. With density and unique vacuum the result gives, for all waits $s\ge0$, all $h>0$ and all $v\perp\Omega$,
$$
 \langle v,e^{-(s+h)H}v\rangle\le e^{-mh}\langle v,e^{-sH}v\rangle
$$
at the stated edge $m$. It leaves the zero-energy multiplicity open since the reverse term cancels exactly there.

One may encode a read by a sign with that conditional mean, using fresh independent coins for **each** site and slice. A bounded earlier-sign predictor with values $p(\sigma)$ becomes the localized contraction $\sum_\sigma p(\sigma)\prod_{j<i}(1+\sigma_j A_j)/2$, with division by two per factor. Integrate the two groups of coins separately for the positive pairing. The residual norm bound is then by conditional Jensen. Thus fixed joint matching of the indicated products suffices, without sharp outcome projections. Reusing coins across slices can create information even on independent fields.

## 3. Discrimination, sources and open estimate

For a massless free scalar in three space dimensions, take the sine of a real time-zero field smeared in a ball, with smooth smearing $f$ of nonzero integral. With the usual Gaussian normalization its one-particle component has measure proportional to $e^{-v}|\widehat f(p)|^2 d^3p/(2|p|)$, with $v$ the finite variance. This follows by pairing the sine with every linear field and Gaussian integration by parts. Hence there is a positive $b$ in every interval $(0,E)$, and the causal commutator has support in the light cone by the wave equation. Its two sign arrays violate the exponential information test, even for an arbitrarily small fixed amplitude. For each proposed exponent one may choose $E$ smaller, then fix a sufficiently large grid separation for (3). The heat test separately fails for massless oscillators since $\gtrsim(L/\log L)^3$ nonzero modes have energy at most $1/(C\log L)$. A static auxiliary sign survives every commutator test at zero. A time-zero subalgebra omitting an independent slow sector cannot detect its positive energies either.

The conditional-information step uses [EX30](exterior30.md) and the common-predictor calculation of [TP35](theta35.md). The one-sided energy filter uses the standard locality and positive-energy mechanism, cf. Huzihiro Araki, [Progress of Theoretical Physics 32 (1964), pp. 848–849, around (13)–(14)](https://academic.oup.com/ptp/article-pdf/32/5/844/5295994/32-5-844.pdf), on asymptotic commutation and the vacuum subspace. We use no uniqueness or clustering theorem. The finite estimate was derived here. Searches on main and open PRs included Wilson transfer, reflection, pressure and heat trace, and the literature search included local phase space bounds, nuclearity, spectral gaps and vacuum commutators. No identical estimate identified in returned material. No priority claim.

The new target is an upper bound on the **two local strings**, which can be much smaller than the total heat. At fixed separation and finite spatial grid the transfer contraction only gives $I\le\log Z_{2u}$. [CP34](period34-common.md) permits a diverging right side after dividing by the number of physical sites when $a\beta^{21/80}\to0$. The [finite diagnostic](locality35.py) checks the commutator cancellation, the cost on a diagonal product transfer and the failure of dropping the predictor term. No simulation of physical Wilson dynamics. Same family, separate-context review of the inequality and limit order. Next bound two-string information at physical separations on a nontrivially matched time-zero family, and test whether the whole reconstructed sector is generated.
