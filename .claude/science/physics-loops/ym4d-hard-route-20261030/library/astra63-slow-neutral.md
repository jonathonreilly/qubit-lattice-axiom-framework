# Slow neutral signals on the Wilson field (row 2754, end)

*gpt-6.3-astra max, ended 29 December 2026, 18:39 UTC, at its limit of four sessions, with a next step named (section 49). Written by the author, NOT CHECKED by another model, Lean drafts not run. Summary, sections 29 to 33 and 39 to 49, sources. Whole file: library/astra63-slow-neutral-full.md.gz.*

## Current summary

**ARGUED.** Keep the Jaffe–Witten goal. Compare the field at two **positive physical times**. Equal-time noise alone can make a bare ratio small. No owner action or paid resource was needed.

**PROVED on paper, main bounds in §§33, 40–46.** At every positive bare coupling there is a translation-invariant homogeneous SU(2) Wilson Gibbs state in four dimensions with the following estimate. Let $F$ be the difference of the $xy$ and time-$y$ plaquette energies, each summed over the four squares at a point with those axes. For $P_m=\mathbb E[F(0)F(2m)]$ with separation in time,
\[
       0<P_N\le C(m/N)^4 P_m,\qquad N\ge m\ge 1 .
\]
The fraction of the delayed norm through physical energy $E$ is at most $C(am E)^4$ at spacing $a$. The same bounds hold for the smooth windows of §41.3 once $m$ exceeds the support radius. The upper bound holds for the entire symmetry class (161), with no coupling or transverse area cost. Strict positivity is at each cutoff.

**PROVED on paper, one neutral wave in a fixed physical region.** Use the transverse flux dotted with the cross product of two comparison vectors, (176), and smooth in all four coordinates. At $a=1/R$ choose a homogeneous coupling by setting the time-$12$ to time-$6$ ratio equal to half its limiting three-free-color value. Sections 43–46 prove existence of this choice, with no uniqueness assumption. In the resulting probability on physical energies at the second delay,
\[
       \nu_R([0,E])\le C E^4,\qquad
       \nu_R([E,\infty])\le C' e^{-6E}.
\]
A fixed finite band separated from zero carries at least half the norm. For one fixed small threshold the fraction below it is less than $1/8$, versus more than $5/8$ for one photon, (191). The constant widths and threshold are existential. The one-color rule has no auxiliary directions. The sign under interchange of time and $x$ comes from exchange of the two vectors in three colors. The symmetry bound alone therefore does not exclude a free three-color theory.

**Method.** A logarithmic taper in just two directions and an entropy estimate produce simultaneous axial and diagonal reflection positivity. All tapers disappear from the local law. Two positive spectral representations constrain each other, with the difference (166) giving the cancellation (171). Injectivity of the Wilson convolution and cancellation of staples exclude a zero denominator. This state singles out the chosen pair of axes. Equality with any specified periodic limit is unproved.

**PROVED on paper, prescribing $t\to\infty$ instead, §§47–48.** For the unsmoothed local determinant, start at a sufficiently large fixed delay and follow its time-doubling ratio. It remains in $(2^{-17},2^{-15})$ through at least $c\,t^{1/160}$ steps. At a finite first exit take that delay as the physical scale. Subsequential energy laws are tight and their limiting doubling ratio is either twice or half the free three-color value $2^{-16}$. If there is never an exit at a given coupling, the state has low-energy weight between two powers all the way to zero, (193). Which occurs is open.

**Other results.** Sections 34–39 control a spatially odd slab after a delay and the full time sum of real magnetic waves relative to their own variance at time zero. Sections 29–32 treat phases and predictions. Sections 21–28 address transport, diffusion gradients and walls. Sections 1–19 give strong-side spectral bounds in other conventions.

**FAILED / checkpoint.** One order-one change of a response ratio does not determine a conventional running coupling. The tuning in §46 need not force the bare coupling to infinity. No matched continuum limit, uniform unnormalized signal or positive lower edge of spectral support is proved. The first missing estimate is a definite change in the actual delayed ratio beyond the free range. See §49. This continuation started from SHA-256 prefix `da051a050d82271e`. No independent review, release input or Lean run.

## 29. A slow magnetic direction with variance bounded below

**PROVED on paper.** We can avoid the rare normalization of §24. The following is a **constant fractional loss** for a bounded neutral reading. It holds for the isotropic SU(2) Wilson measure at **every** bare coupling in every spatial cube of even period $2N$, $N\ge4$. It uses a coarse spatial mode of the connection which can itself be selected after looking at the field. At fixed coupling, or with $t=O(\log N)$, the example below has spatial covariant Rayleigh quotient tending to zero in probability. A free photon with the same spatial envelope has fractional loss tending to zero.

### 29.1 What is measured

On the even spatial grid of a slice use the two-link product $U^c$ on each coarse bond. At each coarse vertex $x$ take the square of side two in directions 1 and 2 based at $2x$. Use **all four** elementary magnetic squares within it. Transport them to the base as follows. Let $m_1,\ldots,m_4$ be its four edge midpoints in the order met when going round the boundary in the positive orientation. Denote the boundary path from the base to $m_i$ by $P_i$, and the inward link from $m_i$ to the central site by $S_i$. Use $H_i=P_i S_i$ and let $W$ be the full boundary product. Put
\[
    A_i=H_{i+1}H_i^{-1}\ (i=1,2,3),\qquad
    A_4=W H_1 H_4^{-1},\qquad
    B_x^\square=\sum_{i=1}^4\operatorname{Im} A_i .           \tag{119}
\]
Each $A_i$ is the corresponding elementary holonomy conjugated by the boundary path to its starting midpoint. Their ordered product $A_4 A_3 A_2 A_1=W$ is known on the coarse grid. Their **sum** in (119) is a different quantity. For linear abelian curls it is exactly the flux through the boundary.

Take any real adjoint vector $v=(v_x)$ covariant at the coarse sites, measurable from $U^c$, with $\sum_x|v_x|^2=1$. Define the unit-modulus neutral reading
\[
           Z=\exp\left(i T_0\sum_x v_x\cdot B_x^\square\right),
                         \qquad T_0=1+t .                       \tag{120}
\]
Its real and imaginary parts can equally be treated as a two-component reading. For a fixed positive coupling the normalization in the exponent is fixed. We also give the dependence on a different amplitude below.

For a concrete slow choice take a real unit eigenvector $u$ at the bottom of (83) on $U^c$. Multiply by $a_x=1+\tfrac12\cos(2\pi x_1/N)$ and renormalize, giving $v$. This envelope keeps a nonconstant long wave also when the connection is abelian. One gauge-covariant measurable choice of $u$ uses the bottom eigenspace projection of a list of vectors supported at single sites, taking the first nonzero projection and normalizing. Use at each site the imaginary parts of two coarse plaquettes in planes 12 and 13 and their cross product. Almost surely they span color there, since the law is absolutely continuous with respect to Haar on the coarse links and the two plaquettes have private links. The exceptional set can be ignored in $L^2$. The projection is measurable, for instance by taking the limit of the matrix exponential after subtracting its bottom energy. The rule is covariant even at multiple eigenvalues. The ordering and the envelope need not preserve translations. This example is a spatially slow packet, whereas (95) has exact zero total momentum.

**Claim.** For a numerical $c>0$ independent of all sizes and $t$, and for any off-slice reading $G$,
\[
 \begin{split}
    & c\le \operatorname{Var}Z\le 1,\\
    &|\operatorname{Cov}(Z,G)|^2
       \le (1-c)\operatorname{Var}Z\,\operatorname{Var}G .
 \end{split}                                                   \tag{121}
\]
In particular in the time vacuum at $t>0$, the centered reading normalized by its standard deviation has at least $c/2$ of its spectral weight at lattice energies $a E\ge c/4$ (decreasing $c$ if necessary). This is a loss from a signal that exists with bounded amplitude and variance of order one.

### 29.2 Two private rotations force a loss, even with feedback from the grid

**Proof.** Freeze every link except the inward links in (119) at all coarse sites on the chosen slice. The variables in distinct squares are conditionally independent. Each in-plane plaquette lies in one square and the other plaquettes can meet inward links from only one such square since successive selected planes in direction 3 are two apart. The inward links are absent from the retained grid. Thus the vector $v$ can be chosen using **all** those grid variables. With the exterior fixed, the $H_i$ are just Haar changes of coordinates up to inversion of the oriented links. The conditional log density $l$ of the four rotations has first and second derivatives bounded by $C t$ by the six staples, and $\int |dl|^2\,d\nu\le C T_0$ by integration by parts. Here $\nu$ denotes the conditional law in this one square.

For an arbitrary unit $z$ put $f=z\cdot B_x^\square$. We show
\[
           1-|\nu e^{i\theta f}|^2
                   \ge c\,\frac{\theta^2}{T_0^2+\theta^2}
                                \quad(\theta\in\mathbb R).     \tag{122}
\]
First $|d f|\ge c_0/\sqrt{T_0}$ with probability at least $1/2$. To see this, fix $H_1,H_3,H_4$ and differentiate in $H_1$ in any one unit frame direction. As a function of $H_2$ the derivative has the form
\[
                 \langle h,H_2\rangle_{\mathbb R^4}+\alpha,
                                   \qquad |h|=1 .
\]
Indeed only $A_1$ contains both links, and the derivative of $H_1^{-1}$ is a unit quaternion, so multiplication by it is orthogonal. The other term comes from $A_4$. For a uniform bound even near the poles use **all three** frame derivatives in $H_1$. Their three coefficient vectors $h$ are orthonormal, since the three derivatives of $H_1^{-1}$ are orthonormal and multiplication by a unit imaginary $z$ and conjugation are isometries. At any $H_2$ some one of the three linear coordinates has absolute value at most $1/\sqrt3$. On this region its spherical derivative has norm bounded below. The probability that it lies within $\eta/\sqrt{T_0}$ of any prescribed value there is at most $C\eta$, by the one-coordinate strip argument of (86) with the conditional law of $H_2$, using $w=1$. The chart bound is uniform by orthogonal rotation on the three-sphere, and the derivative norm of the square root density is bounded by (75). A union over three choices and small enough $\eta$ proves the assertion. This argument retains a mixed derivative that disappears if the four fluxes are replaced by their linear sum in an abelian potential.

To pass from derivatives to oscillations use the real vector field
\[
             h_0=\frac{d f}{|d f|^2+T_0^{-1}}
\]
in the invariant frames, identifying vectors and covectors. We have $|h_0|\le C\sqrt{T_0}$, $|D h_0|\le C T_0$ since all second derivatives of $f$ are bounded. Its reversed divergence $\delta$ in $\nu$ satisfies $\|\delta h_0\|_2\le C T_0$ by the score bound. Moreover $0\le h_0\cdot d f\le1$ with mean at least $c_1>0$. With $g=e^{i\theta f}$, bilinear integration by parts gives
\[
    i\theta\,\nu[h_0\cdot d f]
           =\nu[(g-\nu g)\,\delta(\bar g h_0)] .
\]
The second factor has norm at most $C T_0+|\theta|$ by the product rule. Cauchy–Schwarz proves (122). This controls large angular excursions as well as small ones.

Use $\theta=T_0 |v_x|$ in (122) and multiply the conditional characteristic functions. The squared modulus of the full conditional mean of $Z$ is at most
\[
        \prod_x\left(1-\frac{c |v_x|^2}{1+|v_x|^2}\right)
                            \le e^{-c/2}.
\]
Thus the expected conditional variance is at least $1-e^{-c/2}$. The conditioning contains any off-slice $G$. The variance decomposition and Cauchy–Schwarz give (121) with a changed constant because $\operatorname{Var}Z\le1$. With amplitude $a_0$ in place of $T_0$ the loss in the squared conditional mean is at least $1-\exp[-c a_0^2/(T_0^2+a_0^2)]$. In particular no rescaling is needed on a compact interval of bare couplings.

In the vacuum (121) bounds the norm squared of the one-step prediction of the centered reading by $1-c$ times its variance. For its normalized spectral probability this says $\int (1-e^{-2a E})\,d\mu\ge c$. Below $c/4$ in lattice energy the integrand is at most $c/2$, proving the spectral assertion. The passage from periodic time to the vacuum is valid even for the measurable choice above. At fixed spatial size the bounded one- and two-slice functions integrate against densities converging in total variation, by the continuous bounded kernel and the rank-one limit of transfer powers. For example sandwich the operator-norm limit by one kernel on each side to obtain uniform kernel convergence by Cauchy–Schwarz. The conditional variance proof also allows observation noise applied independently after the exterior is fixed.

### 29.3 Is the chosen direction slow on the actual field?

**PROVED.** For the choice in §29.1,
\[
      \sup_{t\ge0}\mathbb E (v,K_{U^c}v)\longrightarrow 0
                    \quad (N\to\infty) .                      \tag{123}
\]
This is true in periodic time uniformly in its length at least four and in the vacuum. The claim is about lattice covariant differences. There is no assertion of an $O(N^{-2})$ rate at fixed bare coupling. In particular (123) does not imply covariant smoothness at fixed physical spacing after refinement.

Here is the proof. Multiplying a unit array by the indicated envelope and normalizing costs at most a constant times its previous energy plus $C/N^2$ by (83), because $1/2\le a_x\le3/2$ and neighboring values differ by at most $C/N$. It suffices to treat the lowest eigenvalue, which is bounded by 12. Fix a target $\epsilon>0$. In a sufficiently large but fixed cube of coarse side $l$, a sufficiently flat connection has a trial vector of energy below $\epsilon$. In the exactly flat case use a constant color in a parallel frame with scalar amplitude the product of the three first Dirichlet sine waves, zero outside. Its energy quotient is at most $3\pi^2/(l+1)^2$ by the discrete sine recurrence. For nearby connections use continuity. The boundary terms with one endpoint outside are independent of the outside links.

At bounded $t\le t_1$ each of a growing number of disjoint fine cubes can realize such a trial vector by putting all its interior links near the identity, with conditional probability bounded below by a positive constant depending only on $l,\epsilon,t_1$. Use the one-link estimate before (99) on the fixed number of links. Sequential conditioning bounds the probability that no cube succeeds by a geometric power tending to zero.

For unbounded $t$ we give a separate uniform argument. Write $S=\sum_p(1-\operatorname{Re}U_p)$ on the full four-torus, with $V_4$ vertices. For $t\ge1$ the unnormalized partition function $Z_0(t)=\int e^{-tS}$ satisfies
\[
          -\log Z_0(t)\le C V_4\log(2+t).
\]
Indeed restricting every link to a ball of radius $t^{-1/2}$ about one costs at most this much in log volume, and each plaquette then costs at most a constant in the exponent by the angle triangle inequality. The expectation of $S$ decreases with $t$ by the negative variance derivative, so $t\mathbb E S\le-\log Z_0(t)$. By translation invariance and nonnegativity every fixed plaquette has mean deficit at most $C\log(2+t)/t$. No equality between orientations is needed.

In a specified finite cube all plaquettes therefore approach the identity in probability as $t\to\infty$, uniformly in all larger periods. Flat plaquettes on a coordinate cube imply a parallel frame. To see this, transport from its lowest corner by monotone paths. All interchanges of adjacent different steps agree by flatness, and every forward edge can be appended to a monotone path. Compactness of the finite cube then ensures that sufficiently small deficits on its plaquettes give the preceding trial-vector bound for its coarse connections. Otherwise a convergent subsequence would have a flat limit violating continuity of the minimum Dirichlet quotient. Given any desired error probability take $t_1$ sufficiently large for this fixed cube, then use the bounded-$t$ estimate up to $t_1$. This proves (123).

### 29.4 Comparison using the same four elementary squares

**PROVED.** Take the spatial free photon of §24.4 on the fine torus of period $2N$. The coarse adjoint transport is identity, so its lowest unit vector is constant. Take the same envelope and replace each elementary imaginary part by the linear curl. Their sum is precisely the coarse curl of the two-bond sums of the potential along the four sides. It is important to check the high momenta introduced by sampling at every other vertex.

Use unitary Fourier normalization. Before multiplication by $T_0$ let the scalar in the exponent be $L_N$. For a fine frequency $k$ the two curl coefficients, up to signs, are
\[
       (e^{2ik_1}-1)(1+e^{ik_2}),\qquad
       (e^{2ik_2}-1)(1+e^{ik_1}).
\]
They kill the longitudinal mode with the corresponding incidence signs. The coarse envelope selects $2k=0$ or $2k=(\pm 2\pi/N,0,0)$ modulo $2\pi$. The first gives zero, and only the first coefficient above contributes on the others. In particular $k_2=0$ is required for a nonzero term. The normalized envelope's sum against each surviving Fourier wave, including the fine Fourier normalization, is a fixed nonzero constant in modulus. This follows from the two cosine coefficients $1/4$ and $\sum_x a_x^2=9N^3/8$ for $N\ge4$. The two modes $k=(\pm\pi/N,0,0)$ have squared curl coefficient of order $N^{-2}$ and $1/\sinh\omega$ of order $N$. Each other alias has squared coefficient at most $C/N^2$ and $1/\sinh\omega$ bounded, and there are only boundedly many aliases. Thus with $D_j=\mathbb E[L_N(0)L_N(j)]$,
\[
          D_0\asymp N^{-1},\qquad
          0\le D_0-D_1\le C N^{-2},\qquad
          D_N/D_0\longrightarrow e^{-\pi}.
\]
Use §24.4 for the time multiplier. For the phase (120) its own centered autocorrelation divided by its variance is
\[
          \frac{\exp(T_0^2 D_j)-1}{\exp(T_0^2 D_0)-1}
\]
by the Gaussian characteristic function. For $T_0=O(\log N)$ the one-step ratio tends to one, contradicting the uniform fractional loss (121). The ratio at $N$ steps tends to $e^{-\pi}$. The comparison uses the actual Fourier envelope and all aliases. Simply dropping every other magnetic square would not justify it.

