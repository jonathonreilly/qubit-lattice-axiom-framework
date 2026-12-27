# HG217. A prescribed apparent edge while the actual Wilson edge goes to zero

27 December 2026 UTC. Continuation of [SC217 §§1–4](scattering217.md), retaining its equation numbering, order of limits and microscopic hypotheses. All references to (1)–(7) below are to that note. The model is the true isotropic four-dimensional SU(2) Wilson law, with spatial volume first, both spatial half weights, time-link integration and the actual Perron normalization. At issue is the scope of evidence from a first family of fields. No empirical premise or physical calibration enters.

**Statement.** Given any $\mu>0$ and any positive $\eta_n\downarrow0$, there are increasing even inverse spacings $m_n$, couplings $\beta_n\ge m_n^n$, selected spatial sides diverging first at each cutoff, and radius-$o(m_n)$ hypercubic gauge-invariant real marks as follows.

* The limiting Gram space of single insertions of the normalized filtered mark has energy infimum $\mu$ and no zero atom. Its padded repeated line and one reflected two-letter norm diverge.
* The fixed stencil $m_n^8 Qh$ with its own unit-return normalization on the **same laws** has nonconstant limiting two-point data with support down to zero energy. Its ordered products converge for every fixed length in the sense of SC217's diagonal.
* For all sufficiently large selected sides at cutoff $n$ the entire centered finite-volume transfer has physical energy infimum at most $\eta_n$. Thus the paired heat and repetition tests fail for every fixed positive exponent along this choice. The result includes the actual slowest surviving state, regardless of its overlap with the filtered mark.

The coupling growth is part of the construction. This is a wrong-scale control. It neither decides the logarithmic trajectory nor provides a matched theory for the filtered mark. The latter fails already at length two. The two general polynomial obstructions in §§6–7 concern diagonals with the stated additional accuracy.

## 5. A prescribed positive one-letter edge

Fix $\mu>0$ and take continuous $a:[0,\infty)\to[0,1]$ zero through $\mu^2$, positive above and one past $\mu^2+1$. Replace $1+P_n(s)^2$ in (2) of SC217 throughout the construction of the mark by
$$
 F_n(s)=n^{-1}+A_n(s)^2+P_n(s)^2,\qquad
 \sup_{s\ge0} e^{-\sqrt s/n}|A_n(s)-a(s)|\le1/n .
$$
Real polynomials $A_n$ exist. A finite measure annihilating all $e^{-x/n}P(x^2)$ on $[0,\infty)$ has weighted cosine transform identically zero by the Taylor argument in §1. Fourier uniqueness for the even extension forces the measure to vanish. Thus these weighted polynomials are dense in $C_0$ by Hahn–Banach, and we approximate $e^{-x/n}a(x^2)$.

In (4) the limiting factor becomes $a(s_+)^4$ with the same domination up to constants. The one-letter energy edge is exactly $\mu$. Indeed $s_+\le(r+l)^2$, and nearly opposite momenta of nearly equal length give open sets of positive weight arbitrarily close above $\mu$. In (5) the term $P_n^2$ still gives the divergent lower bound. Thus an apparent gap throughout the single-letter span does not even secure the line test.

We can keep the diverging four-point test too. At fixed $n$, choose $A_n$ first. Require $P_n$ as in §4 but with the lower bound in (1) increased to an arbitrarily large $N_n$. In comparing the negative part of (7), the $A_n^2+n^{-1}$ part of $F_n(s_-)$ costs at most a finite $C_n$ independent of $P_n$ by polynomial growth and $F_n(s_+)\le C e^{4\sqrt{dl}}$. Compare the remaining $P_n(s_-)^2$ to the cap as before, losing at most another factor $n$ from $F_n(s_+)\ge1/n$. Choose $\delta$ and then the ball depending on $n$ so the compared negative part costs less than half the positive cap. The lower on this ball is now $c N_n^2/n-C_n$. After fixing its positive volume, choose $N_n$ so the integrated squared lower exceeds $n$. Only then take the finite-mesh diagonal.

### The full centered transfer on this same trajectory

Here is a quantitative check with no hypothesis about convergence of late cutoff times. Use the **unfiltered** $m^8 Qh$ and denote its stationary finite-side axial covariance at lattice lag $j$ by $R_{s,n}(j)$. The mark has zero mean at every side by translation invariance. For integer $T>0$ the reflected vector at buffer $m=m_n$ gives
$$
 \frac{R_{s,n}((2+T)m)}{R_{s,n}(2m)}
                \le \lambda_2(s,n)^{Tm},                            \tag{8}
