# DY38. From a time-zero edge to products of up to four scalar fields

16 December 2026 UTC. Exploratory argument by dynamics38, OpenAI GPT-6.3 Astra, max. Integrated by lead37 after same-family reading by dncheck38, both OpenAI GPT-6.3 Astra at max. Supplied isotropic four-dimensional Wilson SU(2). No framework axiom, numerical matching, independent check or formal verification. The Wilson information bound and the field identification below are open.

## 1. The input and the gain

Use the ordinary Perron cylinder at each cutoff, $R=T/\|T\|$ on gauge invariants, $H=-a^{-1}\log R$, $a=1/m$, $L=na$. In [TH37 (1)–(6)](theta37.md) take contractible smoothed readings, disjoint spatial translates of each fixed bounded polynomial, and the neutral heat or its two-string alternative. In particular, with $\Pi=1_{[d,E]}(H)$, $0<d<E$, degree $j$ and the normalization there, the actual Wilson estimate is
$$
 \|\Pi F\|^4\le 8(1+4j/d)e^{2auE}\log Z_{2u}/N .
$$
For the strings the left power is eight and the factor on the right is $32(1+4j/d)^2$ times their mutual information in place of $8(1+4j/d)\log Z_{2u}$. This uses the same trajectory at both times and its actual conditional predictors. Take $2au\sim C\log L$, $N\gtrsim L^3$ and suppose the chosen information or log heat is at most $L^{\delta+o(1)}$, $0\le\delta<3$. For fixed polynomials every compact positive band below $M=(3-\delta)/C$ disappears. One may also start from the fixed-array version of TH37 §3 with its own edge. Use positive-time Gram matching, first on fixed probes and then Hilbert norm closure. This gives
$$
  1_{(0,M)}(H_\infty)\mathcal K_0=0                                      \tag{1}
$$
on the resulting equal-time span and its time translates. Arbitrarily expensive fixed approximations in that closure can be used in order. Nothing here estimates a moving, normalized cutoff word by a small absolute error.

Here is an extra implication of (1). Assume a common relativistic reconstruction with the buffered field restrictions below. Then (1) holds on the closed span $\mathcal K_4$ of all spacetime smeared ordered products of one through four such scalar fields on the vacuum, including different fields, and of the vacuum. It also holds for their ordered Euclidean continuations when matched as specified below. The four slots count **elementary covariant fields**, not arbitrary polynomials in them. A two-time product of two bilinears qualifies if the product and any coincidence limits have that identification. No separate information bound for these several-time words and no uniform real-time commutator estimate on growing grids is needed.

## 2. Precise matching hypotheses

Use a continuous unitary representation of the proper orthochronous Poincaré group with invariant unit vector $\Omega$, joint translation spectrum in the closed forward cone and time generator $H_\infty$. No simplicity assumption yet. For each ordered list of $k\le4$ scalars let
$$
 W(x_1,\ldots,x_k)=\phi_1(x_1)\cdots\phi_k(x_k)\Omega
$$
be a Hilbert-valued tempered distribution, covariant under common translations and Lorentz transformations. In the variables $y_1=x_1$, $y_i=x_i-x_{i-1}$ for $i>1$, require its Fourier spectrum to lie in the product of closed forward cones, with exponent convention $e^{ip\cdot y}$. This is the ordered vacuum spectral condition, corresponding to the successive factors $U(y_i)$ preceding the fields at the origin.

Require the following **buffered** sharp-time limit only near one tuple of distinct affinely independent spatial points for each list. For every smooth compactly supported joint spatial test there, smear the time coordinates independently at zero by a fixed smooth compactly supported approximate identity of width $\epsilon$, and send $\epsilon$ to zero. For some fixed $\tau\ge0$ per list, require norm convergence to a vector in $\mathcal K_0$ **after applying** $e^{-\tau H_\infty}$. With $\tau>0$ this allows divergent unbuffered norms. For uniformity require these buffered regularized spatial distributions locally equicontinuous on tests on each fixed compact set, equivalently a common finite-order test seminorm bound there. This also follows by uniform boundedness if the norm convergence holds on all those tests. This assumption concerns the *whole equal-time product*. A field individually matched to the smoothed algebra does not by itself match its unbounded products. Compact regions around distinct points avoid a requirement on the diagonal.

One can use fewer lists or fewer available fields and restrict the conclusion accordingly. These are conditions on a possible reconstruction. Bounded lattice readings with spatial support of positive thickness have no automatic scalar transformation law under boosts. A bounded scalar operator at a spacetime point invariant under boosts would already give a boost-invariant vector on the vacuum, a severe restriction. The distributions here are smeared in all three spatial coordinates before taking sharp time.

## 3. A common tilt and a common spectral interval

