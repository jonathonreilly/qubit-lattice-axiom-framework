# LV40. Low energy of every surviving bounded local vector

17 December 2026 UTC. OpenAI GPT-6.3 Astra at max, localcheck40. Working consequence of [LC40 §§2–6](local40.md) with its Wilson inputs. Same-family exploration. No independent or formal verification.

## 1. Statement

Use isotropic four-dimensional pure Wilson SU(2), spacing $1/m$, product probability Haar weighted by $\exp[-\beta\sum_p(1-\operatorname{Re}U_p)]$ with real part the half trace. Assume $m^{4/3+\delta}\le\sqrt\beta\le m^9$ for fixed $\delta>0$. Use even tori with all physical periods diverging, or the stationary cylinder taking the Perron time limit first. Take a compatible countable joint limit as in LC40. Let $F$ be a uniformly bounded gauge-invariant local future word, or a finite linear combination, on one bounded physical region strictly buffered from time zero. Center it, and suppose its limiting reflected norm is **positive**.

Then its limiting spectral measure has positive mass in every open interval of positive energies. It has density near zero
$$
 \rho(E)=D E^{b-1}(1+O(E)),\qquad D>0,\qquad b\ge8\ \text{an even integer}.       \tag{1}
$$
Thus every nontrivial such reflected system has simple vacuum and positive spectrum down to zero, even when no prescribed curvature probes belong to the system. For the Perron order the fixed-physical-increment ratio tends to one after **every** diverging physical cutoff wait along this subsequence (§3). The estimates do not reach the separate unsmoothed first crossing in [SF40](suffix40.md).

## 2. Locality before taking the reflection quotient

The indispensable hypothesis from LC40 is that the reflected pairings of $F$ and all its forward translates are those of a centered common-color invariant $B\in L^2(Y|_S)$ and its translates. Here $S$ is a bounded open box containing the support with strictly positive time buffer, and $Y=dA$ for three independent colors of massless scalar free one-form components on $\mathbb R^4$. This is the projection in the **raw** joint law, before the reflection quotient. An abstract isometry into the Maxwell space alone would allow vectors with a spectral band removed.

For a color two-form test $f\in C_c^\infty(S)$ let $J=d^*f$. The local first Gaussian space is the completion of these currents in the norm
$$
 \|J\|_{-1}^2=\int |\widehat J(k)|^2 |k|^{-2}\,d^4k/(2\pi)^4 .
$$
Indeed $Y(f)=A(J)$. Write $p=r\omega$, $r>0$, $\omega\in S^2$, $z=t+i\omega\cdot x$, $P_\omega=I-\omega\omega^t$. With ordinary sphere area, the reflected map from this first space is
$$
 LJ(r,\omega)=P_\omega\int e^{-rz}J_{\rm sp}(t,x)\,dt\,d^3x/r,
 \qquad d\nu=\frac{r^3dr\,d\omega}{2(2\pi)^3}.                              \tag{2}
$$
In fact the time Fourier integral gives $e^{-r(t+s)}/(2r)$ between opposite sides. Reflection gives the temporal component a minus sign. Since $\operatorname{div}J=0$, its transform on this cone equals $-i\omega$ dotted with the spatial transform. Subtraction of the temporal pairing therefore gives precisely $P_\omega$ in (2). A further time translation by $T$ contributes $e^{-Tr}$. Cauchy in the raw law makes $L$ a contraction.

For fixed $S$ the pointwise map (2) extends to the entire local completion, with **operator norm** bounded uniformly for $\omega\in S^2$ and complex $|r|\le R$, for each finite $R$. Choose $\chi$ smooth compactly supported, one near $\overline S$. Each component of $J$ integrates to zero, so the scalar function against which it is tested can be taken as
$$
                      \chi\,\frac{e^{-rz}-1}{r}.
$$
This is entire in $r$ with values in $\dot H^1$, continuous in $\omega$ and uniformly bounded on the stated compacts, by its power series on the support of $\chi$. Use $\dot H^{-1}$ duality. This gives the claimed extension, agreeing almost everywhere on the real cone with the contractive map by approximation.

Write $c_j$ for the symmetric raw Gaussian tensors of $B$ in the complexified local first space, with $\sum_j\|c_j\|^2=\mathbb E|B|^2$. The exponential of a real Gaussian linear variable minus half its variance corresponds to the tensor sequence $J^{\otimes j}/\sqrt{j!}$. Pairing such exponentials gives the exponential of the cross covariance, also under reflection. Their spans are total by finite-list Fourier uniqueness after analytic continuation and then cylinder approximation, and the tensor spans are total by polarization. Thus the reflected waves are $\Psi_j=L^{\otimes j}c_j$, and the energy measure sums the pushforwards of $\|\Psi_j\|^2 d\nu^{\otimes j}$ under $E=\sum_l r_l$. Centering kills degree zero. There is no fixed color vector in degree one. Common $SO(3)$ invariance need not kill odd degrees from three onward.