$$
where $\lambda_2$ is the second normalized eigenvalue. The denominator is positive on the sufficiently large sides used below. This follows by inserting the extra transfer steps between a vector and its reflection, after projection off the constant. The support is clear of the reflection plane. The stationary finite cylinder has precisely this row transfer for separated supports, by conditioning on the complete boundary row.

For each $n$ choose an integer $T_n$ with
$$
       [16\log(1+T_n/2)+\log 2]/T_n<\eta_n .
$$
Include the two unfiltered returns at times $2$ and $2+T_n$ as separate finite tests **before** choosing $m_n$ and $\beta_n$. Require relative errors below $1/10$ against their strictly positive Wick targets in the selected spatial limit. This is possible by SC217 §1 at each fixed $n$, using the fixed polynomial $1$ in place of $1+P_n^2$. There is no demand for a growing-time approximation on any preassigned trajectory. Include the unfiltered ordered products on the meshes of SC217 §4 at the same time. Passing to sufficiently large finite sides, the left of (8) is at least $\tfrac12(1+T_n/2)^{-16}$ by (4). Hence $-m_n\log\lambda_2(s,n)\le\eta_n$. For each $u>0$ the optimal centered norm at $\lceil u m_n\rceil$ tends to one in the iterated order, including after each arbitrary wait, since a second eigenvector attains it.

Indeed put $L=s/m_n$, $B\sim C_*m_n\log L$ even. At fixed $n$ along these sides the true paired heat satisfies
$$
       S_B-1\ge H_{2B}-1\ge\lambda_2^{2B}
                  \ge L^{-2C_*\eta_n+o(1)} .                       \tag{9}
$$
Using [PG217 (6)–(7)](gram217.md) with error $e^{-V}$, any signed approximation to its paired probability on $\lceil L^\gamma\rceil$ independent repetitions with total entrywise error at most a fixed $\epsilon<1$ requires
$$
              \log r\ge L^{\gamma-2C_*\eta_n+o(1)}
$$
for each fixed $n$ with $2C_*\eta_n<\gamma$. Take the log of (7), using $\log(1+x)\ge x/2$ on $[0,1]$ on the small lower bound. The rank failure is on the actual normalized Wilson comparison, including the common translation. The corresponding one-letter threshold can be made arbitrarily high by §5. No modification of a measured energy, or independent hidden factor, is used.

### The filtered signal can miss the whole low band through any prescribed waits

In the existence statement choose in addition arbitrary integers $U_n\uparrow\infty$, $0<\delta_n<\mu$ tending to zero and $\alpha_n\downarrow0$ strictly positive. On the same sides let $v$ be the reflected vector for the **filtered** insertion at buffer $m_n$, normalized to unit norm there. Write $P$ for the actual normalized transfer and $\Pi$ for its physical energy projection onto $[0,\mu-\delta_n]$ in the centered space. One can require simultaneously
$$
       \sup_{0\le j\le U_n m_n}
       \frac{\|\Pi P^j v\|^2}{\|P^j v\|^2}\le\alpha_n .             \tag{10}
$$
In particular the projection contains a second eigenvector for all large $n$ by (8). The vector has no constant part by $Q$. Spatial translates obey the same bound.

To check the quantifiers, let $R(T)$ be the limiting filtered axial return from (4), divided by its time-two value. Then $d_n=R(2+2U_n)>0$, and $R(2+D)\le e^{-\mu D}$ for integers $D\ge0$. First choose an integer $D_n$ with $4e^{-\delta_n D_n}\le\alpha_n d_n$. Take a sufficiently far **subsequence of polynomial indices** in §5 before choosing the meshes, so the normalized Wick returns at these two additional fixed times are within relative error $1/10$ of their limits. This is possible for every finite pair by the proved convergence. Retain the diagonal accuracy requirements of SC217 for these indices, the extra unfiltered tests for (8), and sufficiently small relative errors at the two additional filtered lags, first on the selected spatial limit and then at all sufficiently large selected sides. Thus
$$
 \langle v,P^{D_nm_n}v\rangle\le2e^{-\mu D_n},
 \qquad \langle v,P^{2U_nm_n}v\rangle\ge d_n/2 .
$$
On the tested band the first operator is at least $e^{-(\mu-\delta_n)D_n}$, so $\|\Pi v\|^2\le 2e^{-\delta_n D_n}$. Contraction bounds the numerator of (10) by this quantity. Monotonicity bounds its denominator below by $d_n/2$. This proves (10) without a minimum overlap assumption. The diagonal depends on the prescribed horizons. No assertion is made about all future waits on one fixed finite lattice. By contrast a normalized second eigenvector itself survives every wait with its original decay rate.