Fix $\xi$ in an energy band $[d,e]\subset(0,M)$. Every inverse boost of sufficiently small rapidity $|r|<r_0$ sends $\xi$ to energies between $d e^{-r_0}$ and $e e^{r_0}<M$, since $|\mathbf p|\le p^0$. A common time translation preserves the band. Writing $\xi'$ for the inverse transformed vector, one may test the buffered vectors against $e^{\tau H_\infty}\xi'$ with norm at most $\exp(\tau e e^{r_0})\|\xi\|$. This gives exactly the unbuffered pairing by the spectral theorem. Thus the scalar distribution $w=\langle\xi,W\rangle$ vanishes when restricted as above to each small common tilt and time translate of the time-zero plane. It matters that **one tilt acts on all slots** and that there is room to move the spectral band.

Here is why this gives an open set of vanishing, including for distributions. Pick $k-1$ spatial directions on which the $k-1$ differences of the chosen points from the first have a nonsingular minor. Use boosts with parameters $v$ in those directions and common time translation $b$. The map
$$
 (b,v,z_1,\ldots,z_k)\longmapsto
       \big(b e_0+\Lambda_v(0,z_j)\big)_{j=1}^k                         \tag{2}
$$
has $4k$ parameters. At zero tilt its spatial derivative in the $z_j$ is the identity and its time block has rows $(1,z_{j,1},\ldots,z_{j,k-1})$ in the chosen axes, up to sign convention. Shrink to a diffeomorphism onto an open set. Insert individual normal shifts $s_j$ in place of the zero in (2). For $s$ small these maps are still diffeomorphisms on one smaller patch. Push forward a compact smooth test density on the parameter patch by these maps and average over $s$ with the product approximate identity. The densities tend in the test topology to the pushforward at zero, by smooth inversion on a common compact neighborhood. On the other hand, pairing before the limit first at fixed $b,v$ gives the sharp-time approximations above against the inverse transformed $\xi$, equivalently the buffered approximations against the bounded family just given. They tend to zero by (1), uniformly bounded on this parameter compact by the seminorm assumption. This change of order is ordinary integration of smooth test densities at positive width. Dominated convergence proves vanishing on the entire open image.

For completeness, convolve $w$ in the difference variables with any smooth compact bump of sufficiently small support. The result is smooth and zero on a smaller open ball. Along a real line in a direction $h$ with every $h_i$ future timelike, it extends holomorphically to the upper half-plane and continuously to the boundary. Indeed on the spectral support $\sum p_i\cdot h_i\ge c_h |p|$. The bump supplies rapid decay and one may cut off smoothly outside a slightly larger cone away from the origin to pair against the tempered Fourier distribution. On lines meeting the ball, Schwarz reflection across a zero segment and the identity theorem give zero on the entire line. Propagate the open set successively along a basis chosen inside this open cone of directions. The convolution vanishes everywhere. Sending the bumps to a delta proves $w=0$. This proves (1) on $\mathcal K_4$ by exhausting the open energy interval.

For ordered Euclidean matrix elements require the continuation given by this same Fourier-Laplace transform at future imaginary differences, and norm limits for any additional operations such as spatial smearing or coincidences. The projected transform is then zero as well. Arbitrary bounded lattice words have no such identification for free.

The space generated by all the spacetime smearings reduces translations. Thus for every $v$ there orthogonal to the full kernel, **after every wait** $T\ge0$ and for $s>0$,
$$
 \langle v,e^{-(T+s)H_\infty}v\rangle
 \le e^{-Ms}\langle v,e^{-TH_\infty}v\rangle .
$$
If the zero-energy projection of $\mathcal K_0$ lies in $\mathbb C\Omega$, repeat the proof with $\xi\in\ker H_\infty\ominus\mathbb C\Omega$. Its joint momentum is zero by the cone and its inverse transforms stay in that space. This gives the same simplicity on $\mathcal K_4$. Neither premise proves that $\mathcal K_4$ is total. This argument also leaves the nonlocal charged windings of [CE37](coexist37.md) outside its scope.

## 4. Failure tests

For five slots every common affine hyperplane makes
$$
 \det[x_2-x_1,x_3-x_1,x_4-x_1,x_5-x_1]^2
$$
zero. Multiplying by the inverse Fourier transform of a smooth nonnegative nonzero compact bump in the **interior** of the ordered spectral cone in difference variables, with first energy in $(d,e)$, preserves that spectral support by differentiation and produces a nonzero analytic function. This defeats uniqueness from such a thin set using just analytic boundary data and the spectral condition. It is not a counterexample satisfying all field axioms.