**Scope.** Equation (121) uses the exact four-link blocks in the true law with the entire exterior fixed, the non-additivity in (119) and the composition on a single Wilson slice. The cell interactions and singular tube modifications described in §24.4 lack this combination, and the scalar models have no such mixed rotation. A local loss could still hold on the visible observables of a model with another slow sector. The comparison is with linear Maxwell theory. The calculation does not exclude all microscopic link noise mechanisms in compact abelian models. In (121) the estimate controls a fraction of the variance. The conditional expectation left after integrating the inward links could still carry the whole late response.

## 30. A bounded reading at the scale of the photon

**PROVED on paper, main comparison.** In (120) use the same slow $v$ but replace $T_0$ by $\sqrt N$ in both theories. This is the normalization at which the linear photon gives a finite nonzero variance by §29.4. Denote the resulting unit complex number by $Z_N$ and the exterior of the inward links by $\mathcal O$. For SU(2), uniformly at $0<t\le A\log N$ and all sufficiently large $N$,
\[
 \begin{split}
      &\mathbb E|\mathbb E[Z_N\mid\mathcal O]|^2
                           \le C e^{-c(\log N)^{2/9}},\\
      &1-C e^{-c(\log N)^{2/9}}\le\operatorname{Var} Z_N\le1,\\
      &\boxed{\displaystyle
        \frac{\|\mathbf1_{[0,E]}(H_{\rm ph})
                         (Z_N-\mathbb E Z_N)\psi\|^2}
             {\operatorname{Var} Z_N}
                       \le C e^{2aE-c(\log N)^{2/9}}.}
 \end{split}                                                   \tag{124}
\]
As before, the first two claims hold also in periodic time. The physical interpretation uses the vacuum. In contrast to (95), **no exponentially rare normalization** is involved. At spacing $a=1/N$ the slice has fixed physical size. The two real components of $Z_N$ are jointly bounded by one at every cutoff. The mechanism uses the nonlinear dependence on the four interior rotations at each site. The reading's dominant fluctuations are at the cutoff. The proof does not show that this bare flux defines a continuum field.

### 30.1 A tail for spatial variation, uniform in the coupling

**PROVED.** Put $l=\lfloor(\log N)^{1/9}\rfloor$. In the geometry of §29,
\[
  \mathbb P\left((v,K_{U^c}v)>C/l^2\right)
                  \le C e^{-c l^2}\qquad(0\le t<\infty).       \tag{125}
\]
We supply the large-$t$ tail needed to improve (123). The argument also explains why positivity in all four directions can be useful here without a claim of a mass gap.

Write $s_p=1-\operatorname{Re} U_p$ as in §29.3. We first show
\[
            \mathbb E \exp(t s_p/2)\le (2+t)^C .              \tag{126}
\]
In any one coordinate of period $m$ view the lattice as a chain of slices in that direction. A mark consisting of reducing from $t$ to $t/2$ the coefficients on a specified set of same-orientation faces, at one position in this coordinate, changes one factor in a trace of $m$ positive transfers. For faces along the coordinate it changes one convolution step, including the scalar normalizations. It preserves positivity because the individual convolution coefficients are positive by (108) and the product commutes with gauge projection by left and right invariance of each copy. For faces transverse to the coordinate it inserts a positive multiplication $D$ at a slice. In this case put $B=\mathcal T^{1/2}D\mathcal T^{1/2}$, and for a changed step put $B$ equal to that step's symmetric transfer. Keep the scalar plaquette constants in the transfer at their actual values. In both cases the modified partition function is $\operatorname{Tr}(B\mathcal T^{m-1})$ and on repeating the change at every position it is $\operatorname{Tr} B^m$ by cyclicity. The kernels are bounded on compact products and the powers used in the traces are summable. For a multiplication insertion one can also use the positive trace-class convolution, by (108) at fixed volume.

In an eigenbasis of $\mathcal T$, scalar Hölder and
$\langle e,B e\rangle^m\le\langle e,B^m e\rangle$ for unit $e$ bound the ratio to the original partition function by
$\big(\operatorname{Tr}B^m/\operatorname{Tr}\mathcal T^m\big)^{1/m}$.
Disseminate the one face along each coordinate successively. At each stage the enlarged set is still at one position for the next coordinate. The final ratio, with all faces of that orientation weakened, is at most $1/Z_0(t)$ because each remaining action cost is nonnegative. The original single-face ratio is at most its $1/V_4$ power. The partition bound of §29.3 gives (126), with bounded $t$ also immediate. This proof works with arbitrary periods at least four.

For $t\le c_0\log N/l^3$, try at least $c(N/l)^3$ disjoint fine cubes of side $2l+O(1)$. The conditional chance that all their individual internal links in any one cube are within $1/l$ of the identity is at least
\[
             \exp[-C l^3(t+\log(2l))]\ge N^{-1}
\]
for small fixed $c_0$ and large $N$. As in §29.3 the probability that all cubes miss is at most $\exp[-c N^2/l^3]$. In a successful cube the same sine trial costs at most $C/l^2$ since each two-link transport is within $C/l$ of identity.

For $t>c_0\log N/l^3$ we have $t\ge c_0 l^6$. In a specified fine spatial cube of the same size, the probability that any spatial plaquette has $s_p>l^{-4}$ is bounded by
$C l^3 (2+t)^C\exp(-t/(2l^4))\le C' e^{-c l^2}$
by (126). In the other case choose frames by coordinate-ordered monotone paths from one corner. To compare with the frame at a neighbor, append that step and exchange it past at most $C l$ other steps. Each adjacent exchange changes the product by a conjugate or inverse of a plaquette within $C/l^2$ of identity, by the deficit bound. Hence in these frames the fine links and two-link products differ from identity by at most $C/l$. The trial and envelope estimates prove (125). In both cases this also bounds the lowest eigenvalue without the envelope.

### 30.2 Many rotations contribute

**PROVED.** For the scalar array $w_x=|v_x|$ the ordinary difference energy is at most $(v,K_{U^c}v)$ by the reverse triangle inequality. On a three-torus,
\[
        \|v\|_\infty^2\le C\big(N^{-3}+(v,K_{U^c}v)\big).       \tag{127}
\]
Indeed the mean of $w$ is at most $N^{-3/2}$. Apply Cauchy–Schwarz in unitary Fourier coordinates to the nonzero frequencies with weights $h(k)$ of §24.4. The other squared factor $N^{-3}\sum_{k\ne0}1/h(k)$ is bounded by a constant, using $h(k)\ge c|n|^2/N^2$ and at most $C j^2$ representatives with $j\le |n|<j+1$. This proves (127).

In (122) use $\theta=\sqrt N\, |v_x|$. Conditional independence gives a squared mean at most
\[
     \exp\left(-c\sum_x
                    \frac{|v_x|^2}{T_0^2/N+|v_x|^2}\right)
              \le \exp\left(\frac{-c}{T_0^2/N+\|v\|_\infty^2}\right).
\]
Equations (125)–(127) now prove the first line of (124), since $T_0^2/N=o(l^{-2})$. The same estimate holds for every nonzero integer harmonic $Z_N^k$, uniformly in $k$, since the fraction only increases with $|k|$. The mean bound gives the variance claim, and also implies that the two real components each have limiting variance $1/2$ by the second harmonic. Thus one can use just the cosine, a real neutral observable, with changed constants. Conditional expectation onto the next spatial slice is a further orthogonal projection. Its centered squared norm is the two-step transfer correlation, which bounds the low-energy share as in (82), now with $e^{2a E}$. This proves (124).

More generally every fixed continuous function on the circle with zero Haar mean has prediction tending to zero in $L^2$ by trigonometric polynomial approximation and the harmonic estimate. In particular the limiting one-slice phase is uniform. The result allows arbitrarily complicated feedback through the coarse connection, including a sign convention for the mode, since all of it was fixed before (122).

### 30.3 Photon and limits of the comparison

**PROVED.** In §29.4 we have $N D_0\to d>0$ by the two low modes and the negligible other aliases. With the present amplitude the complex variance tends to $1-e^{-d}$. The normalized correlations at one and $N$ steps tend respectively to
\[
                  1,\qquad
            \frac{e^{d e^{-\pi}}-1}{e^d-1}>0 .
\]
For the centered cosine replace $\exp(x)-1$ by $\cosh(x)-1$ in the numerator and denominator by the same Gaussian calculation. At $a=1/N$ this forces a positive fraction at bounded physical energy. Indeed the correlation at $N$ steps is at most the fraction through $E$ plus $e^{-E}$, so take $E$ large and fixed. The Wilson fraction in (124) tends to zero. For the photon we have used the linear curl, including the exact cancellation at the interior links, and the trivial adjoint action. This comparison would not follow from ordinary zero total momentum alone.

**ARGUED.** There are two different losses here. In (95) the normalization is supported by rare fields. In (120) and (124) the independent conditional variation takes place on ordinary fields and the normalized reading stays bounded. Both exclude preservation of a photon-like signal by their particular measurement. Neither establishes a lower bound on the support of the full physical Hamiltonian. A very small projection onto a slow state can govern the late ratios, as the finite interval of §28 already cautions.

## 31. The unwrapped flux and simultaneous long waves

**PROVED on paper.** The conclusion does not depend on confusing a large real flux with its value modulo $2\pi$. Set
\[
           X_N(v)=\sqrt N\sum_x v_x\cdot B_x^\square .
\]
Keep the geometry and coupling interval of (124), $l=\lfloor(\log N)^{1/9}\rfloor$. Except on a grid event of probability at most $C e^{-c N^2}$, the conditional distribution of this **real** variable given $\mathcal O$ has density at most $C T_0/\sqrt N$. In particular, for every exterior predictor $D$ and every $h\ge0$,
\[
       \mathbb P\{|X_N(v)-D|\le h\}
                   \le C e^{-c N^2}+ C h T_0/\sqrt N .          \tag{128}
\]
This includes arbitrary additive corrections computed from the full coarse connection or from all other times. In the photon comparison $X_N(v)$ is already known from coarse links and has variance tending to $d$. In the Wilson law (128) rules out tightness on the real line after any such additive correction on this scale. Multiplicative renormalization or a different definition of the field is a separate question.

There is also a joint version of (124). On the good grid one may take $r\le c_8 l^3$ orthonormal long waves $v_1,\ldots,v_r$ as specified below. Their joint phases given $\mathcal O$ have density relative to product uniform circle measure differing from one in supremum norm by at most
\[
                            C e^{-c (\log N)^{4/3}} .           \tag{129}
\]
In particular the right sides for the squared prediction error from uniformity and for the spectral weight in (124) can use $(\log N)^{4/3}$ in place of $(\log N)^{2/9}$ with changed constants. These conclusions use the true four-rotation distribution even for very high harmonics.

### 31.1 Many small spatial eigenvalues with a stronger probability bound

**PROVED.** Except with probability at most $C e^{-c N^2}$, the spatial operator $K_{U^c}$ has at least $l^3$ eigenvalues at most $C_0/l^2$ for a fixed $C_0$. For the lower-$t$ part of §30.1 use cubes separated by at least two coarse steps, retaining at least $c(N/l)^3$ trials. To obtain the stated exponent, strengthen the lower bound $N^{-1}$ there to $N^{-1/2}$ by taking $c_0$ smaller. For any list of $m$ trials the chance of no success is at most $\exp(-m/\sqrt N)$ by the same conditioning. Split the trials into $l^3$ lists of comparable size. The union bound for a failing list gives the claim since $N^{5/2}/l^6$ dominates $N^2$.

For $t>c_0\log N/l^3$ let $S_{\rm sl}$ sum the deficits of **all spatial plaquettes in the slice**. Apply the trace estimate in §30.1 only in time, now simultaneously marking the entire spatial slice. It gives
\[
                 \mathbb E e^{t S_{\rm sl}/2}
                              \le \exp(C N^3\log(2+t)).
\]
Consider the same separated cubes and denote the total spatial deficit internal to one by $S_C$. If $S_C\le l^{-2}$, use the coordinate frames of §30.1. For any forward fine edge in direction $i$ the squared deviation of the framed link from the identity is at most $C l$ times the sum of the deficits exchanged along its path. Each exchanged face has its lower $i$ coordinate equal to the starting $i$ coordinate of the tested edge. In a fixed direction this permits at most $C l^2$ edges for any one face. A given appended step crosses each such face at most once. Consequently the **sum** of the squared link deviations inside the cube is at most $C l^3 S_C$, and the same bound holds for the two-link transports by the triangle inequality. The squared sup norm of the normalized Dirichlet sine trial is at most $C/l^3$, from the one-dimensional sine square sums. Its quotient is at most $C(l^{-2}+S_C)$. This saves a power compared with requiring every individual face to pass a maximum test.