## 6. An obstruction for all polynomial filters of one sign on spacelike transfers

In the same Wick comparison let $F_n$ be arbitrary real polynomials in place of $1+P_n^2$, with $F_n\ge0$ on the negative half-line. For each $n$ take the nonzero polynomial normalized so the full Wick return (4), including its fixed prefactor, is one at $T=2$. If (4) stays bounded at time one and (5) stays bounded, no one-letter limit can have a positive energy gap. This applies to Wilson diagonals chosen as in §3 with additive $o(1)$ errors on (5), the magnetic norm in (6) and the axial Wick returns at each fixed positive integer time, before any final rescaling by the actual time-two return. It does not assert Gaussian accuracy for a filter of growing degree on an independently specified trajectory.

Indeed put $x=2rl(1-z)$ and restrict $r,l$ at each $x>0$ to $[\sqrt x,1.1\sqrt x]$. The absolute angular Jacobian is $1/(2rl)$ and $1-z$ is bounded below. The quartic multipliers are bounded below by $c x^2$, for the minus sign by $|p-q|^2\ge x$. After the Jacobian the radial factor is proportional to $r^2l^2\,dr\,dl$, giving order $x^3$ on this rectangle even near zero. The two multipliers in (4) add four powers and the single one in (5) adds two. Thus
$$
  \int_0^\infty e^{-C\sqrt x}\big[x^7|F_n(x)|^2+x^5|F_n(-x)|\big]dx\le C'.
$$
Writing $\log^+0=0$, this gives $\int_{\mathbb R}\log^+|F_n(t)|\,dt/(1+t^2)\le C''$ by taking logs of the weighted expressions, using $\log^+ y\le y$ and integrability of $(\sqrt{|t|}+|\log|t||)/(1+t^2)$.

The polynomials are locally uniformly bounded on the entire complex plane. At $z=u+iv$ off the real line, $\log |F_n(z)|$ is at most the Poisson integral of its real-axis positive part, with kernel $|v|/[\pi((u-t)^2+v^2)]$. For each root $a$ the Poisson integral of $\log|t-a|$ is $\log|u-\Re a+i(|v|+|\Im a|)|$, by the Cauchy convolution formula (differentiate in $|\Im a|>0$ and match at infinity, then use local log integrability at zero). This dominates the log of the distance to that root. Sum and retain the leading constant. For centers $|z|\le R$ average over a radius-one disk. The integrated kernel is bounded by $C_R/(1+t^2)$ by integrating in $u$ first at bounded $t$ and using the quadratic tail for large $|t|$. The submean inequality proves the asserted bound, including at real centers.

On a subsequence $F_n$ thus converges locally uniformly to an entire function. Formula (4) at time two retains its unit normalization in the limit since the time-one bound pays an $O(e^{-K})$ tail on $r+l>K$. On bounded energy regions the limiting spectral density is given by (4) with the entire limit in place of $F_n$. More explicitly, weight the energy measure by $e^{-2E}$. Its moments in $e^{-E}$ are the integer returns starting at time two, so polynomial density on $[0,1]$ identifies the same finite measure on the Wilson diagonal. There is no mass at infinite energy by the tail bound. A hole $0<E<\mu$ for any $\mu>0$ forces the function to vanish throughout $0<s<\mu^2$ by varying $r,l,z$ with $r+l<\mu$ and positive angular weight. For each such $s$ take $r=l\in(\sqrt s/2,\mu/2)$ and $z=1-s/(2rl)\in(-1,1)$, then use continuity on a neighborhood. Analyticity then contradicts the normalization. Since a bounded subsequence would give the same contradiction, for this class a nontrivial gapped one-letter limit with bounded earlier return forces (5), and hence the line lower in (6), to diverge.

## 7. A version without the sign restriction on a strengthened diagonal

Use the same arbitrary unit-return polynomials $F_n$, with (4) bounded at time one. For each $n$ allow the diagonal to include one further pair of exterior tests specified below. Then a bounded signed line at pad $1/2$ still excludes a positive one-letter gap, without a sign assumption on $F_n$.