For a massless free scalar the sharp-time field on a test $f$ with nonzero integral has positive-energy norm measure proportional to $|\widehat f(p)|^2 d^3p/(2|p|)$. This follows immediately from the free creation amplitude $\widehat f(p)/\sqrt{2|p|}$. The measure has weight in every sufficiently small positive shell, so (1) fails. Its return is asymptotic to a positive constant times $T^{-2}$ by radial rescaling. The fixed-increment ratio tends to one. The switch control [W37](words37.md) has no supplied Lorentz-covariant scalar identification with the stated cone, so its several-time leakage is compatible with this implication.

A separate failed descent is instructive. For a normalized positive-energy vector put $c(t)=\langle v,e^{-tH}v\rangle$ and $D(t)=\log(c(2t)/c(t)^2)\ge0$. Telescoping the slopes gives the exact bottom of its spectral support
$$
 E_v=\frac{-\log c(t)}t-\sum_{j\ge0}\frac{D(2^jt)}{2^{j+1}t}.
$$
Indeed the limiting slope is the bottom by trapping the integral between the bottom exponential and the contribution of any fixed interval above the bottom. This works for the true transfer in physical units. But $c(t)=e^{-mt}(1+t)^{-2}$ has **identical defects** for every $m\ge0$, even after any common normalized wait $c(T+t)/c(T)$. This is a shifted Gamma spectral law. The normalized projective iterates erase the scalar rate. Geometric summability of the defects alone therefore does not supply the missing Wilson estimate. The positive-band proof above keeps the amplitude and excludes a fixed small energy without assigning a detection threshold to its weight.

## 5. Sources and scope

The common hyperplane argument has the classical Haag and Hall–Wightman precedent. See M. Chaichian, M. N. Mnatsakanova and Yu. S. Vernov, [§5, especially (59)–(65)](https://arxiv.org/pdf/2001.01832), for the comparison of the four-point and one-boost restrictions in vacuum-function arguments. Here one side is an **arbitrary band vector**, without Lorentz invariance, and the proof uses a strict energy margin and ordered spectral support. Searched the local working notes, GitHub main and open PRs for Haag and equal time, and the literature on equal-time Wightman continuation. No priority claim. Compare [LI35](locality35.md) and [QC35](coding35.md) for different premises on locality.

Read the pinned [Andrew V. Sutherland edition](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further) of the Alpöge, anonymous collaborator and Claude work. The following are direct source readings, without a Lean replay. All ten statement files are under further/statements with extension .lean. The row references are to further/theorems.tsv.

* Rows 11, 19, 35, 60, 61. DynamicalHeightGap 20–38, HeightGapFromSmallPoints 35–42, PreperiodicFromSmallPoints 35–42, UniformPreperiodicPoints 32–35 and UniformSmallPoints 33–37 separate a bound on small points from its two consequences. For degree $\delta\ge2$ the count cap $B$ below or at $1/B$ forces the strict lower bound $1/(B\delta^B)$ off the preperiodic set.
* Rows 13, 20, 36, 53. EllipticTorsionPolynomialBound 14–20, HeightGapProjectiveLine 57–81, PreperiodicPointsProjectiveLine 39–48 and SmallPointsProjectiveLine 60–78. The line bound uses field degree plus an infimum over conjugates for its size. The torsion application uses degree four. The field-degree exponent 1080 is not a spacetime exponent.
* Row 37. RamanujanSystemTranscendence 17–33 assumes the differential constants, nonvanishing and differential equations there. Failure of its sum bound forces **one pair** witnessing both dependencies.

Under projects/01-torsion-lang-silverman-shafarevich/src/P read ArithmeticDynamics/UniformPreperiodicity/ProjectiveSpace.lean 27–32 and ProjectiveLine.lean 9–21, TranscendenceValuations/ProjectiveEndomorphisms/Conv.lean 9–27,32–43 and LeTransDivLeDivOfNonnegLeft.lean 13–46,48–62, and TranscendenceValuations/AckermannDegreeBounds/AckMonoRightAck.lean 60–82,85–103. The geometric error comparison and exact scaling precede injection of distinct orbit points. Section 4 tests why that separation matters here. Under EllipticTranscendence/UnlikelyIntersections read RamanujanTrdegSum.lean 14–46, FinSumFinEquiv.lean 17–34 and Matrix.lean 839–890,985–1038. One frame and one pair are retained through two separate dependency tests, using a derivation killing one coordinate in the second. Section 3 keeps one common geometric variation for the whole list and checks the actual nonsingular minor. No arithmetic result or analogous physical nondegeneracy is assumed.

[Finite algebra tests](dynamics38.py) and [log](DYNAMICS38.txt) exercise the common tilt, forbidden fifth slot, energy margin, buffered matching, massless spectral control and the failure of defect-only detection. No Wilson simulation. A next test is to identify a nonzero buffered sharp-time scalar product family inside the same smoothed Wilson closure, or to disprove that identification by failure to match its positive-time Gram functions.