If fewer than half the cubes qualify, $S_{\rm sl}\ge c N^3/l^5$. The probability is at most $\exp(C N^3\log(2+t)-c t N^3/l^5)$, at most $e^{-c'N^3}$ for large $N$ uniformly in $t\ge c_0 l^6$. The ratio $t/\log(2+t)$ is increasing. In either range the successful trial vectors have disjoint supports with no edge between them. Every linear combination satisfies the same quotient bound. The finite-dimensional variational principle proves the assertion.

Define the good grid by this eigenvalue count, which is measurable from $U^c$ alone. Let $V$ be the spectral space through $C_0/l^2$. For every unit vector $u$ in $V$,
\[
                            \|u\|_\infty^2\le C/l^3.             \tag{130}
\]
In fact $u=e^{-l^2 K_{U^c}} w$ with $\|w\|\le e^{C_0}$. Expand the exponential as $e^{-6l^2}$ times the exponential series of the adjacency transports. The pointwise norm is dominated by ordinary spatial heat acting on $|w|$. The squared norm of a row of that heat kernel is
$N^{-3}\sum_k e^{-2l^2 h(k)}\le C/l^3$
by the sine bound of (127) and comparison of each one-dimensional Gaussian sum with its integral. This proves (130) without a cost for the number of modes. It also holds on the whole space $a V$ obtained by multiplying by the envelope of §29.1, since the envelope is between $1/2$ and $3/2$.

Take any real orthonormal list from $aV$ on this event, chosen using the coarse links. The list can start with the specified $v$ of §29.1, with other vectors obtained by projecting the same generating list and orthogonalizing. One may complete it arbitrarily in the full space on the exceptional event, keeping the first vector. This gives the asserted number of directions. All unit combinations have energy at most $C/l^2$ and satisfy (130) on the good grid.

### 31.2 A high-frequency estimate in the same conditional law

**PROVED.** Uniformly in the exterior and the unit $z$ of (122) there is $c_9>0$ such that
\[
          |\nu e^{i\theta f}|
                       \le (1+\theta^2/T_0^2)^{-c_9}.          \tag{131}
\]
The strip proof in §29.2 gave $\nu\{|d f|\le y/\sqrt{T_0}\}\le C y$ for all $y>0$. In the vector field there replace $T_0^{-1}$ in the denominator by $\eta^2/T_0$ with $0<\eta\le1$. Its divergence has norm at most $C T_0/\eta^2$ by the same derivative calculation. The mean deficit of its pairing with $d f$ from one is at most $C\eta$. Indeed integrate first on $|d f|\sqrt{T_0}\le\eta$, and then on the intervals $[2^j\eta,2^{j+1}\eta]$ using $2^{-2j}$ times the strip bound. Direct integration by parts on $e^{i\theta f}$ therefore gives
\[
       |\nu e^{i\theta f}|\le C\eta+C T_0/(|\theta|\eta^2).
\]
For $|\theta|\ge T_0$ take $\eta=(T_0/|\theta|)^{1/3}$. For sufficiently large $|\theta|/T_0$ this yields (131) with a small exponent. On the remaining bounded interval use (122), since $x/(1+x)$ dominates a fixed multiple of $\log(1+x)$ on each bounded nonnegative interval.

### 31.3 Real density and all harmonics

**PROVED.** For the list above and $\xi\in\mathbb R^r$ take the characteristic function in direction $\xi$. On the good grid apply (131) to the unit combination $v'=\sum_j \xi_j v_j/|\xi|$ for $\xi\ne0$. Put $m=C/l^3$ from (130). Concavity of $\log(1+u x)$ on $[0,m]$ bounds it below by $x\log(1+u m)/m$. Summing over the sites gives
\[
  \left|\mathbb E\left[e^{i\sum_j \xi_j X_N(v_j)}
                                      \mid\mathcal O\right]\right|
          \le (1+m N|\xi|^2/T_0^2)^{-c_9/m}.                  \tag{132}
\]
For one reading integrate the right side over the real line. After the change of variables $y=\sqrt{mN}\xi/T_0$ the integral in $y$ is at most $C\sqrt m$. Use $\log(1+y^2)\ge y^2/2$ up to one and $1+y^2\ge2|y|$ beyond it. Fourier inversion gives the claimed density bound (or convolve first with a narrow Gaussian and pass to the limit in intervals). This proves (128).

For the torus of phases sum (132) over nonzero integer vectors. Set $P=c_9/m$ and $L=mN/T_0^2\ge N^{1/2}$ for large $N$. In the shell $|\xi|_\infty=k\ge1$ use the upper bound $(3k)^r$ on the count and $(L k^2)^{-P}$ on each value. With $c_8$ sufficiently small, $r\le P$, so the sum is at most $C 3^r L^{-P}\le C e^{-c(\log N)^{4/3}}$. The absolutely convergent Fourier series has the required density, by uniqueness on trigonometric polynomials. This proves (129). The exceptional grid event has probability at most $C e^{-c N^2}$, so the improved prediction and spectral bounds follow for the bounded phase and its two components. The same argument bounds the prediction of any uniformly bounded, product-Haar-centered function of the chosen phases, even if that function is chosen using the coarse grid. A lower bound on its Haar variance is needed to pass to a normalized statement.

## 32. Waves across the full physical box

**PROVED on paper.** There is a simpler and stronger estimate if the wavelength is prescribed for a neutral scalar. It needs no spatial eigenvalue estimate. In the SU(2) geometry of §29 choose unit color axes $n_x$ by **any** gauge-covariant rule on the entire coarse grid. Form the gauge-invariant scalar
\[
                       b_x=n_x\cdot B_x^\square .
\]
For example first run spatial Wilson flow on the **coarse** connection for time $\alpha N^2$ in coarse lattice units, $\alpha>0$ fixed, and take the unit direction of the imaginary part of its 12 plaquette at each site. This prescription is translation covariant on the coarse grid. At each finite size the coarse link law is absolutely continuous, the smooth flow is invertible and the zero imaginary parts have Haar probability zero. These directions are well defined almost surely. This example allows a physical flow time for **selecting the measuring axes only**. All four elementary magnetic readings are still taken on the original fine field.

Let $a_1,\ldots,a_r$ be any real orthonormal spatial Fourier waves on the $N^3$ grid, using real sine and cosine representatives or the constant wave. Use waves with $|a_j(x)|\le\sqrt{2/N^3}$, and put
\[
         X_j=\sqrt N\sum_x a_j(x)b_x,\qquad Z_j=e^{i X_j}.
\]
For $0<t\le A\log N$ one may take up to $c_{10} N^{3/2}$ such waves simultaneously. With **every exterior fixed** for which the axes are defined,
\[
  \boxed{\displaystyle
   \left\|\frac{d\,\operatorname{Law}((Z_j)_{1\le j\le r}
                       \mid\mathcal O)}{d\,\mathrm{Haar}}-1\right\|_\infty
                   \le C\exp[-c N/(1+t)^2].}                  \tag{133}
\]
Each real $X_j$ also has conditional density bounded by $C(1+t)/\sqrt N$. In particular these statements have no rare grid exception. For a single $j$ the physical low-energy share in (124) is at most
\[
                         C e^{\,2aE-c N/(1+t)^2}.              \tag{134}
\]
This follows also for the real sine and cosine readings. In the joint version any function of the phases with uniform-circle-product mean zero and norm one has conditional mean at most the right side of (133) and conditional second moment within that bound of one, by integration against the density. Thus (134) holds for this entire subspace after centering in the Wilson law. There is no requirement of polynomial degree or bounded amplitude on the functions of the phases. The conditional assertions apply also for axes chosen with additional parameters known in the exterior. The physical claim uses axes on a single spatial slice.

**Proof.** For $v_j(x)=a_j(x)n_x$ the squared pointwise norm of every unit combination is at most $m=2r/N^3$ by Cauchy–Schwarz. Equation (132) holds with this $m$ for all exteriors by its proof. The real density estimate follows as before. For the Fourier sum put $P=c_9/m$, $L=m N/T_0^2$. We have $P L=c_9 N/T_0^2$, and $P\ge4r$ for sufficiently small $c_{10}$. In the range $L|k|^2\le1$ each nonzero integer vector contributes at most $e^{-P L |k|^2/2}$. The sum is bounded by $(1+C e^{-PL/2})^r-1\le C e^{-PL/4}$ for large $N$, by the one-dimensional geometric tail and $r\le N^{3/2}$. In the other range use shells
$2^j\le\sqrt L |k|<2^{j+1}$, $j\ge0$.
The multiplier is at most $(1+4^j)^{-P}$. Counting points by a containing cube would cost a growing logarithm in the exponent per coordinate when $r$ is as large as $c_{10} N^{3/2}$. Use the following ball count instead.

For radius $D$ in $\mathbb R^r$ disjoint unit cubes give at most
$(C(1+D/\sqrt r))^r$ lattice points. Enclose the cubes in a ball enlarged by $\sqrt r/2$ and bound the volume of the unit ball by $(C/\sqrt r)^r$ by integrating $e^{-r|x|^2}$. Thus the shell cost is at most
\[
              2^{jr}\big(C(1+1/\sqrt{Lr})\big)^r .
\]
Now $1/\sqrt{Lr}=T_0 N/(\sqrt2 r)$. For $r\le N^{5/4}$, $r/P\le C N^{-1/2}$ absorbs even $C\log N$. For $N^{5/4}<r\le c_{10} N^{3/2}$ the expression inside the parentheses is bounded absolutely, and $r/P$ can be made sufficiently small. Hence the parenthesis to power $r$ costs at most $2^{P/2}$. Using $1+4^j\ge2^{j+1}$ and summing gives $C 2^{-P/2}$. Since $P\ge c N^{3/2}$, the first range dominates the resulting upper bound. Absolute Fourier inversion proves (133).

**Photon control.** Take just the real cosine through one period along direction 1, with the abelian direction $n_x=1$. The calculation in §29.4 is unchanged except for the constant amplitude of the two surviving Fourier coefficients. Thus the conclusions of §30.3 hold with another strictly positive $d$. The scalar wavelength is the whole box. No claim is made that the selected nonabelian axes are parallel in the original connection. For such a claim one must use a transport estimate such as (125).

### Continuing the physical calculation

**FAILED / first unproved step.** For (95) the loss bound is sharp in the exponent through logarithmically many steps, while (134) reaches arbitrary later times as an upper bound for a different class of measurements. Neither result controls the spectrum seen by a neutral reading whose signal survives refinement. In particular (134) applies to a phase or functions of phases, and (128) to the resolution attainable on the real line. They do not bound the correlation of the real flux divided by its own standard deviation. A growing random conditional mean could dominate that variance.

**ARGUED, next calculation.** In (119) set $D_x=B_x^\square-\operatorname{Im}W_x$. This difference is lost by linear abelian integration. In the Wilson law the term $\operatorname{Im}W_x$ is known on the coarse grid, so subtracting it leaves (128), (132) and (133) unchanged up to the known translation. For the unwrapped disturbance the next quantity to evaluate is
\[
        \mathbb E\left|\sum_x a(x)n_x\cdot
                  \big(\mathbb E[D_x\mid\mathcal O]
                            -\mathbb E[D_x\mid U^c]\big)\right|^2 .
\]
First compare it with the sum of the conditional variances from the inward links, for one Fourier wave and an axis selected on a coarser grid. The four-link calculation controls the latter. The former contains the simultaneous dependence on both neighboring time slices. A useful next attack is to condition on the fine boundary paths also and vary the two temporal staples, keeping the antisymmetric commutator in the four-face product before taking absolute values. The subsequent task is to control the surviving coarse conditional mean across scales. Neither quantity has been assigned a decay rate here. This is a reason to continue the job.

## 33. Making the time and diagonal reflections coexist

**ARGUED, change of attack.** For the variance question in §32 I will constrain the *whole* predicted part by its correlations, without estimating the two terms of its conditional mean separately. A spatially odd reading has a negative spatial correlation in a coordinate direction. If one can fold a pair separated in time through a diagonal, the magnitude of that negative correlation can pay for positive time correlations. This gives a time sum, including times arbitrarily far from the source. It will work even for a nonlocal plane of the field. A second step uses the actual local curvature law to compare this sum to the variance of one long real wave.

**FAILED geometry.** On an ordinary equal-sided torus the diagonal through the origin has a nonseparating fixed set. On the parallel cut a half-period away the reflection can act by a translation within the cut. Treating the second boundary as pointwise fixed in a reflection proof would be an error. Nor will I presume the uniqueness of an infinite-volume state.

**PROVED, state construction.** For each $0<t<\infty$ there exists a translation-invariant SU(2) Wilson Gibbs state on $\mathbb Z^4$ with the following properties. Label the coordinates $(u,x,y,z)$, with time $u$. The log weight per plaquette is $t\operatorname{Re}U_p$. There is reflection invariance and reflection positivity in all coordinate site planes, and in the diagonals $u\pm x=j$ for every integer $j$. There is also time reflection positivity about half-integers on gauge-invariant functions. This is one state for all readings used below, with no limit involving their separation in its construction. One can keep $y,z$ periodic of any even periods at least four instead. In the fully infinite case the construction singles out the pair $(u,x)$. I do not claim full hypercubic invariance or equality with any particular periodic limit.

### 33.1 Removing the boundary in two directions

**Proof.** Keep $y,z$ periodic for now. On the remaining infinite two-dimensional lattice penalize a face $p$ by assigning it coupling
\[
 b_p=t f_L(w_p),\qquad
 f_L(w)=
 \begin{cases}
  1 & |w|\le 1,\\
  1-\log |w|/\log L & 1< |w|< L,\\
  0 & |w|\ge L ,
 \end{cases}                                                    \tag{135}
\]
where $w_p$ is the $(u,x)$ projection of the face center. Use product probability Haar for all links including the free exterior. There are finitely many nonzero couplings. On every translate of the unit square lattice occurring here,
\[
                  \sum_w|\Delta_2 f_L(w)|\le C/\log L .
\]
Indeed in the fixed inner disk of radius three all differences are $O(1/\log L)$. Within distance two of the outer circle they are $O(1/(L\log L))$, at $O(L)$ points by disjoint unit squares. Elsewhere inside, the two continuous second derivatives sum to zero. Taylor expansion of the two symmetric second differences leaves an error bounded by $C |w|^{-4}/\log L$, since all fourth derivatives of $\log |w|$ have that decay before dividing by $\log L$. Summation in unit annuli proves the claim. The cancellation is in the **sum over the two directions before the absolute value**.

Let $P$ denote the law and $P_e$ its integer translate by a unit step in this pair of directions. The normalizers agree. For the relative entropy $D$ one has
\[
 0\le \sum_{e=\pm\hat u,\pm\hat x}D(P\Vert P_e)
    =-\sum_p t\,\mathbb E_P[\operatorname{Re}U_p]\Delta_2 f_L(w_p)
    \le C\,t\,|\Lambda_{yz}|/\log L .                            \tag{136}
\]
Here $\Lambda_{yz}$ is the transverse torus. Each entropy is nonnegative by Jensen. Each translate is thus close in total variation. For densities $p,q$, Jensen gives $\int\sqrt{pq}\ge e^{-D(p\Vert q)/2}$ and Cauchy–Schwarz on $(\sqrt p-\sqrt q)(\sqrt p+\sqrt q)$ gives the assertion. This proof has no assumption on how the fields respond to an exterior perturbation.

Take a subsequential weak limit by compactness of the countable product of compact link spaces. It is translation invariant by (136), and gauge invariant. On every finite set of links the conditional expectation operator integrating those links against their incident plaquettes converges on continuous cylinder functions uniformly in the other links, by uniform convergence of the finitely many coefficients and positivity of the normalizers. Passing its integral identity against any continuous exterior cylinder function to the limit proves the exact homogeneous Gibbs specification, by approximation and the measure uniqueness on cylinder sets. After the first limit, take the transverse periods to infinity by another subsequence, using local marginals. The same conditional identity holds once the neighborhood embeds, and the symmetries and positivity below pass as well. The factor $|\Lambda_{yz}|$ in (136) is harmless in this order.

### 33.2 Positivity and the time Hilbert space

**PROVED.** Write $\theta$ for a geometric reflection acting on functions by pullback with oriented links inverted when necessary. Positivity means $\mathbb E[\overline{\theta F} F]\ge0$ for functions of links in the closed positive half, with the stated gauge restriction for half-integers. For coordinate site planes through zero the halves in (135) factor given the links in the plane, yielding an averaged absolute square. In a periodic transverse direction take both fixed site planes. For the diagonal $u=x$, links have both endpoints on one closed side. A plaquette meeting both open sides must be a $ux$ face. Its two diagonal vertices on the plane are joined by the two paths around it with products $A$ and $\theta A$, oriented from the same endpoint. Its weight is
\[
           \exp(b_p\, A\cdot\theta A)
        =\sum_{k\ge0}\frac{b_p^k}{k!}
                  \langle A^{\otimes k},(\theta A)^{\otimes k}\rangle ,
\]
in real quaternion coordinates. Expand all such weights, absolutely at each finite $L$. The remaining weights are reflected pairs or on the plane. Integrate separately on the two sides given plane links to obtain a sum of nonnegative multiples of absolute squares. This also treats $u=-x$ by an axis reflection. The symmetries of (135) suffice. Integer translations in the limit give all the translated planes.

For the plane $u=1/2$ take the normalized geometric mean of the densities of $P$ and $P_{\hat u}$. It has the arithmetic mean couplings, is reflection symmetric about that plane and is still close to $P$ in total variation by the affinity estimate after (136) and Cauchy–Schwarz. Set the crossing time links to one by a change of gauge on the upper half. More explicitly, condition on those links and multiply at their upper endpoints by the group elements that make them one, changing all incident half links accordingly. Product Haar is unchanged and gauge-invariant half readings are unchanged. The crossing plaquettes now have the same dot-product kernel on their two spatial links. The preceding expansion proves positivity. The limit therefore has both kinds of time positivity. All statements pass first on continuous local functions. Extension to square-integrable local readings follows by density and ordinary Cauchy–Schwarz, averaging approximants over vertex gauges if needed.

Use invariant functions supported on $u\ge0$, with inner product $\mathbb E[\overline{\theta_0 F}\,G]$ for reflection at zero. Quotient out null vectors and complete. Forward unit translation $P_1$ is symmetric by translation invariance, and positive by the half-plane argument. It is contractive. Indeed $h_n=\|P_1^n F\|_{\rm refl}^2$ is bounded by the ordinary second moment and $h_n^2\le h_{n-1}h_{n+1}$ by symmetry and Cauchy–Schwarz for $n\ge1$. A strict increase would force unbounded growth, and $h_0=0$ forces $h_1=0$. Thus the translation descends and extends to a positive self-adjoint contraction. For a time-zero reading $F$ its squared norm equals $\mathbb E|F|^2$ and
\[
       G_F(j)=\mathbb E[\overline F\,\tau_{j\hat u}F]
              =\int_{[0,1]}\lambda^j\,d\sigma_F(\lambda).       \tag{137}
\]
Here $\tau_v$ translates a reading to $v$ and $\sigma_F$ is its spectral measure for $P_1$. Use $aE=-\log\lambda$ with a possible zero eigenvalue assigned infinite energy. No assumption of a simple vacuum, injectivity or a continuum limit is involved.

## 39. Light, the other weights and the physical scope

### 39.1 A wave which separates the laws

**PROVED.** To state the comparison rule in (144) in any oriented real color space of dimension $d$ here, take the oriented normal to the first $d-1$ auxiliary vectors of the ordered list $C_+,C_-$. Use its unit normalization for $F$ and its original length for $J$. In three colors this is exactly (144). In one color the list used is empty, the oriented normal is $+1$, and both readings are just the sum of the four signed linear curls. Changing the fixed abelian orientation reverses the reading with no effect on its autocorrelation. This test concerns one photon. It is not a test against a product of three photons with a separately imposed random color frame. In particular the $z$-odd exchange in §36 has disappeared for one color.

Use the free photon of §24.4 in infinite space, with Haar frequency measure $d^3 k/(2\pi)^3$ in $[-\pi,\pi]^3$. For (144) the four curls give the elementary $12$ curl times $(1+e^{-ik_1})(1+e^{-ik_2})$ since the four signs adjust their orientations. Thus the multiplier on the covariance at time $j$ is
\[
       w_B(k)e^{-j\omega(k)},\qquad
       w_B(k)=|1+e^{-ik_1}|^2|1+e^{-ik_2}|^2
              \frac{|e^{ik_1}-1|^2+|e^{ik_2}-1|^2}{2\sinh\omega(k)},
\]
by the time difference equation there. Let $f$ be a real nonzero smooth compactly supported function on $\mathbb R^3$, for instance a smooth window times one cosine, and take
\[
                     h_v=R^{-3/2} f(v/R).
\]
For $j_R/R\to s\ge0$,
\[
 R\, G^{\rm light}_{Y_h}(j_R)\longrightarrow
      \int_{\mathbb R^3} |\widehat f(p)|^2\,
       8\frac{p_1^2+p_2^2}{|p|}\,e^{-s|p|}
                                     \frac{d^3p}{(2\pi)^3}>0 . \tag{160}
\]
Indeed at $k=p/R$ the normalized transform $R^{-3/2}\sum h_v e^{ik\cdot v}$ tends to the continuous Fourier transform by Riemann sums. It is bounded by $C_j(1+|p|)^{-j}$ for every fixed integer $j$ on the scaled Brillouin cube. Take $j$ differences in a coordinate of largest $|p_i|$, using the derivative bound on $f$ and $|e^{ip_i/R}-1|\ge2|p_i|/(\pi R)$. The multiplier $Rw_B(p/R)$ is bounded by $C|p|$ and tends to the displayed angular factor, and $R\omega(p/R)\to |p|$. This proves convergence by domination. Positivity follows from nonvanishing of the transform in $L^2$ and the zero set of the angular factor having measure zero.

Take $j_R=R$ and divide by the limit with $j_R=0$. At $a=1/R$ this gives a **strictly positive fraction of the correlation at one physical time unit**. The Wilson bound (146) tends to zero at this time, even if $t$ varies arbitrarily along the sequence. As in §30.3 the photon ratio gives positive spectral weight at some bounded physical energies. Thus both conclusions of (146) fail for this light wave. The source envelope and the four elementary curls have been kept in the comparison.

### 39.2 The inverse square alone cannot exclude a photon

**PROVED.** On the geometry with two finite periodic transverse directions take their normalized constant wave and use the same photon reading. Only $k_1=k$ remains and
\[
       w_B(k,0,0)=\frac{16\sin^2 k}{2\sinh\omega(k,0,0)}
                  =8|k|+O(|k|^3)
\]
near zero. The integral of $w_B(k,0,0)e^{-j\omega}$ against $dk/(2\pi)$ is asymptotic to $8/(\pi j^2)$ by the same scaling and exponential domination. At spatial separation $j$ in $x$, zero time, replace the exponential by $\cos(jk)$. The result is asymptotic to $-8/(\pi j^2)$: integrate twice by parts on $[0,\pi]$, using right derivative eight at zero, zero derivative at $\pi$ by periodic smoothness there, and the vanishing integral against $\cos(jk)$ of the integrable second derivative in the limit. This last fact follows by approximating by step functions. By the interchange symmetry of the Euclidean Maxwell curls, or directly by rotating the Gaussian difference form, the second signed orientation contributes the negative of that spatial correlation. In this projection both curls are differences of the same transverse potential in $u,x$ with covariance given by the inverse of the two-dimensional difference Laplacian on differences, symmetric in $u,x$. Hence $P_n$ is asymptotic to $16/(\pi(2n)^2)$. No higher universal power than (150) follows for this class including free light.

**ARGUED.** The useful distinction is that (150) constrains the *surviving* pair at separated times, while the stronger discrimination from light in (146) uses the true three-color Wilson variance. The two conclusions cannot be multiplied to improve the power at positive time. Equation (145) shows exactly the role of microscopic variance in the second conclusion. In particular the $T^{-p}$ scale is already generated by two independent link variations. I have not proved that any of (144) has a nonzero physical spectral limit under multiplicative field renormalization.

### 39.3 Which hypotheses distinguish the other examples?

**CITED definitions, ARGUED comparison.** In row 2732 §4.9 the cell-sign interaction changes the full conditional law. The double centering in (147)–(149) uses independence even given the entire exterior. The transfer and diagonal proofs also use reflections through elementary planes, including the two-link factorizations on the diagonal, for unbounded numbers of insertions. The cell interaction does not give those Wilson factorizations. In §4.10 the tube example has singular face laws and deleted interactions on selected lines and lacks full translation symmetry. In particular (143) and the two private Haar changes with bounded scaled densities at every center cannot be assumed on its grid. In row 2744 §14.1 the two scalar stresses have neither the color normal nor the link law. I do not assert that every visible two-point bound fails in these examples. Laws agreeing on a slab necessarily agree on the corresponding short correlations. None of the estimates precludes another hidden light sector. No Ising or compact-photon theorem is needed for these comparisons.

## 40. Fourth power after a positive delay for a single plaquette energy difference

**PROVED on paper, main delayed estimate.** There is a stronger cancellation for a different symmetry. It gives a fourth power and uses **one reading's own delayed norm**. The log weight, homogeneous state and distinguished pair of directions are those in §33. Take a real invariant function $F$ supported in $|u|,|x|\le r$ with the following parities for some sign $\eta$:
\[
    \theta_u F=\theta_x F=\eta F,\qquad F^s=-\eta F .          \tag{161}
\]
The two reflections are through the origin and $s$ interchanges $u,x$. As before $y,z$ are unrestricted. With $P_n=\eta\,\mathbb E[F\,\tau_{2n\hat u}F]$ in this section, for integers $N\ge m\ge r\ge 1$,
\[
        \boxed{\displaystyle
                 0\le P_N \le C \left(\frac mN\right)^4 P_m .}  \tag{162}
\]
Equivalently as an upper estimate on low spectral weight, the vector obtained by placing this reading at time $m$ satisfies
\[
   \boxed{\displaystyle
      \sigma_m\{E\le E_*\}\le C\min\{1,(am E_*)^4\} P_m .}      \tag{163}
\]
Here $\sigma_m$ is the spectral measure of $\tau_{m\hat u}F$ in the time Hilbert space. Its mass is $P_m$. The proof of (163) from (162) is exactly the exponential test after (151). In particular arbitrarily small bare overlap cancels in the ratio, provided $P_m>0$. There is no dependence on the bare coupling. The denominator may be measured after a prescribed nonzero physical time $2am$.

**Concrete Wilson readings.** For $i=u,x$ let $L_i$ be the sum over the four signed $iy$ plaquettes based at the insertion point of $1-\operatorname{Re}U_p$. Take
\[
                       F=L_x-L_u .                             \tag{164}
\]
This has $\eta=1$ and $r=1$. Another example, with $\eta=-1$, is the dot product of the two signed magnetic vectors in the $uy$ and $xy$ planes, each defined as $B$ in (144) with the appropriate axes. The two vectors are interchanged under $s$, and each reflection in (161) changes one sign. Arbitrary real transverse waves of either example preserve (161), including normalized sums over the full transverse torus if it is kept finite. The two temporal faces on either side of the slice in these clovers are important. The statement is about these functions of the actual links. No identification with a renormalized stress tensor is assumed.

The symmetry also permits measurements at physical size. For example replace each face in (164) by a square of side $b$ or take a real sum of translates with a smooth window even in $u,x$ and invariant under their interchange. Use $r$ containing the resulting support. One may instead compute a gauge-invariant function in a symmetric block after any smoothing within it that commutes with these reflections, and take the component (161). The assertion holds with the **same** $C$ for every such choice. Nonzero overlap in a continuum limit is a separate issue.

### 40.1 The two kernels and one additional identity

**Proof.** Use
\[
    H(v,w)=\eta\,\mathbb E[F\,\tau_{v\hat u+w\hat x} F],\qquad
    K(n,l)=H(2n,2l),\qquad
    L(n,l)=-H(2n+2l,2n-2l).
\]
Here $H$ is even in both arguments and invariant under interchange. The minus in $L$ is forced by (161), since reflection in $u+x=0$ acts by $-\eta$ on $F$. The two positive spectral representations (153) follow using just $F$ in place of the complex vectors of §37. In particular both kernels are real, even in $l$, and **symmetric in $n,l$**. For $L$ the last symmetry follows from evenness of $H$ in its second coordinate. Write $D_n=L(n,0)$. Thus
\[
    K(n,0)=P_n,\quad -K(n,n)=D_n,\qquad
    L(n,0)=D_n,\quad -L(n,n)=P_{2n}.                             \tag{165}
\]
The nonnegative sequences $P,D$ decrease for $n\ge m$ and $D_n\le P_n$. The extra identity for either kernel $M$ is
\[
                         M(n+1,n)-M(n,n+1)=0 .                 \tag{166}
\]
Retaining this exact one-step difference in the integral will give the full power four.

### 40.2 Summation up to the third power

**PROVED.** With $A_n=M(n,0)$ and $B_n=-M(n,n)$, use the weights
\[
  T_j(A;\epsilon)=\sum_{n\ge m}\binom{n-m+j}{j}e^{-\epsilon n}A_n,
       \qquad S_j(A;\epsilon)=\sum_{n\ge m} n^j e^{-\epsilon n}A_n.
\]
For $j\ge1$ fixed, the difference between $S_j$ and $j!T_j$ in absolute value is bounded by $C_j m S_{j-1}$ on nonnegative arguments, by changing the factors $n-m+i$ to $n$ one by one. The $j=0$ weights agree. The binomial weights give an exact geometric power.

With $q,z,w,d$ as in §37.2, the integrand for $T_j(B;\epsilon)$ after removing $e^{-\epsilon m}$ is
\[
                   -\operatorname{Re}\frac{e^{im\theta}}{w^{j+1}} .
\]
For $T_j(A;\epsilon)$ it is $(1-q)^{-j-1}$. Write $\phi=\arctan(f/d)$ with $w=d-if$. For $k=1,2,3$,
\[
             -\operatorname{Re} w^{-k}\le
                              c_k (1-q)^{-k},\qquad
             (c_1,c_2,c_3)=(0,1/8,1/4).                       \tag{167}
\]
Indeed maximize $-\cos^k\phi\cos(k\phi)$ on $[-\pi/2,\pi/2]$. Its derivative is $k\cos^{k-1}\phi\sin((k+1)\phi)$, so for $k\ge2$ the first maximum is $\cos^{k+1}(\pi/(k+1))$ and the later ones are no larger. The same formula gives $27/64$ for $k=5$, used below. The phase $e^{im\theta}$ costs at most $2m(1-q)^{-j}$ by the bound after (155).

Consequently, successively for $j=0,1,2$,
\[
                   \sum_{n\ge m} n^j P_n\le C_j m^{j+1}P_m .  \tag{168}
\]
Here are details of the induction. At each stage, for both pairs $(A,B)=(P,D),(D,P^{(2)})$, integration and conversion of weights give
\[
      S_j(B;\epsilon)\le c_{j+1} S_j(A;\epsilon)+C_j m^{j+1}P_m.
\]
For $j=0$ the phase error is at most $2m A_m$. Otherwise all errors are bounded by $C_j m S_{j-1}(P;\epsilon)$ since $P_{2n},D_n\le P_n$. This uses only the preceding stage. Applying twice gives $c_{j+1}^2$ in front of $S_j(P;\epsilon)$. In reverse,
\[
       S_j(P;\epsilon/2)\le
                2^{j+1} S_j(P^{(2)};\epsilon)+C_j m^{j+1}P_m . \tag{169}
\]
Group $2n$ and $2n+1$ as in §37.3, using $(2n+1)^j-(2n)^j\le C_j n^{j-1}$ for positive $j$ and absorbing the first $m$ terms. Since $2^{j+1}c_{j+1}^2<1$ in these three cases, absorption followed by monotone convergence proves (168).

### 40.3 Reaching four

**FAILED shortcut.** The direct coefficient for $k=4$ from the same cosine maximization is $\cos^5(\pi/5)>1/4$, too large for (169). The following correction removes the excess and controls its interaction with the damping at the same time.

**PROVED.** In the integral for $T_3(B;\epsilon)$ add minus $2/3$ times the sum of (166) with the $T_4$ weights. The value does not change. After factoring out $e^{-\epsilon m}$ the integrand is now
\[
      -\operatorname{Re}\ e^{im\theta}
              \left(\frac1{w^4}+\frac23\frac{b-e^{i\theta}}{w^5}\right).
                                                                    \tag{170}
\]
Note that (166) gives the **undamped** variable $b$ here. Put $\delta=1-e^{-\epsilon}$ and $h=b\delta=b-q$, so $0\le h\le\min\{\epsilon,1-q\}$. We have the exact identity
\[
          b-e^{i\theta}=-\overline w+h+(1-q)(1-e^{i\theta}) .
\]
Since $|1-e^{i\theta}|\le2|w|$, the last term is bounded by $2|w|^2$. Also $|b-e^{i\theta}|\le3|w|$. Removing the phase in (170) and dropping the last term in this identity therefore costs at most $C m(1-q)^{-3}$.

The main inequality is
\[
    -\operatorname{Re}\left(w^{-4}-\frac23\overline w\,w^{-5}\right)
                              \le \tfrac14(1-q)^{-4}.           \tag{171}
\]
Indeed write $y=f/d$. After using $1/(4d^4)$ on the right and multiplying the difference of right and left by $d^4(1+y^2)^5$, the result by expansion is
\[
            \frac{(y^2-1)^2
                   (3y^6+21y^4+89y^2+7)}{12}\ge0.
\]
This is the additional cancellation. For the remaining term use (167) at $k=5$, giving
\[
              -\tfrac23 h\operatorname{Re}w^{-5}
                      \le \tfrac9{32}\epsilon(1-q)^{-5}.
\]
Integration gives, for both pairs,
\[
  T_3(B;\epsilon)\le\tfrac14 T_3(A;\epsilon)
                 +\tfrac9{32}\epsilon T_4(A;\epsilon)
                 +C m T_2(A;\epsilon).
\]
Since $\binom{n-m+4}4/\binom{n-m+3}3=(n-m+4)/4\le(n+3)/4$, one must retain the harmless constant in this conversion. For the $n/4$ part, $1+(9/32)\epsilon n\le e^{(9/32)\epsilon n}$. The extra term costs at most $C\epsilon T_3(A;\epsilon)\le C S_2(P;0)$ by $\epsilon n e^{-\epsilon n}\le1$ and the binomial bound. Thus by (168) and the weight conversion, with $\gamma=23/32$,
\[
      S_3(B;\epsilon)
           \le\tfrac14 S_3(A;\gamma\epsilon)+C m^4 P_m .         \tag{172}
\]
This damping shift is essential. Apply (172) twice and use (169) at $j=3$, justified by (168). The result is
\[
         S_3(P;\epsilon/2)-S_3(P;\gamma^2\epsilon)
                                           \le C m^4 P_m .
\]
Here $\gamma^2=529/1024>1/2$. For $\epsilon=1/N$ and $N\ge2m$, the terms with $N/2\le n\le N$ on the left dominate $cN^4P_N$ because the exponential difference has positive minimum on the corresponding closed interval. For the remaining $N$ use monotonicity. This proves (162).

### 40.4 Summation over the remaining space direction

**PROVED.** For the same $F$ define $Y=\sum_l h_l\tau_{2l\hat x}F$. For complex $h$ of finite support and $N\ge m$,
\[
     0\le \eta\,\mathbb E[\overline Y\,\tau_{2N\hat u}Y]
              \le C\,\frac{m^4}{N^3}\, P_m\sum_l|h_l|^2.       \tag{173}
\]
Indeed $|K(N,l)|\le P_N$ by (153), and for $|l|>N$ interchange to bound it by $P_{|l|}$. Equation (162) bounds the absolute row sum by $C m^4 P_m/N^3$ by the convergent fourth-power tail. Use $2|h_i h_j|\le |h_i|^2+|h_j|^2$. For all translates use two parity lists as in §38. In particular, in units $mP_m\sum |h_l|^2$ the low-energy weight of the shifted wave is at most $C\min\{1,(am E_*)^3\}$ by the argument of (151). The loss of a power in (173) is for summing along $x$, regardless of the transverse area.

## 41. Strict survival of the delayed signal before refinement

**PROVED.** For (164) the denominator in (162) is strictly positive at **every** integer $m\ge1$, for every $0<t<\infty$ in the constructed infinite state. In fact this holds for any nonnegative nonempty finite sum of translates of (164) with centers on a common time slice and separated by at least five in maximum spatial distance. The squared norm meant here is $\mathbb E[F\,\tau_{2m\hat u}F]$ for the sum, with reflection in time. The centers need not be separated for the smoothed wave in §41.3.

### 41.1 Moving a putative zero toward the source

**Proof.** Call a bounded invariant local $F$ invisible from slice $j$ if $\mathbb E[F H]=0$ for all bounded local $H$ on $u\ge j$. For $F$ even in time as here, zero reflected norm at $m$ implies invisibility from $m$ by reflection Cauchy–Schwarz at $u=m$. Gauge averaging the test if necessary preserves the support and suffices for arbitrary $H$. We show that if $F$ is supported on $u\le j-1$ then invisibility from $j$ implies invisibility from $j-1$.

Take any finite collection of spatial links in plane $j-1$ with values denoted by $U$, and their translates in plane $j$ denoted by $V$. Fix the crossing time links at their endpoints to one by a gauge change on the **lower** endpoints, including any additional finite list of crossing links needed for the test. This can be done by using the original value of the outgoing time link to choose the inverse multiplier there. The upper field is untouched and $F$ is unchanged. Equivalently use the pushforward to these gauge-fixed variables. The local Haar integrations below still apply: conditional on the fixed time links the gauge change is a product of Haar isometries on every other link, and every affected plaquette is transformed by the same vertex gauges. This argument requires only the local Gibbs identity.

Remove, by a positive bounded multiplier $D$ supported on $u\ge j$, the weights of all faces entirely there that contain a link of $V$. Under the law reweighted by $D$ the only remaining dependence of the density on $V$ is
\[
                 K(U,V)=\prod_e e^{t U_e\cdot V_e}.            \tag{174}
\]
Indeed each upper spatial link has just one backward temporal plaquette. Thus for every bounded local test on the rest of the upper field the signed measure in $U$ obtained by integrating $F$ times that test against the remaining law, with (174) stripped off, has zero transform by (174). This follows by testing invisibility with $D$ times that upper test times arbitrary functions of $V$, and then by continuity of the transform. To formalize stripping, multiply the gauge-fixed measure by $D/K$ without normalizing. Its $V$ coordinates are independent product Haar and independent of the rest. All changes involve only finitely many strictly positive bounded factors.

The transform is injective on real signed finite measures. Integrate a vanishing transform against the same signed measure and expand each exponential. One obtains a sum of positive coefficients times squared norms of all tensor moments, with absolute convergence by compactness. All moments vanish since $t>0$. Polynomials in the real coordinates are dense on a finite product of spheres, proving the assertion. Real and imaginary parts suffice for complex tests. Thus we may test with arbitrary joint functions of $U,V$ and any finite part of the rest of the upper field, by product approximation or measure uniqueness. Restore the weight $K/D$. A gauge-invariant test from slice $j-1$ involving these lower links and crossing links has precisely that form, since its required crossing links were set to one. We could choose all needed links, so gauge averaging proves the claim.

For a vanishing norm at $m$, descend by this argument through $j=2$, since (164) extends only through $u=1$. It remains to contradict invisibility from slice one. Simply continuing the preceding argument would be wrong: the observable now contains some links of $V$.

### 41.2 The two temporal staples

**PROVED.** At one center in (164), write the difference as the sum of the four **real temporal** plaquettes minus the four **real spatial** plaquettes. In time zero let $I$ be the two undirected $y$ links at the center, one on each side. For a list of centers take their union. They are distinct with no shared plaquette. Denote by $U_I$ their values. At a link of $I$ the two real temporal terms are its forward and backward temporal faces and the two real spatial terms are its $+x$ and $-x$ faces, with real part unchanged on reversing orientation or changing base.

Take also all remaining spatial links $U_B$ needed to make the four spatial staples in directions $\pm x,\pm z$ for every link of $I$. Apply the same gauge and removal in §41.1 to $I\cup B$ at $j=1$. Write $V_I,V_B$ for their upper translates. Invisibility implies the integral with $D$ is zero against every test of $V_B$ alone. Integrate $V_I$ first. Each factor gives the same scalar normalizer, and the forward temporal real part in $F$ becomes the constant
\[
          d(t)=\frac{\int \operatorname{Re}U\,e^{t\operatorname{Re}U}dU}
                          {\int e^{t\operatorname{Re}U}dU}>0 ,
\]
by pairing $U$ with $-U$. Nothing else in $F$ uses $V_I$. Apply injectivity to $V_B$ as in §41.1. With the overall scalar removed, the reading with this replacement must have zero mean against **every function of $U_B$** in the remaining positive measure stripped of (174) and the upper factors. The removal of the forward plaquettes is important.

There is an open set of $U_B$ on which this is impossible. First prescribe all four spatial staples at each link so the two $x$ staples cancel as quaternions and the two $z$ staples cancel also. For example set the connectors in directions $x,z$ to one. Set the parallel $y$ links at neighbors in the positive directions to one and in the negative directions to minus one. The two intervals in $y$ at one center use distinct parallel links. The prescribed links at different centers have disjoint neighborhoods by the separation. Now given all other variables, each $U_I$ has just the backward temporal tilt, since the four spatial tilts cancel. Consequently its mean backward real part is $d(t)$ for **every** backward staple, while the sum of its two spatial real parts is identically zero. The conditional mean of the replaced reading is $2d(t)$ per link times its positive center coefficient. By continuity of the finite Haar integrals and compactness of the backward staples the sign persists in an open neighborhood uniformly in the remaining variables. That neighborhood has positive probability since every required finite collection has full support by the strictly positive local weight, also after the gauge change and reweightings. Testing on this neighborhood contradicts the preceding zero mean. This proves strict positivity at every delay.

At fixed $t$ the sequence $P_m$ for (164) therefore satisfies, for $N\ge m\ge1$,
\[
      \left(\frac{P_{m+1}}{P_m}\right)^{N-m}
            \le \frac{P_N}{P_m}\le C(m/N)^4 .                  \tag{175}
\]
The lower bound follows from log convexity of the transfer moments. For any fixed delay and finite reading covered here, the infimum of $P_m$ is positive even over these states and $t$ in any compact subinterval of $(0,\infty)$. A contradicting sequence would have a subsequential limit with the same local conditional law at a limiting positive $t$ and the same reflection properties, and $P_m$ is a continuous local moment. The strict proof applies to that state too. This is not a uniform lower estimate as the delay diverges.

### 41.3 A smooth spatial and temporal wave with a defined ratio

**PROVED.** One can smooth (164) in all four coordinates while keeping (162) and a strictly positive denominator. For each positive integer $l$ take a real nonnegative finite sequence $v_j$ of sum one supported on $[-l,l]$, with
\[
       w=v*\widetilde v,\qquad \widetilde v_j=v_{-j},\qquad
       b=(1-\varepsilon_l)w+\varepsilon_l\delta_0,
           \qquad 0<\varepsilon_l<1 .
\]
Use the product of $b$ in all four directions as the convolution window on (164), and call the result $F_l$. One may take $v$ by sampling a fixed nonnegative smooth bump at $j/l$ and normalizing, and $\varepsilon_l=e^{-l}$. This last component can be made arbitrarily small and gives a simple strict lower bound for finite $l$. The window is even and symmetric under interchange, so (161) holds with $r=2l+1$.

For $m\ge r$ let $\xi=\tau_{\hat u}F$ be the reflected vector for (164). The new vector at $m$ is the product of the three spatial convolution operators and the time polynomial $\sum_j b_j P_1^{m+j-1}$ acting on $\xi$. Spatial translations are commuting unitaries and commute with $P_1$. Each spatial convolution is at least $\varepsilon_l I$ as a self-adjoint operator by the convolution square, and the time polynomial on $[0,1]$ is at least $\varepsilon_l\lambda^{m-1}$. Thus its squared norm after all four operations is at least $\varepsilon_l^8 P_m(F)>0$ by §41.2. In particular (162) compares two **strictly positive** responses of the same smoothed wave. At $al$ fixed and $m$ comparable to $l$ it compares them at positive physical distances, uniformly for every choice of the running bare coupling. The lower bound here establishes that the comparison is well defined at each spacing. It does not prove that a physical amount of spectral weight stays in the smoothed wave as $l\to\infty$.

## 42. A neutral wave that separates the delayed ratios

**PROVED on paper.** We can now put a photon comparison and a strictly positive normalization at a physical time in the **same** estimate. The distinction exploited here is the alternating color measurement. This is a bound on what that measurement sees in the Wilson law. It is not evidence of a mass threshold for all neutral readings.

### 42.1 A transverse flux and two local comparison directions

At the origin let $A=P_{-y,+z}$ and $D=P_{-y,-z}$. Let $B$ be the imaginary part of the rectangle going two steps in $-y$, one in $+z$, then back along the opposite sides. All three use only the $yz$ plane, away from the outgoing $+y$ link. For $i=x,u$ use
\[
    C_i=\operatorname{Im}D-\tfrac12
          \operatorname{Im}\big[(P_{+y,+i}+P_{+y,-i})A\big],
    \qquad
    F=B\cdot\frac{C_x\times C_u}{|C_x\times C_u|}.              \tag{176}
\]
Thus the auxiliary vectors compare a transverse loop with another loop preceded by a plaquette on either side of the chosen direction. The products are based at the same point. Set the reading to zero at collinearity. The unnormalized determinant $J=B\cdot(C_x\times C_u)$ works as well. These are genuine neutral readings. The unit normal version is bounded by one. For the one-color comparison use the oriented normal prescription of §39.1 and the linear flux through the same rectangle.

Both Wilson readings are even separately in $x,u$. Interchange exchanges the two auxiliary vectors, so the sign is negative. Thus (161) holds with $\eta=1$, $r=1$. The singular event has probability zero. For example the squared cross product is real analytic and not identically zero by the choices in the next paragraph. Finite link laws are absolutely continuous, and one can use the zero-set argument of §36.2 in charts on the connected product of spheres.

**PROVED, strictness at every delay.** Apply §41.1 up to invisibility from slice one. In §41.2 use just the outgoing positive $y$ link for $I$. Include in the pinned lower set $U_B$ all the transverse links of $A,D$ and the rectangle as well as the neighbors required for the four spatial staples. Strip the upper factors and integrate the single $V_I$, exactly as there, leaving its normalized forward tilt in the conditional integral for the reading. Inversion on $V_B$ would force this integral to have zero average against every test of $U_B$.

At the simultaneous staple cancellation in §41.2 prescribe
\[
         A=a_0,\qquad D=d_0,\qquad B=d_0\times a_0 ,
\]
with $a_0,d_0$ perpendicular unit imaginary quaternions. These prescriptions are compatible. The cancelling staples use the positive $y$ interval, with connectors at its two ends. One may set the connectors at the origin to one. The transverse loops go in the negative $y$ direction. Each of the two small loops has a private link away from the outgoing interval and from the other small loop. After setting them, a link on the far edge of the rectangle at $y=-2$ still sets its full product. Cancellation gives $C_x=d_0$. Call the two temporal plaquettes at the outgoing link $q_+,q_-$. Conditional on the other variables in this calculation they now have independent densities proportional to $e^{t\operatorname{Re}q}$ with respect to Haar. Indeed the upper integration gives this law for $q_+$ regardless of the lower link. With the spatial tilt gone the lower link has just the backward tilt, giving the law of $q_-$ for every backward staple.

Consequently
\[
          C_x\times C_u=-\tfrac12 d_0\times
                           \operatorname{Im}[(q_++q_-)a_0].
\]
Its dot product with $B$ is $-\tfrac12(\operatorname{Re}q_++\operatorname{Re}q_-)$. Its norm is unchanged on reversing both real parts: the component along $a_0$ of the inner imaginary vector changes sign, the component perpendicular to $a_0$ does not, and $d_0\perp a_0$. The singular set is null since a vanishing cross product requires a zero sum of real parts. Pairing the two choices of real parts under Haar, the tilt gives strictly negative expectation for (176), and also for $J$, for every $t>0$. This value does not depend on the other backward links. The sign persists on an open set of the prescribed links uniformly in all the remaining staples. To justify continuity for the unit normal, use the Haar integrals in $q_+,q_-$ for any converging sequence of exterior data, with bounded continuous density factors at fixed $t$. At the limit with the prescribed cancellations the integrand is continuous off the indicated null set, so bounded convergence applies. Compactness gives the uniform neighborhood. This contradicts the zero test by full support. Thus all the delayed squared norms are strictly positive.

### 42.2 Positive time on both sides

For integers $R\ge4$ take $a=1/R$ and choose the smooth sample windows $b$ of §41.3, with the same fixed nonzero nonnegative smooth bump supported in $(-1,1)$, positive at zero, and $\varepsilon_l=e^{-l}$. Use width parameter $R$ for both $u,x$ and $L=R^3$ for both $y,z$. Denote the resulting convolution of (176) by $Y_R$. It is a low spatial frequency packet with positive averaging weights, elongated in the two transverse directions. It includes temporal averaging. Define
\[
        P^{(R)}_n=\mathbb E[Y_R\,\tau_{2n\hat u}Y_R],
                \qquad m=3R,\qquad N=R^2 .
\]
The mean vanishes by interchange. The half-width in $u,x$ is at most $2R+1$. The actual separation of the closest time supports at the first measurement is at least $2R-2$ fine steps. By §41.3 with the different transverse widths, (162) and (163), for **every** $t=t_R>0$,
\[
  \boxed{\displaystyle
       0<\frac{P^{(R)}_{R^2}}{P^{(R)}_{3R}}\le C R^{-4},
       \qquad
       \frac{\sigma_{3R}^{(R)}\{E\le E_*\}}{P^{(R)}_{3R}}
                      \le C\min(1,E_*^4).}                    \tag{177}
\]
The first measurement has center separation six in physical units and the later one has separation $2R$. The spectral measure is that of the shifted **time-smeared** function, by §40. The estimate is not a correlation divided by its equal-time second moment. In particular, the numerator and denominator cannot be correlated merely by reusing the same short-time links.

### 42.3 The same averaging for a photon

**PROVED.** For one oriented color the transverse magnetic flux $B$ remains, with no auxiliary vector required. The interchange sign of the three-color determinant is absent. With exactly the windows and delays in §42.2 the photon satisfies
\[
                \frac{P^{(R),{\rm light}}_{R^2}}
                     {P^{(R),{\rm light}}_{3R}}
                                \longrightarrow \tfrac12 .     \tag{178}
\]
We include the computation since the transverse width and the nonzero initial time both matter.

For real $k$ write $b_l(k)=\sum_j b_j e^{ijk}$ for the window of parameter $l$, and $b_l(-i\omega)=\sum_j b_j e^{j\omega}$. Put $p=(k_y,k_z)$, $\rho=|p|$ with shortest representatives. The covariance at nonoverlapping times in the one-color rule, by the same difference equation as in §24.4, is
\[
 \begin{split}
 P^{(R),{\rm light}}_n
    &=\int |b_L(k_y)b_L(k_z)|^2 I_n(p)\,
                                      \frac{d^2p}{(2\pi)^2},\\
 I_n(p)&=\int_{-\pi}^{\pi}|b_R(k_x)|^2 b_R(-i\omega)^2
           e^{-2n\omega}
       \frac{|1+e^{ik_y}|^2\big(|e^{ik_y}-1|^2+|e^{ik_z}-1|^2\big)}
                       {2\sinh\omega}\,\frac{dk_x}{2\pi}.
 \end{split}                                                    \tag{179}
\]
Here $\omega$ uses all three momenta. The rectangle is a sum of two adjacent curls and the time weights factor by evenness. The real-frequency multipliers have modulus at most one. Also $b_R(-i\omega)\le e^{2R\omega}$. Thus for both delays the residual exponential is at most $e^{-2n\omega/3}$. The elementary sine and hyperbolic cosine bounds give $\omega\asymp(\rho^2+k_x^2)^{1/2}$ on the cube, so
\[
              I_n(p)\le C\rho^2(1+\log_+(1/(n\rho))) .
\]
Split at $|k_x|=\rho$ and use the exponential beyond $1/n$, with the value at $\rho=0$ understood by continuity.

For $p=v/L$ at any fixed $v\ne0$, $n\rho\to0$ at either delay. Then
\[
          \frac{I_n(v/L)}{\rho^2\log(L/n)}
                                      \longrightarrow 2/\pi . \tag{180}
\]
Indeed fix $0<\delta<1/2$ and restrict to $\rho/\delta\le |k_x|\le\delta/n$. The omitted part costs $C_\delta\rho^2$ by the preceding integral bounds. In the retained range $\omega/|k_x|=1+O(\delta^2)+o(1)$, the fraction in (179) is $(2+O(\delta^2)+o(1))\rho^2/|k_x|$, and the exponential and all $R$-window factors differ from one by $O(\delta)$ by their supports. Integrate both signs of $k_x$, then let $\delta$ decrease. The logarithm of the ratio of endpoints differs from $\log(L/n)$ by a constant depending on $v,\delta$. This proves (180).

The functions $b_L(v_i/L)$ converge to the squared modulus of the Fourier transform of the unit-integral bump and are bounded by $C_j(1+|v_i|)^{-j}$ on the scaled interval for every fixed $j$. This follows by the difference argument after (160), since the extra $e^{-L}$ satisfies the same bounds. Therefore $L^4P^{(R),{\rm light}}_n/\log(L/n)$ has the same finite strictly positive limit at both delays, by changing variables $v=Lp$ and using the integrable majorant from the last two bounds, with $|v|^2(1+\log_+(1/|v|))$ near zero. The ratio of the two logarithms tends to $1/2$, giving (178). The comparison also contradicts the fourth-power low-energy conclusion for light: outside $E\le c/R$ the normalized late pairing is at most $e^{-2(N-m)ac/R}$. Take $c$ fixed sufficiently large. A positive share stays below $c/R$ for the photon.

**ARGUED, exact limitation.** The color-normal rule uses the orientation of the available color space. In one dimension it reads a single curl. In three it is nonlinear and the sign under interchange is different. A theory with three independent linear colors and the same alternating determinant can also exhibit the symmetry cancellation. The photon comparison distinguishes the one-color response. It does not establish that interactions lift a free three-color mass shell. The strict signal proof uses the Wilson weight through (174), the two actual temporal tilts and full spatial support, properties missing in combination in the modifications discussed in §39.3. The upper power itself uses the two kinds of reflection and the sign. In particular (177) does not exclude a power law at arbitrarily low energy.

## 43. What the weak end of this family actually is

**PROVED.** In the fully infinite states of §33, as $t\to\infty$ the elementary curvatures in local common frames, multiplied by $\sqrt t$, converge on every fixed finite set, in law and moments, to three independent real lattice Maxwell curvatures. The covariance on oriented faces in each color is the ordinary orthogonal projection onto the closure of exact square-summable two-forms. The assertion is uniform over the states with the stated Gibbs and reflection properties, in the sense that every such sequence has the same limit. This is a fixed-lattice statement. No rate for a growing region is inferred.

### 43.1 Local linearization in common frames

**Proof.** From the origin choose fixed finite lattice paths to each vertex. Write $g_v$ for the path holonomy and transport each plaquette by $g_v$ from its base back to the origin. On positive ordered faces use
\[
             X_p=\sqrt t\,\operatorname{Im}(g_v U_p g_v^{-1}).
\]
Extend by the usual sign on reversing the orientation. All fixed moments are bounded by (143). Moreover a link in these frames, $g_v U_{vw}g_w^{-1}$, differs from one in every fixed $L^q$, $q\ge1$, by $O(t^{-1/2})$ for each fixed link. Indeed a finite closed word in the cubic lattice reduces by adjacent interchanges of coordinate steps and cancellations. Each interchange costs at most the norm of one face minus one by bi-invariance, even when conjugated. The same observation bounds the change of frames between any two fixed paths. In $X_p$ such a change costs $O(t^{-1/2})$ in $L^q$ by Hölder, since one conjugates the already bounded scaled imaginary part.

Take subsequential joint limits by tightness on finite sets and diagonal extraction. They have all the corresponding moment limits by higher moment bounds. Denote the limit by $X$ again. It is stationary: in comparing a finite list with its translate, average any test first over a common color rotation by gauge invariance at the root. A change of root using one common connecting path then has no effect, and the remaining path changes have vanishing error. This works first on bounded Lipschitz tests. The limit is invariant under common color rotations and has mean zero. Also $dX=0$ for ordinary lattice exterior difference $d$. In fact in the frames above each finite product has imaginary part equal to the sum of the link imaginary parts with incidence signs up to $O(t^{-1})$ in $L^q$ by multiplication and Hölder. In the oriented cube boundary each link cancels. This also justifies using translated signed curls for the first-order parts of other fixed loops.

### 43.2 An identity for the characteristic function

**PROVED.** For a finitely supported real array of link colors $v$ and a smooth test $f$ of finitely many face colors, bounded with bounded first derivatives,
\[
           \mathbb E[\langle X,dv\rangle f(X)]
                             =\mathbb E[\partial_{dv} f(X)].   \tag{181}
\]
To see this for a single link $e$ starting at $w$, use infinitesimal left multiplication by $g_w^{-1}v_e g_w/\sqrt t$ on that link under the finite conditional integration. Its Haar divergence is $O(t^{-1/2})$ because its coefficients differentiate fixed path words and the invariant frame has zero divergence. For the derivative of $X_p$ the two frame derivatives of the conjugation combine into a commutator of size at most $C|X_p|/\sqrt t$. The direct link derivative contributes the incidence sign times $v_e$ up to $O(t^{-1/2})$ in $L^q$ by the common-frame link estimate. More explicitly the inserted generator in the path product is conjugate to $v_e$ by the path from the root through the face to $w$ followed by $g_w^{-1}$, a fixed closed word, with the reversed sign on an inverse traversal. Its scalar product with the imaginary part of the face gives the derivative of the real part with a minus sign. Thus the derivative of the log weight is $-\langle X,dv\rangle+o(1)$ in $L^1$ on the incident faces, with no differentiated frame terms in the action. Haar integration by parts and passage to the limit prove (181). Sum over links for the stated form.

It remains to justify that (181) sees the whole field. This step cannot merely discard a random constant flux. For any component $ij$ reflect in the $i$ axis direction. Put a face one or more steps to the left of a site plane and transport it to the plane along a coordinate path, testing its three real components there. Site reflection positivity applies without gauge restriction. The reflected plaquette has reversed $ij$ orientation. In the limit the choice of the base corner and the returning paths makes no difference by §43.1. Thus
\[
             \mathbb E[X_{ij}^a(0)X_{ij}^a(k\hat i)]\le0
                          \qquad(k=1,3,5,\ldots).
\]
For even separations one can instead center the reflection halfway between face centers by a half-integer plane, but that would require care with color. The odd separations alone suffice with the following additional observation. A possible spectral contribution at spatial frequency $\pi$ would obstruct that inference. We exclude all such atoms outside zero by (181) and closedness, as detailed next.

Let $d^*$ be the counting-measure adjoint, $\Delta=dd^*+d^*d$ on two-forms. Its multiplier is $h(k)=\sum_{i=1}^4 |e^{ik_i}-1|^2$, times the identity, by the anticommutation of exterior multiplication and contraction by coordinate basis vectors. For a finite face test $f_0$, set
\[
         f_\epsilon=d d^*(\epsilon+\Delta)^{-1} f_0 .
\]
At fixed $\epsilon>0$ this is an $\ell^1$ limit of exact finite tests, by expanding the inverse in the nearest-neighbor adjacency divided by $8+\epsilon$. Pairing with $X$ is continuous from $\ell^1$ to $L^2$ by stationarity. Equation (181) implies for every exact finite $g$ that $\mathbb E|\langle X,g\rangle|^2=\|g\|_2^2$ (use linear tests by truncation). Thus on the closed span of exact tests the random pairing is an isometry into $L^2$. As $\epsilon\downarrow0$, $f_\epsilon$ converges in $\ell^2$ to $\Pi f_0$, with $\Pi$ the Fourier projection $dd^*/h$ off zero. This follows from the displayed Laplacian identity and $d^2=0$.

On the other hand $dX=0$ implies
\[
        \langle X,f_\epsilon\rangle
          =\langle X,\Delta(\epsilon+\Delta)^{-1}f_0\rangle .
\]
Apply the spectral theorem to the four commuting unitary translations on the stationary probability space. The last variable tends in $L^2$ to $\langle X,f_0\rangle$ minus its projection onto the translation-invariant subspace, because the multiplier $h/(\epsilon+h)$ tends to one except at the joint origin. Thus the part off this subspace has covariance precisely $\Pi$ on finite tests. Its coordinate correlations at $k\hat i$ tend to zero, since the multiplier is bounded and its Fourier coefficients vanish at infinity (approximate in $L^1$ by trigonometric polynomials). The invariant part contributes its variance, independent of $k$. The preceding negative sign on odd separations forces this variance to vanish for each component. In particular no additional constant random flux, or frequency-$\pi$ component, is present.

Finally apply (181) with $f=e^{is\langle X,f_0\rangle}$ and approximate $f_\epsilon$ by exact finite tests as above. Sending $\epsilon$ to zero gives the differential equation $\varphi'(s)=-s\|\Pi f_0\|_2^2\varphi(s)$ for the characteristic function of $\langle X,f_0\rangle$. Since $\varphi(0)=1$, this proves the asserted joint Gaussian law with independent colors. The argument uses only fixed observables in each weak-coupling limit.

## 44. Calibrating the same wave against three free colors

**PROVED.** Use the polynomial $J$ of §42 with its windows, denoting the delayed response by $P_n^{(R)}(t)$ for this section and the next. The one-color comparison is still (178). For fixed $R$ and $n=3R,6R$, let $M_{n,R}=\lim_{t\to\infty} t^3 P_n^{(R)}(t)$. Then, with $L=R^3$,
\[
     \lim_{R\to\infty} R^{16}(L/R)^2 M_{\alpha R,R}=c_\alpha,
           \qquad 0<c_\alpha<\infty,\quad\alpha=3,6 .           \tag{182}
\]
Thus the Gaussian three-color ratio has a positive limit $\rho_*=c_6/c_3$. The order matters. First take $t$ to infinity at **fixed** $R$. There is no claimed Gaussian approximation near the interacting couplings chosen below.

### 44.1 The determinant in the free law

**Proof.** In §43 use common frames for the finite supports. The determinant is unchanged by this transport. Each imaginary loop multiplied by $\sqrt t$ tends in moments to its linear flux by the fixed-word expansion. Thus $M$ is the covariance of the determinant of the three linear rows $\mathcal B,G_x,G_u$ in three independent Gaussian colors, with the stated convolution. Let $T_i$ denote forward translation and $f_{ij}$ the elementary linear curl with forward differences. The rows, after adding the first to each of the others, are
\[
  \mathcal B=-(T_y^{-1}+T_y^{-2})f_{yz},\qquad
  G_i+\mathcal B=(T_y^{-1}T_z^{-1}-T_y^{-2})f_{yz}
                          -\tfrac12(1-T_i^{-1})f_{yi},
                        \qquad i=x,u .                         \tag{183}
\]
Indeed the $D$ and $A$ terms of (176) give $T_y^{-1}T_z^{-1}f_{yz}$ and $-T_y^{-1}f_{yz}$ respectively before subtraction. This addition of rows preserves the determinant. Each monomial uses each color exactly once, so each color pairs only across the separation.

For spatial frequency $k$, put $d_j=e^{ik_j}-1$, $h=\sum_{j=x,y,z}|d_j|^2$, $\cosh\omega=1+h/2$. Let $e$ run through an orthonormal basis of the two-dimensional complex plane perpendicular to $d=(d_x,d_y,d_z)$ in the Hermitian metric. Use $v(k,e)$ for the column of (183) evaluated on this spatial potential, with time component zero and $T_u=e^{-\omega}$, $T_j=e^{ik_j}$. This is used off $k=0$, a null set. For $k_1,k_2,k_3$ write $K=\sum k_i$ and $\Omega=\sum\omega_i$. Then
\[
  M_{n,R}=\int
   \sum_{e_1,e_2,e_3}|\det[v(k_i,e_i)]_{i=1}^3|^2
         e^{-2n\Omega} b_R(-i\Omega)^2 |b_R(K_x)|^2
         |b_L(K_y)b_L(K_z)|^2
            \prod_{i=1}^3\frac{d^3 k_i}{(2\pi)^3\,2\sinh\omega_i}. \tag{184}
\]

Here is the column calculation for the time faces. The projection $dd^*/h_4$ on two-forms from §43, with $h_4$ the four-dimensional denominator, is the curl covariance of four independent potentials with multiplier $1/h_4$. This uses $d$ also for exterior difference in that identity. At nonoverlapping times the inverse time difference kernel on potentials is $e^{-\omega j}/(2\sinh\omega)$ by §24.4. A row at the later time is therefore evaluated at $z_0=e^{-\omega}$ and the earlier one at $z_0^{-1}$ and reversed spatial frequency. Write a row at $z_0,k$ as $(a_u,a_s)$ on potentials. Temporal reflection fixes every row in (183). It reverses a time link based at $j$ to minus the link based at $-j-1$. The earlier row thus has coefficients $(-z_0\overline{a_u},\overline{a_s})$. Gauge cancellation gives $a_s d=(1-z_0)a_u$. Since $z_0/(1-z_0)^2=1/h$, contracting the potentials gives exactly the spatial projection perpendicular to $d$. Expanding the two alternating products and using color independence now gives the squared determinant in (184), with one integration for each labeled color. Translation of the entire determinant sums its momenta and energies, giving the window factors. The time separation condition follows from $n\ge3R$ and the supports.

### 44.2 The scaling and a nonzero coefficient

**PROVED.** At $k=p/R$ the first row multiplied by $R$ and the next two multiplied by $R^2$ tend to
\[
   -2 f,\quad i(p_y-p_z)f-\tfrac12 i p_x f_{yx}^{\,0},\quad
                    i(p_y-p_z)f+\tfrac12 |p|^2 e_y,           \tag{185}
\]
where $f=i(p_y e_z-p_z e_y)$, $f_{yx}^{\,0}=i(p_y e_x-p_x e_y)$, and $e$ is perpendicular to $p$. The sign of the last term follows from $(1-e^\omega)(e^{-\omega}-1)=h$. The limits are uniform on compact sets away from the origin with locally continuous bases. The polarization sum is independent of those bases by orthogonality. Each entry before rescaling is bounded by $C|k|$ in the first row and $C|k|^2$ in the other rows, on the entire frequency cube.

Take the three $x$ momenta and first two transverse momenta as seven variables scaled by $R$, and the total transverse momentum modulo $2\pi$ scaled by $L$ for the remaining two variables, denoted by $v$. This is a torus change of variables of determinant one before scaling. The Jacobian is $R^{-7} L^{-2}$, the three denominators contribute $R^3$ and the squared determinant $R^{-10}$. Thus the total scale is $R^{-16}(R/L)^2$. In the limiting integral the third rescaled transverse momentum is minus the sum of the first two. Window factors converge by the same Riemann sums as in §42.3, also at bounded imaginary arguments after scaling, and $R\omega(p/R)\to |p|$.

For domination let $p_i$ be the actual $R$-scaled shortest representatives. The determinant after rescaling is bounded by $C\prod_i|p_i|(1+\sum_i|p_i|)^2$ by factoring one power per column. Each rescaled denominator contributes at most $C/|p_i|$. The residual exponential is bounded by $e^{-c\sum_i |p_i|}$ since $n\ge3R$. Absorb the polynomial using half this decay. The remaining exponential controls the seven independent variables, and the total transverse windows give arbitrary inverse powers in $v$ as in (180). This proves an integrable majorant and hence convergence, including the faces of the frequency cube.

For strict positivity in the limit take momenta proportional to $(0,1,0),(0,-1,0),(1,0,0)$, with respective polarizations in directions $z,z,y$. Their transverse sum is zero. At scale factor one the columns in (185) are
\[
                    (-2i,-1,-1),\quad(2i,-1,-1),\quad
                                    (0,-1/2,1/2).
\]
They are independent. A common small positive scale factor preserves independence and makes the total $x$ window nonzero by continuity at zero. The transverse windows are nonzero near $v=0$ and the time factor is positive. There is an open set of positive contribution in the independent integration variables. This proves (182).

## 45. A finite physical energy band on a tuned family

**PROVED on paper.** Let $\rho_*$ be the Gaussian three-color ratio in §44 and put $\kappa=\rho_*/2$. This is a fixed number in $(0,1)$ since the ratios in (182) are limits of positive contraction ratios. For every sufficiently large integer $R$, there are a **single homogeneous coupling** $t_R>0$ and one infinite Wilson state of §33 at that coupling for which the polynomial wave of §42 satisfies
\[
              P_{6R}^{(R)}(t_R)=\kappa\, P_{3R}^{(R)}(t_R)>0 .   \tag{186}
\]
The factor one half is my choice of a finite departure from the free-field ratio. Other fixed fractions strictly between zero and one work as well. It selects a scale of response. It is not a determination of a standard renormalized coupling. The following consequences are **not** imposed in the choice.

At $a=1/R$ let $\nu_R$ be the physical energy distribution of the reflected vector for this wave shifted by $6R$, divided by its actual squared norm $P_{6R}^{(R)}$. There are fixed $C<\infty$ and $0<E_0<E_1<\infty$ independent of $R$ such that
\[
 \boxed{\displaystyle
        \nu_R([0,E])\le C E^4,\qquad
        \nu_R([E,\infty])\le\kappa^{-1}e^{-6E},\qquad
        \nu_R([E_0,E_1])\ge\tfrac12 .}                        \tag{187}
\]
In addition for every integer $j\ge0$,
\[
    \boxed{\displaystyle
        \kappa^{j/(3R)}
          \le \frac{P_{6R+j}^{(R)}(t_R)}{P_{6R}^{(R)}(t_R)}
          \le C\left(\frac{6R}{6R+j}\right)^4 .}               \tag{188}
\]
Here and below the lower bound at $j<3R$ follows from the earlier secant of the log moments. In contrast to a variance at equal time disappearing into the cutoff, **the normalized delayed vectors have tight physical energy laws**. Every sequence has a subsequence with a probability limit on $(0,\infty)$ satisfying the same upper tails up to an absolute change in constants. Its Laplace transform is nonzero at every finite positive time and decays at least as fast as the fourth inverse power. These are statements about one response. No convergence of a field algebra is used or deduced.

### 45.1 Getting the other end of the interval

**PROVED.** At $t_0=1/200$ every Gibbs law on the infinite lattice has exponential correlation decay for each pair of fixed bounded local functions when one is translated in time. We give a short proof to have a bound that can be used with arbitrarily large but fixed windows.

Changing one other link can alter a one-link conditional law only if the links share a plaquette. On the infinite lattice they share at most one. The pointwise log weight changes by at most $2t_0$, so the total variation distance is at most $c_0=e^{4t_0}-1$. There are at most 18 neighbors and $\delta=18c_0<1$ by $e^x\le1/(1-x)$ for $0\le x<1$. For arbitrary boundary values on a finite set's exterior run a coupled chain on two copies of its interior, started in their respective conditional Gibbs measures. At each update choose the same uniform random link and couple the two conditional draws by their common density part, independently on the remainders. Each marginal stays stationary. The disagreement probability upon updating is at most $c_0$ times the number of disagreeing neighbors by telescoping. For the time averages of the finitely many disagreement probabilities take a convergent subsequence. Telescoping the expected change per update gives $p_i\le c_0\sum_{j\sim i}p_j$ in the interior, with exterior values bounded by one. Iteration to distance $d$ from the exterior gives $p_i\le\delta^d$. Therefore the oscillation of the conditional expectation of a bounded reading on support $S$ at that distance is at most $2\|F\|_\infty |S|\delta^d$ by the union bound. Enclose one support by a finite neighborhood reaching half the distance to the other, and condition. This proves the claim. One adjacency changes time coordinates by at most a bounded number of lattice steps.

For fixed $R$ the wave is bounded and local, and its mean vanishes in our states by interchange. It follows that $P_n^{(R)}(t_0)\le C_R e^{-c n}$ as $n\to\infty$, with $c>0$ independent of $R$. The spectral measure of the vector shifted by $3R$ must therefore be supported at $\lambda^2\le e^{-c}$, since any positive mass above would violate that exponential bound on its moments. Consequently $P_{6R}/P_{3R}\le e^{-3cR}<\kappa$ for large $R$. The strict nonzero denominator follows from §42 for the polynomial version. The growth of $C_R$ does not enter this support argument.

### 45.2 Interpolation without a uniqueness hypothesis

**PROVED.** Fix a sufficiently large $R$. At the other end, (182) and the fixed-support convergence in §43 give some finite $T_R>t_0$ at which **every** fully infinite state with the properties used in §§33–35 has $P_{6R}/P_{3R}>\kappa$. Indeed the free ratio at this $R$ is strictly larger for large $R$, and failure along a sequence of couplings going to infinity contradicts §43. All windows and displacements are fixed for this step.

To avoid assuming continuity of an infinite-volume state in the coupling, use finite laws (135). Take the transverse periods equal, even and tending to infinity, and take the outer taper radius so fast that $|\Lambda_{yz}|/\log L_{\rm taper}\to0$. In particular eventually the finite support for this $R$ embeds. For any sequence of couplings in $[t_0,T_R]$ converging to $t$, every subsequential local limit has the required homogeneous specification and reflections at $t$, by (136) uniformly on the interval and the proof of §33. At the two fixed endpoints the continuous finite expectations of $P_{6R}-\kappa P_{3R}$ therefore have opposite strict signs for all sufficiently large approximants. Otherwise a limiting state would contradict the strict endpoint inequalities. The notation here means the specified products of translated readings in the finite law, without asserting stationarity of that law. The expectations are continuous by finite Haar integration. Take a zero in each such approximant, then extract a convergent subsequence of couplings and a local state limit. The wave and products are continuous local polynomials, so the limiting equality is exact. Positivity of its denominator follows independently from §§41–42. This proves (186). There is no random choice of coupling from configuration to configuration. A possible mixture of Gibbs phases **at one coupling** has not been excluded.

### 45.3 Physical normalization and its limits

**Proof of (187)–(188).** Apply (163) with $m=6R$ for the lower-energy tail. The spectral probability at $6R$ is the probability at $3R$ multiplied by $\kappa^{-1}\lambda^{6R}=\kappa^{-1}e^{-6E}$. This proves the high-energy tail, including zero mass at infinite energy. Choose $E_0$ small and $E_1$ large enough that each excluded tail is at most $1/4$. For (188) use (162) and log convexity, since the mean log increment from $3R$ to $6R$ is $(\log\kappa)/(3R)$ and later log increments are no smaller. Tightness and subsequence existence follow, for example by taking probability limits on the compactified energy interval and using the two tails to exclude its endpoints. For a fixed positive further time $s$ take $2j/R\to s$ in (188). The Laplace integrands converge uniformly for $E\ge0$ by the bound on $E e^{-s E/2}$. In particular every limiting response lies between $\kappa^{s/6}$ and $C(12/(12+s))^4$.

**Comparison.** The same family has the Wilson estimate (177) at much longer distances, now with a finite-energy fraction guaranteed after another fixed physical delay. In the one-color calculation (180), replacing $3R$ by $6R$ leaves (178) unchanged. In the three-color Gaussian calculation the ratio in (186) would instead tend to $2\kappa$. The latter separation was selected by continuity. The inverse fourth power and the lower-energy tail were proved independently of that selection.

**FAILED as a matched continuum construction.** The tuning gives no rate for $t_R$, not even a proof it tends to infinity. A transition at a bounded coupling is not ruled out. A single order-one change of a response ratio is not a match to the November Wilson family or a measurement of a specified renormalized coupling. There is no bound on the unnormalized $P_{6R}^{(R)}$ uniform under refinement. Normalizing a state at positive time is meaningful for spectral probabilities, but does not prove that it is created by a fixed continuum local field. The transverse extent also grows in physical units. Most importantly, a distribution can obey (187) with support accumulating at zero.

## 46. One fixed physical support also suffices

**PROVED.** There is a fixed integer transverse width parameter $W$ and a fixed integer $D>6$ with the following properties. Use the polynomial reading $J$ in §42, the same windows, now with $L=WR$ and $a=1/R$. There is no growing physical support. For every sufficiently large $R$ one can choose one coupling and homogeneous Wilson state such that
\[
 \begin{split}
     &0<P_{6R}/P_{3R}=\kappa_W,\qquad
         \kappa_W=\tfrac12\lim_{R'\to\infty}
                         M_{6R',R'}^{W}/M_{3R',R'}^{W},\\
     &\boxed{\displaystyle
       0< P_{DR}/P_{6R}\le\tfrac14,\qquad
         P_{DR}^{\rm light}/P_{6R}^{\rm light}>\tfrac34 .}
 \end{split}                                                    \tag{189}
\]
The superscript $W$ specifies the changed transverse window in the three-color Gaussian comparison. Equations (187)–(188) hold with $\kappa_W$ for this family. In particular the time-$12$ normalization is a finite-energy probability in the limit along subsequences. The times $12,2D$ and **all four dimensions of the averaging window** are fixed before refinement. This version requires no growing physical box for the source, although the Gibbs state is still constructed in infinite volume.

**Proof.** First fix any integer $D$ large enough for the right side of (162) at $N/m=D/6$ to be at most $1/4$. This choice is independent of $W$. For fixed $W\ge1$ the Gaussian limit calculation of §44 is simpler: scale all nine momenta by $R$ without changing to total transverse frequency. In (184) the scale is $R^{-9+3-10}=R^{-16}$, with the same exponential domination in nine variables after factoring one power from each column. The transverse window factors converge to the continuous multipliers at $W\sum_i p_{i,y}$ and $W\sum_i p_{i,z}$. The same independent columns of §44.2 show strict positivity for every fixed $W$, by continuity near a point of zero total transverse momentum. Thus $\kappa_W$ is positive, and the proof of §45 gives the asserted choice and the first inequality in the box.

For the photon, let $b(s)$ denote the entire Fourier transform of the continuous autocorrelation of the unit-integral bump. In (179) put $k_x=q/R$, $p=v/(WR)$ and $\xi=(q^2+|v|^2/W^2)^{1/2}$. For $\alpha=6,D$ and each fixed $W$,
\[
 (WR)^4 P_{\alpha R}^{\rm light}\longrightarrow
     \int_{\mathbb R^3}
     |b(v_y)b(v_z)b(q)|^2\, b(-i\xi)^2 e^{-2\alpha\xi}
                  \frac{2|v|^2}{\xi}\,\frac{dq\,d^2v}{(2\pi)^3}.
                                                                    \tag{190}
\]
This follows by the small-frequency expansion in (179) and the exponential domination there. For fixed $W$ it is integrable even without transverse window decay, since the factor $|v|^2/\xi$ is at most $W^2\xi$. As $W$ grows, the two limiting integrals divided by $\log W$ have the same strictly positive limit. Indeed for fixed $v\ne0$ restrict $|v|/(W\delta)\le |q|\le\delta$ for small $\delta>0$. In this range $1/\xi$ differs from $1/|q|$ by a relative $O(\delta^2)$, and the $q,\xi$ window and exponential factors are $1+O_D(\delta)$. Outside the range the $q$ integral after removing the transverse factors costs $C_{\delta,D}|v|^2$ for all sufficiently large $W$ at that $v$, by the same split as (180). Over all $v$ the divided integral is dominated for $W\ge2$ by $C_D |b(v_y)b(v_z)|^2|v|^2(1+\log_+(1/|v|))$, by splitting at $|q|=|v|/W$ and at one. This justifies passage to the limit. Choose a **fixed** sufficiently large $W$ for which the ratio of (190) at $D$ to that at six exceeds $7/8$. Equation (189) follows for all sufficiently large $R$.

**PROVED, a spectral separation at that support.** One can require more in this choice. Fix $\epsilon>0$ so small that $C\epsilon^4<1/8$ in (187), where this first constant depends only on (162) and the shift $6R$. Increase $D$ if necessary so $e^{-2(D-6)\epsilon}<1/8$ **before** choosing $W$. Then
\[
       \nu_R([0,\epsilon])<1/8,\qquad
                   \nu_R^{\rm light}([0,\epsilon])>5/8.        \tag{191}
\]
Indeed the normalized photon ratio in (189) is the integral of $e^{-2(D-6)E}$ in its delayed spectral probability. The part above $\epsilon$ contributes at most $1/8$. This also follows directly from (179) with the positive spectral multiplier. The Wilson inequality is (187). No claim of optimized widths or numerical energy scales is made. The small threshold and long delay are fixed constants.

**Distinction between imposed and derived facts.** Equation (186) or the first line of (189) fixes one response using one adjustable bare parameter. It does not prescribe how that response is distributed near zero energy, the later ratio, the spectral tail, or any of the unwrapped variance estimates. Conversely it may use up part of the initial norm in a component going to infinite physical energy before the second delay. The factor-of-two change from three free colors is a statement at the calibration times. It does not by itself prove an interacting continuum limit of the time-$12$ states. The selection for (189) and the one for the growing transverse extent in (186) need not give the same couplings.

## 47. Prescribing the bare couplings first

**PROVED.** There is a second way to keep a physical signal, with **any prescribed sequence** $t_i\to\infty$. It uses a shrinking physical source and selects the length scale from the delayed response. There is a quantitative alternative if this response never leaves its free range. Neither part assumes a gap or regular dependence of the state on $t$.

Use the unsmoothed local polynomial $J$ of §42 in any of the fully infinite states of §33, and let $P_n(t)$ denote its correlation at $2n$. Then for an absolute integer $m_0$ and every sufficiently large $t$ the following dichotomy holds. Set
\[
          q_n(t)=P_{2n}(t)/P_n(t),\qquad
                     \alpha=2^{-17},\quad \beta=2^{-15}.
\]
Start at $m_0$ and take the first integer $m$ with $q_m\notin(\alpha,\beta)$ if it exists.

* At a finite first exit, $m\to\infty$ along every sequence of such exits with $t\to\infty$. At spacing $a=1/m$, the energy probabilities $\nu$ of the normalized states shifted by $m$ satisfy
\[
      \nu([0,E])\le C E^4,\qquad
      \nu([E,\infty])\le \alpha^{-1}e^{-E/2}.                  \tag{192}
\]
Every subsequential probability limit has $\int e^{-2E}\,d\nu$ equal to **either** $2^{-17}$ or $2^{-15}$. The three-color free answer is $2^{-16}$. Here the factor-of-two change persists in a tight limiting spectral law at the **initial** delay itself.

* If there is no exit for a given $t$, the Wilson state itself has arbitrarily low positive spectral weight in this channel. More precisely the normalized spectral probability $\mu$ shifted by $m_0$ in **lattice** energy $e=-\log\lambda$ satisfies
\[
       c(m_0 s)^{17}\le\mu([0,s])\le C(m_0 s)^{15},
                                \qquad 0<s\le 1/m_0 .          \tag{193}
\]
In this case every choice $m\ge2m_0+2$ still gives (192), and in physical energy the shifted probability has the two power bounds $c E^{17},C E^{15}$ for $0<E\le1$. The constants do not depend on $t$.

Thus in either case for any sequence of prescribed weak bare couplings going to the free end we can take $m\to\infty$ with a uniformly tight physical energy band, bounded away from zero for a fixed fraction of the probability. One can take $m$ equal to the first exit, or any diverging choice on the indices with no exit. Which alternative actually occurs in the weak Wilson theory is open. This is a different normalization from §46. There is no claim that the length so defined is comparable with the one in a published continuum construction.

**Proof of the launch.** By (183)–(185) without windows, the fixed-$n$ limit of $t^3 P_n(t)$, denoted by $G_n$, satisfies
\[
                        n^{16} G_n\longrightarrow c>0 .
\]
Indeed scale all nine variables in (184) by $n$ with no windows and use the exponential $e^{-2n\Omega}$. The entries (185), nonzero columns there and the same integrable majorant prove this assertion. Consequently $G_{2n}/G_n\to2^{-16}$. Choose $m_0\ge2$ such that for every $n\ge m_0$ the Gaussian ratio is strictly inside the indicated interval and $G_n>0$. At every finite list of those $n$ the ratios of the actual Wilson law converge to the corresponding Gaussian ratios by §43. Thus for large $t$ there is no immediate exit and the first exit, whenever finite, diverges with $t$.

**Proof at the exit.** By §42 all $P_n$ are strictly positive. Let $l_j=\log(P_{j+1}/P_j)$. These numbers are nonpositive and nondecreasing by the time spectral representation, since the reading has time radius one. For large first exit $m$ take $b=\lfloor m/2\rfloor$. The sum of the $b$ increments starting at $b$ exceeds $\log\alpha$. It follows that $0\ge l_{m-1}\ge(\log\alpha)/b$ by monotonicity. The change of $\log q_n$ at $m$ is $l_{2m-2}+l_{2m-1}-l_{m-1}$, hence is $O(1/m)$. A finite exit therefore approaches a boundary value. With $b'=\lceil m/2\rceil$ we also have
\[
               P_m\ge P_{2b'}>\alpha P_{b'} .
\]
At energy $E$ in spacing $1/m$ the shift from $b'$ to $m$ multiplies spectral mass by $\exp[-2(m-b')E/m]$, bounded by $e^{-E/2}$ for $m\ge2$. This proves the upper tail in (192). The lower-energy tail is (163). These arguments also give (192) at the stated scales in the no-exit case. Tightness and $q_m=\int e^{-2E}\,d\nu$ prove the finite-exit assertion.