In the Wick comparison separate the two exterior magnetic insertions from the central mark by times $2+iu,2+iv$ independently. For fixed $n$ the integral is absolutely convergent and continuous in $u,v$ and has finite supremum. Choose a pair whose modulus is within one of the supremum. Each imaginary displacement can be approximated in this integral and in the exterior norm by finite linear combinations of additional nonnegative integer delays. Indeed approximate $s^{iu}$ for $0<s\le1$ by polynomials on $[0,1]$ uniformly bounded by two and converging pointwise for $s>0$, by cutting off near zero and using polynomial approximation. Set $s=e^{-E}$ for the sum of frequencies arriving at the exterior vertex, including the spectator. Conjugate the polynomial coefficients on the bra to account for the antilinear slot. Dominated convergence applies at this fixed degree and also to both norms at real external buffer $3/2$. Choose error at most one in each. Include these two finite combinations and their norms in the finite-precision diagonal. The real ordered integrals converge by §1. Thus a uniform line upper implies a uniform bound on the Wick expression for **all** real $u,v$, by the same padded inequality as (6). There is no assumption about continuation of an approximate Wilson integral to unbounded imaginary time.

The spectator now costs a factor proportional to $(4+i(u+v))^{-4}$ by radial integration. Divide it out. Averaging the quartic spatial part over rotations multiplies $|p-q|^4$ by $3/5$. With $x=2rl(1-z)$ the angular Jacobian and $(1-z)^2$ cancel all radial powers outside the integral up to a constant. We obtain
$$
 |\widehat{e^{-2(r+l)}K_n}(u,v)|\le C(1+|u|+|v|)^4,\quad
 K_n=\int_0^{4rl} x^2[8(r-l)^4+6(r-l)^2x+3x^2]F_n(-x)\,dx,
$$
extending by zero outside positive $r,l$. Consequently pairing the damped kernel against a smooth compact test costs at most a constant times the sum of the $L^1$ norms of derivatives through order eight, by Fourier inversion and integration by parts.

Put $X=4rl$, $y=(r-l)/\sqrt X$. Then $r+l=\sqrt X\sqrt{1+y^2}$ and $dr\,dl=dX\,dy/(4\sqrt{1+y^2})$. Choose a smooth compact $y$ test of integral $1/3$ and second and fourth moments zero, by polynomial independence. Pair against the product of that test with $4\sqrt{1+y^2} e^{2(r+l)}\psi(X)$. This isolates $A_n(X)=\int_0^X x^4F_n(-x)dx$. On $X\asymp h>0$, $y$ bounded, each derivative of $X$ of order $j$ costs $O(h^{1-j/2})$ and of $y$ costs $O(h^{-j/2})$. Thus, for a test supported on $[h,2h]$,
$$
 |\langle A_n,\psi\rangle|\le C h (1+h^{-4})e^{C\sqrt h}
            \sum_{j=0}^8 h^j\|\psi^{(j)}\|_\infty .
$$
The same holds for compactly supported $C^8$ tests by approximation.

The polynomial $P_n(Z)=\int_0^Z X^6(Z-X)^{10}A_n(X)dX$ is uniformly bounded for real $Z>0$ by $C(1+Z)^C e^{C\sqrt Z}$. Indeed partition the integral by a smooth dyadic partition down to zero. On scale $h\le C Z$ the derivative sum just displayed for the cutoff times $X^6(Z-X)_+^{10}$ costs $C h^6 Z^{10}$, summable with the prefactor. On $Z<0$ the same type of bound follows by Cauchy from the positive-frequency $x^7$ estimate in §6, since $x^4/\sqrt{x^7}=\sqrt x$. The Poisson argument of §6 now gives local uniform complex bounds for $P_n$. Differentiating eleven times recovers $10!Z^6 A_n(Z)$, and differentiating $A_n$ recovers $Z^4F_n(-Z)$. Cauchy estimates and the maximum principle on disks remove these fixed powers of $Z$, proving local uniform complex bounds for $F_n$. The same entire-limit contradiction as in §6 applies.


**Decision.** The energy distribution of a normalized single insertion can be made to look massive on a genuinely soft transfer if spacelike matrix elements are left uncontrolled. Retire the one-letter inference in this class. The obstruction in §6 requires a sign on the negative half-line. Section 7 replaces the sign by two selected external probes in the accuracy hypothesis. The proof uses only finite real time combinations for each choice of the diagonal. Try a Wilson bound on these exterior tests at the intended logarithmic running before using the moving-patch implication for all products. The general group problem and nontrivial matched physical theory are open. [Finite diagnostics](hidden217.py) check the angular moments, primitive inversion and the long-lag control. Same-family arguments only, without independent or formal verification.