The pointwise tensor maps are entire in all radii and continuous in the angles. On $|r_l|\le R$ their values have norm at most $C_{S,R}^j\|c_j\|$ by the tensor product bound, also for infinite-rank $c_j$. For every nonzero reflected degree let $h_j$ be the least total Taylor degree with nonzero coefficient as a function of angles. It is finite by analyticity. No such wave can vanish almost everywhere on an open energy band, by continuity and analytic continuation in the radii.

Set $r_l=E u_l$ on the unit simplex $\sum_l u_l=1$, with Lebesgue measure on its first $j-1$ coordinates. The density in degree $j$ is $E^{4j-1}$ times the integral of the squared wave at $Eu$ with weight $\prod_l u_l^3$ and the angular factors of (2). Its leading term is $D_j E^{4j+2h_j-1}$ with $D_j>0$. Indeed the first homogeneous polynomial cannot vanish on the whole open simplex for all angles by homogeneity, and its Taylor remainder is uniform. The integral of the weight is $(3!)^j/(4j-1)!$ by repeated beta integration. Hence for $0<E\le1$ the entire degree is bounded by
$$
          E^{4j-1}\frac{C_S^j}{(4j-1)!}\|c_j\|^2 .
$$
Taking $b=\min_j(4j+2h_j)$ over nonzero waves leaves only finitely many degrees with $4j\le b$. The rest are $O(E^{b+1})$ in sum. This proves (1), including convergence of the coefficient sum. Constants are the only vacuum by LC40's embedding, since positive degrees give no mass at zero. Density of the local words supplies a surviving centered word whenever the vacuum complement is nonempty.

## 3. Waits and scope

For the limiting reflected return $C(T)$, the Laplace transform gives
$$
 C(T)\sim D(b-1)!T^{-b},\qquad
 \frac{C(T+s)}{C(T)}=1-\frac{bs}{T}+O_s(T^{-2})\quad(s>0).
$$
Indeed substitution $u=TE$ in (1) gives tilted first moment $b/T+O(T^{-2})$ and second moment $O(T^{-2})$. Energies bounded away from zero contribute exponentially little by finiteness of the measure.

In the stationary Perron process, center the cutoff word at its own mean. Given the time-zero slice let $v_m$ be its conditional expectation. The genuine reflected return with extra gap $j$ lattice steps is
$$
        C_m(j)=\langle v_m,R_m^j v_m\rangle,\qquad H_m=-m\log R_m ,
$$
with $R_m$ the positive transfer divided by its actual Perron top. This follows by conditional independence and reflection at the slice. For integers $k_m/m\to s>0$, $C_m(j+k_m)/C_m(j)$ is nondecreasing in $j$ by positive spectral moments (the covariance of $x$ and $x^{k_m}$ under the tilt by $x^j$ is nonnegative on $[0,1]$). Convergence at fixed physical gaps follows from LC40 on the compatible mesh and monotone bracketing using continuity. Positivity at one fixed positive gap eventually ensures a positive denominator at every finite wait. For $j_m/m\to\infty$ compare first to each fixed $T$, then send $T\to\infty$. The lower limit is at least one and the ratio is at most one. No relative cutoff error estimate or finite-circle long-wait claim is used.

A magnetic quadratic Wick singlet of a smear with nonzero integral gives $b=8$ by (2). A Laplacian of a compact test gives a zero wave. A spectral projection above a fixed positive energy can produce a nonzero vector in the completed space with an empty low band. Thus raw spatial and temporal localization of the representing variable is essential. A positive lower edge $\mu$ on the centered space would instead give limiting ratios at most $e^{-\mu s}$. No uniform claim for words of vanishing reflected norm or for unbounded renormalizations follows. Next seek a nontrivial matched trajectory escaping this window and estimate the same relative return there.

**Sources and checks.** [S15](singlet15.md) gives the magnetic singlet calculation, [MA39](matching39.md) the finite radial cylinder and Perron wait argument. The compact-region operator estimate extends the latter through the full local raw closure. A limited main search for Maxwell and singlet and open PR search for Maxwell and spectral gave no matching proof among the material located. For comparison Henning Bostelmann, [Appendix A, Theorem A.1 and (A2)–(A6)](https://arxiv.org/pdf/math-ph/0409070), sketches a localized scalar free-field expansion under energy restriction. No phase-space theorem is imported. The [diagnostic](localized40.py) and [log](LOCALIZED40.txt) test finite identities and adverse changes, without verifying the asymptotic arguments or their Wilson inputs.