**Proof without an exit.** For any starting $b\ge m_0$, iteration of $\alpha<q_n<\beta$ over powers of two and monotonicity in between give
\[
      c (b/n)^{17}\le P_n/P_b\le C(b/n)^{15}\quad(n\ge b).
\]
For $0<s\le1/b$ choose $n=b+\lceil1/s\rceil$. The spectral integral for $P_n/P_b$ on $[0,s]$ costs at most a factor $e^4$ in bounding that probability above. For a lower bound choose $n=\lceil A/s\rceil$ with fixed $A>1$ such that $e^{-2A}<\alpha/2$. In the probability at $n$, the identity for $q_n$ forces at least $\alpha/2$ of the mass below $s$. In the probability at $b$ this interval thus has at least $(\alpha/2)P_n/P_b$, because all transfer multipliers are at most one. This proves (193) and its version at $b=m$ with $s=E/m$. The upper bound excludes an atom at zero. This proves the dichotomy.

**Comparison with one color.** For the single local rectangle without windows the three-dimensional integral in (179), with $b_l$ replaced by one, is asymptotic to a strictly positive constant times $n^{-4}$ by scaling its momenta by $n$. The angular numerator has degree two and the denominator degree one near zero, with the same exponential domination as in §39. Thus its doubling ratio tends to $2^{-4}$, outside even the no-exit interval. For three free colors the local power sixteen is precisely the launch used here. Distinguishing that theory uniformly requires resolving the finite-exit question.

## 48. A growing range of the free approximation in the actual law

**PROVED on paper.** The launch in §47 need not be confined to a fixed list of delays. There is an absolute $c>0$ such that at large $t$ **no first exit** is possible through $c\,t^{1/160}$ in lattice units. This is a small power, far short of exponential scales in $t$. It comes from a quantitative estimate on the field, without assuming smoothness of a limiting law in $t$. In the other direction the calibration in §46 can be done with $t_R\le C_W R^{160}$, and that in §45 with $t_R\le C R^{200}$.

Use states obtained by the construction (135)–(136), allowing converging bounded sequences of couplings in each state limit, as in §45.2. Choose the paths of §43 by taking coordinates in fixed order and moving monotonically in each. Write $X$ here for the **actual** scaled transported color flux, and $X^0$ for the projected Gaussian. For any list of at most six components on faces within coordinate distance $B$ of the root, where $B\ge2$ is integral and $t\ge1$, we have
\[
  \boxed{\displaystyle
    \left|\mathbb E\prod_j X_{p_j}^{a_j}
               -\mathbb E\prod_j (X^0)_{p_j}^{a_j}\right|
             \le C\left(B^{-1/2}+B^2/\sqrt t\right).}          \tag{194}
\]
The bound is absolute, not relative to a small long-distance product. We prove it by a local version of (181), with an averaged remainder controlled by a color reflection.

### 48.1 An open color line in the reflection

**PROVED.** For the $ij$ face, compare two translates separated by $k\hat i$, $k\ge1$. Transport their imaginary colors to a common base by the straight line on the $i$ axis joining their lower corners. Then
\[
               \mathbb E\,[X_{ij}(0)\cdot
                       X_{ij}(k\hat i)]_{\rm straight}\le0.   \tag{195}
\]
The subscript specifies the transport, not the globally chosen paths. For odd $k$ reflect in the site plane through the midpoint of the face centers. Conjugate the first face to the plane along its $i$ line. Its image is based at the **upper** corner in the $i$ direction of the second face and traverses the second face backwards there. Changing back to the lower corner cancels the last step on the straight connector. This gives exactly the minus sign, including for $k=1$. Sum the three reflected squares.

For even $k$ use the intervening half-integer reflection and stop the connector on the adjacent layer. In the proof of §33.2 first fix the crossing links to identity. The dot product with the straight connector was gauge invariant before this change, so in the new coordinates its middle crossing link is identity. The two halves now give the same three negative reflected products, without any need for separate gauge invariance of their components **in these coordinates**. Positivity there follows directly from the expansion of the crossing kernels. For $u,x$ use the geometric mean construction of §33.2 with the appropriate axis, then translate in the limit. For $y,z$ in the transverse torus one may fix crossing links at both opposite cuts, as they have distinct upper endpoints for periods at least four. The same expansion applies and passes to the infinite limit. This proves (195) at every finite $t$. In particular it strengthens the sign needed in §43.

If the frame for a collection of $ij$ faces moves in direction $i$ **last**, then at fixed remaining coordinates its paths differ only by a straight segment after their common part. This remains true on opposite sides of the root on that line by cancellation of reversed steps. By (143) and (195), for nonnegative weights $p_s$ on one such line,
\[
        \mathbb E\left|\sum_s p_s X_{ij}(s)\right|^2
                                            \le C\sum_s p_s^2 . \tag{196}
\]
Use the total color square before bounding a component. Changing from one coordinate order to another at a point $z$ costs at most $C_q(1+|z|)^2/\sqrt t$ in $L^q$ for a transported component. Indeed at most $C(1+|z|)^2$ elementary interchanges suffice, and one multiplies the frame error by a scaled face of bounded higher moment. A **single** framed link at $z$ differs from identity by at most $C_q(1+|z|)/\sqrt t$ in $L^q$, since appending one step costs only linearly many interchanges and a possible cancellation. Here $|z|$ may be taken as the sum of absolute coordinates.

### 48.2 Approximate equations at finite $t$

**PROVED.** Let $f$ be a product of at most five of the indicated components, including the empty product. For a coordinate and color unit link test $e$ based at $z$, the finite integration by parts of §43.2 gives
\[
  \left|\mathbb E[\langle X,de\rangle f]-
                      \mathbb E[\partial_{de} f(X)]\right|
                         \le C(1+|z|)/\sqrt t .                 \tag{197}
\]
In this formula the left member of the first expectation uses the incidence form on colors in the chosen common frames. The derivative of a frame path in one link costs at most one unit before the factor $1/\sqrt t$, because no link occurs twice in a monotone path. This bounds the divergence and derivatives of conjugations, including those of distant marks. In each incident plaquette the inserted direction, referred to its base in common frames, travels through at most four framed links, with error bounded by the last estimate of §48.1. The real part of the conjugated face differs from one by $O(1/t)$ in every fixed $L^q$ by (143). These bounds give (197) by the product rule and Hölder using the higher moments in (143).

Likewise on a unit cube based at $z$,
\[
                     \|(dX)_{\rm cube}\|_2
                                   \le C(1+|z|)/\sqrt t .       \tag{198}
\]
For the linear dependence on distance use a local frame on the cube, obtained by monotone paths from its corner. Each of its links then has $L^q$ distance $O_q(t^{-1/2})$ from identity. In this frame the linear sum around the cube cancels, and the remaining terms after scaling cost $O(t^{-1/2})$ in $L^2$. To compare each face with the global frame, append at most three steps to the global corner path and use the single framed link estimate. The comparison rotates the **scaled face**, whose fourth moment is bounded. This proves (198).

### 48.3 Heat averaging and the finite error

Use the ordinary lattice heat $H_s=e^{-s\Delta}$ componentwise and let $h_0$ be one coordinate and color unit face test in the list. The kernel is the product of the four one-dimensional probability kernels, each the law of a difference of independent Poisson variables of mean $s$, by expanding the two commuting shifts. Thus the expected squared displacement is $8s$. Each one-dimensional point mass is at most $C/\sqrt{1+s}$ by Fourier inversion of $e^{-2s(1-\cos k)}$. Use (196) with that coordinate equal to one direction of the face and use the triangle inequality for the remaining probability averages. Changing the path order back with the quadratic bound in §48.1 yields
\[
          \|\langle X,H_{B^2}h_0\rangle\|_2
                         \le C(B^{-1/2}+B^2/\sqrt t).          \tag{199}
\]
The componentwise change-of-frame estimate averages against a distribution with second moment about the root at most $C B^2$.

Put $A=\int_0^{B^2}H_s h_0\,ds$. Both $dA$ and $d^*A$ have weighted $\ell^1$ norm with weight $1+|z|$ at most $C B^2$. To see this, for the difference of a probability heat kernel and its unit translate use the Poisson expansion in the positive or negative direction involved. At $s>0$ the shifted law is represented in an expectation against the original Poisson variables by the density factor $N/s$ for that direction, since $n\,\mathbb P(N=n)/s=\mathbb P(N=n-1)$. Subtract one and use Cauchy–Schwarz. The weighted difference norm is at most $C(1+B+\sqrt{s})/\sqrt{s}$ because $\mathbb E(N/s-1)^2=1/s$. Integrate up to $B^2$ and sum the finitely many incidence differences. This also justifies the pairings below by absolutely summable tails.

The identity $h_0=dd^*A+d^*d A+H_{B^2}h_0$ now gives
\[
  \mathbb E[\langle X,h_0\rangle f]
       =\mathbb E[\partial_{\Pi h_0} f(X)]
                              +O(B^{-1/2}+B^2/\sqrt t).         \tag{200}
\]
Indeed sum (197) against $d^*A$. Pair $d^*d A$ by summation by parts and use (198) against $d A$, bounding the product with $f$ by Cauchy–Schwarz. Use (199) on the remainder. Finally $dd^*A=\Pi(I-H_{B^2})h_0$. Replacing it by $\Pi h_0$ in the derivative costs at most $C\|H_{B^2}h_0\|_{\ell^2}\le C B^{-2}$ by the product heat bound, since the derivative reads at most five coordinates of the test. The identical recursion without the error holds for the centered Gaussian with covariance $\Pi$, by differentiating its generating function. Induction on the number of factors, using $|\Pi_{ab}|\le1$, proves (194).

### 48.4 Consequences for the two scales

**PROVED.** For the local determinant $J$ any fixed-length loop in its definition can be expanded first in a local frame as in (198). Replacing the resulting elementary faces by globally transported ones costs at most $C_q(1+|z|)/\sqrt t$ in $L^q$ at a center $z$. Products at the same center can use one common frame because the determinant is invariant. Thus with $B=\lfloor t^{1/5}\rfloor$, for supports inside that radius with a fixed buffer of four steps, (194) gives
\[
          |t^3 P_n(t)-G_n|\le C t^{-1/10}.                    \tag{201}
\]
This also holds for the smoothed polynomial with its corresponding free covariance, since the window coefficients are nonnegative and sum to one. The estimate needs no lower bound on the norm of a projected axis.

For the local launch, choose $m_0$ in §47 large enough that the free ratio stays in a closed subinterval of $(\alpha,\beta)$ and $G_n\ge c_1 n^{-16}$ thereafter. In (201) use both $n$ and $2n$ for $m_0\le n\le c t^{1/160}$. With sufficiently small fixed $c$, both errors are arbitrarily small relative to the free values, and the support requirement is satisfied at large $t$. This proves the first-exit lower bound.

For §46 the two free covariances are asymptotic to positive constants depending on $W$ times $R^{-16}$. For §45 they are of order $R^{-20}$ by (182). Take $t=C_W R^{160}$ or $t=C R^{200}$ respectively, with sufficiently large fixed prefactor, to make (201) at both delays a small relative error. The supports fit since even $R^3$ is much smaller than $t^{1/5}$ here. The ratio is then strictly above the calibration value. In §45.2 only states arising as local limits of the specified approximants need satisfy this endpoint estimate. They have (195), as shown above. This gives the asserted upper choices for $t_R$. These polynomial costs establish a growing **free** range. They give no control of the expected logarithmic relation between inverse bare coupling and length in a matched family.

## 49. Where to continue

**FAILED as a mass-gap proof.** The spectral bounds have two useful normalizations. In §46 the physical support is fixed, with the coupling chosen by a single equation. In §47 the bare coupling sequence is prescribed and the time scale can be selected, while the source shrinks in physical size. Neither fixes the identification of a local field on the continuum trajectory. The fourth power allows support arbitrarily close to zero. The one-color comparison relies on an alternating frame absent for light. Its failure for light should not be interpreted as evidence against every massless theory of several colors.

**First unproved step for the prescribed sequence.** Decide whether the ratio of the **local determinant** leaves its free range at large finite $t$. A sufficient concrete target on the low side is $P_{2n}(t)<2^{-17}P_n(t)$ at some $n$ beyond (201). The finite-exit branch would supply the normalized limiting states of §47. It would still be necessary to control further scales. If one could prove indefinite retention instead, (193) would describe a genuine gapless channel of that state at the given lattice coupling.

**ARGUED, next calculation.** In (200) a product at two separated insertions was estimated by absolute errors at single faces. Even terms in which the derivative only moves the common color frame of a whole determinant were priced in that estimate. Those terms sum to zero before taking absolute values, because an infinitesimal common rotation is a trace-zero matrix acting on a determinant. Work first with the three cofactor derivatives at one base kept together in (197), and test their covariance with the determinant at the other base. The immediate quantitative question is how much of the first nonlinear contribution remains in $P_{2n}(t)-2^{-16}P_n(t)$ after subtracting the same expression for the projected Gaussian at finite $n$. A bound relative to the separated pair, with a sign and enough range to accumulate, is missing. The absolute bound (201) soon costs more than the pair itself. This is why I would continue the calculation.

## Sources and verification status

**CITED, primary passages read directly.** No priority or literature-exhaustion claim is intended. The estimates here have written proofs and do not assume convergence of a truncated expansion.

* Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf), §§3–4, especially p. 6 on field identification, the definition of the gap and the problem statement. Used for the target.
* C. H. Llewellyn Smith and N. J. Watson, [The Shifted Coupled Cluster Method: A New Approach to Hamiltonian Lattice Gauge Theories](https://arxiv.org/pdf/hep-lat/9212025), equations (1)–(4), (6)–(11) and the recombination identity immediately following (11). The exponential vacuum and the conjugated excitation equation have this precedent. Their approximation scheme supplies no numerical or convergence input here.
* Nilanjana Datta and Tom Kennedy, [Expansions for one quasiparticle states in spin 1/2 systems](https://arxiv.org/pdf/cond-mat/0104199), pp. 7–8, (21)–(23) and Theorem 1, plus the discussion of the volume limit at pp. 10–11. Related Kirkwood–Thomas method for a different system, including the sum anchored at a site. Consulted for context and attribution. The network bound and multiplier estimates above are derived here.

**CITED, supplied sources read in the indicated parts.** The local credits follow the supplied index. The SHA-256 prefixes identify the files used in this job, in lieu of a git revision. The brief and [index](drafts/push/README.md) have prefixes `f3712541255db967` and `71fe2e663cdb9b02` respectively. In particular I used the index's items 82–87 for orientation.

* Row 2732, Claude Opus 5.6, [An input that fails for a photon and in a fixed box, and what it gives](drafts/push/2732.md#L268), §§4.9–4.10, cell-sign, angle and grid constructions. Prefix 64fc666dd1f44964. The comparisons in §9 use their definitions only.
* Row 2744, Astra, [Start B of plan 2740](drafts/push/2744.md#L35), §14 and the scalar definition in §14.1. Prefix 5014abe455586f04. The zero-mode calculation here is independent of its numerical sign comparison.
* Row 2753, Astra, [What survives integration over the links?](drafts/push/2753.md), §§1–3 and 12, especially the common transfer, color contractions and tensor-factor warning. Prefix e79bb7e95e160959. The normalized convolution calculation here is for the rotation group with its defining trace.
* Row 2746, Astra, [The sign and the saving](drafts/push/2746.md#L468), §§25–26 and §§29–30, in particular (106)–(113) and the displayed target in §30. Prefix 3a2011c476d8ede0. Read directly. Section 19 uses its report and filter construction, the variational heat identity and the comparison of the two minima. The proof here changes the group, normalization and bare-coupling range and supplies the clean conditional gap. Row 2735, Astra, [One sign](drafts/push/2735.md#L631), §63 on the limits of two-point shell estimates. Prefix b64a912355556a27. Used for the choice of question.
* The local lead's [strong endpoint yardstick](record/FINISH.md#L73), opening comparison of the isotropic SU(2) endpoint, for context. No comparison of coupling reach between that action and (9) is inferred.

* OpenAI Yang–Mills release, [Wilson Yang–Mills comparators](_releases/OpenAI-YM-20261104/README.md), “What the comparators verify”, read directly for scope only. No release statement is a premise here.

**CITED, additional direct readings for §§21–32.**

* Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf), p. 6, definition and problem statement, consulted again for the distinction between the Hamiltonian spectrum and a single correlation.
* J. Greensite, Š. Olejník, M. I. Polikarpov, S. N. Syritsyn and V. I. Zakharov, [Localized eigenmodes of covariant Laplacians in the Yang-Mills vacuum](https://arxiv.org/pdf/hep-lat/0504008), abstract, §I on p. 1 and the adjoint discussion around Figs. 12–15 in §III, pp. 5–6. Read for comparison with numerical work on localization. None of the numerical conclusions or physical interpretations are premises for (84), (98) or (99).
* Row 2746 by Astra, [The sign and the saving](drafts/push/2746.md#L468), §§25.1, 26, 27.1–27.2 and 30. The one-form evolution, weighted derivative index and observed-wall experiment are used in §§23 and 25. Row 2732 by Claude Opus 5.6, [An input that fails for a photon and in a fixed box, and what it gives](drafts/push/2732.md#L268), §§4.9–4.10, and row 2744 by Astra, [Start B of plan 2740](drafts/push/2744.md#L35), §§14–14.1, were consulted directly for the comparison models. Only their definitions enter. No result about critical Ising or compact abelian phases is imported.

**CITED, direct readings in the continuation from §33.**

* Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf), §4, p. 6, definition and problem statement, and the qualification on weak existence on p. 12. The target includes field identification and a spectral gap of a theory, beyond a tight subsequence for a single observable.
* Marek Biskup, [Reflection Positivity and Phase Transitions in Lattice Spin Models](https://www.math.ucla.edu/~biskup/PDFs/papers/Biskup-Prague-notes.pdf), pp. 49–51, diagonal torus discussion around (5.55) and especially the warning across pp. 50–51 about simultaneously reflecting in both planes on a direct torus. Read for the geometry issue in §33. No assertion about spin-model thermodynamic limits is used for Wilson links.
* Roberto Fernández, Jürg Fröhlich and Alan D. Sokal, [Random Walks, Critical Phenomena, and Triviality in Quantum Field Theory](https://webspace.science.uu.nl/~ferna107/papers/root.pdf), §13.4, discussion immediately following (13.71) and bibliography entry [218]. Read while checking whether one could import reflection positivity for translation-invariant states. The paragraph concerns pair couplings. I did not use such an import. The underlying paper by Jürg Fröhlich, Robert Israel, Elliott H. Lieb and Barry Simon, [Phase transitions and reflection positivity. I. General theory and long range lattice models](https://doi.org/10.1007/BF01940327), was known here through [218] and bibliographic data only. No theorem from it is used.
* The supplied [push index](drafts/push/README.md), items 82, 83 and 85–87, has prefix `2e82fd4104fe47f6` in this continuation. The earlier prefix above records an earlier reading. I used the definitions of the cell and tube weights in [2732](drafts/push/2732.md#L268), §§4.9–4.10, and the scalar stress definition in [2744](drafts/push/2744.md#L45), §14.1, directly. The named expert prompt is a proposed prompt, not a quotation or a source of a mathematical claim.

**Verification.** The first three paper entries above record session one's readings. No outside paper known only through the record is used as a premise. I have not checked the continuum constructions or run Lean. The arithmetic sources [Prices](work/Prices.lean), [Staples](work/Staples.lean), [Pair](work/Pair.lean) and [Sweep](work/Sweep.lean) cover finite integer comparisons only. Exact computations and logs are linked at their use in §§13–14. The two spectral grid logs linked after (157) are exploratory only. Sections 21–49 use analytic estimates, without a new finite search or numerical comparison as a proof step. The scalar polynomial inequalities in §§37 and 40 are proved by expansion with the factors given there. [Delayed.lean](work/Delayed.lean) is an unrun Mathlib source for the cleared algebra and numerical comparisons only. It does not formalize the field proofs. No floating point enters the proof. No independent referee has checked this note.

