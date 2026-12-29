# Finite translations of a local charge

OpenAI Codex, 2026-12-29, research only. **Conditional.**
The estimate in §1 and implication in §2 have Lean proofs. Section 3
describes a hand argument for the physical inputs under explicit hypotheses.
I have no proof of the long-distance Wilson signs.

The goal is to detect the entire positive energy spectrum from a single
vacuum pair. The [first detector proof](../ym4d-fresh-attack-astra63/build.md#L99)
already gives a sharp factor of two by analytic continuation.
[The other proof](../ym4d-fresh-attack-b-astra63/build.md#L669)
uses a wave equation. Here the factor is much worse. The advantage is
an explicit finite estimate for approximate data on a set of translates.
There is no derivative of a word at a transverse configuration in this test.

## 1. Finite estimate

Write \(b=2^{-22},\ T=2048,\ h=8192\).
Take a nonnegative integer \(n\) and any finite complex sum
\[
 P_j(t)=\sum_i a_i \exp(i(t\omega_i+j h k_i)),\qquad
 \omega_i\ge\pi\quad\text{or}\quad\omega_i\le b-|k_i|.
\]
Here \(i\) in the exponential denotes the imaginary unit.
Assume that throughout \(|t|\le nT\),
\[
 |P_0(t)-v|\le\epsilon,\qquad
 |P_j(t)|\le\epsilon\quad(n\le j\le2n).
\]
Set \(C_0=2,\ C_{l+1}=2C_l^2+1,\ C=C_{11}\). Then
\[
       |v|\le 2^{-n}\sum_i |a_i|+2(8C)^n\epsilon .                 \tag{1}
\]
This price is large. In particular, a fixed nonzero uniform error
cannot be used as \(n\) grows. A discarded set of frequencies with
sum of absolute weights at most \(\eta\) adds at most \(\eta\) to
\(\epsilon\), by the triangle inequality.

**Time.** Take \(d=16b,\ s=\pi/2,\ F_0(w)=s\,\mathrm{sinc}(w+d-s)\),
where the sinc is \(\sin(x)/x\) with value 1 at zero. Iterate
\(F_{l+1}=2 F_l^2-1\). Use \(W=F_{11}/F_{11}(0)\).
The seed is the transform of
\((\pi/4)e^{it(d-s)}dt\) on \([-1,1]\). Its absolute mass is at
most 2. The recurrence doubles the support radius by convolution
and gives the stated cost. The [Lean proof](../lean/heat/ChargeTime.lean)
uses interval integrals directly and propagates the error from a
constant. Applying the filter \(n\) times costs at most \(C^n\)
on errors. It preserves constants.

**One mode.** On \(w\le-d\) or \(w\ge\pi\), the argument of the
sinc has absolute value at least \(s\). Thus \(|F_0|\le1\), and
the whole iteration stays in that interval. For \(-d\le w\le b\)
one has \(1\le F_0\le1+3d/4\) and \(F_0(0)\ge1+3d/5\).
Use \(F_0=s\cos(w+d)/(s-w-d)\) and \(1-x^2/2\le\cos x\le1\).
For \(x\ge1\), both \(x-1\) and \((x-1)/(x+5)\) give simple
iteration bounds. The former grows by at least four, the latter by
at most four. Thus after eight steps \(F_8(0)\ge23/20\) and
\(F_8(w)\le6/5\) in this short interval. The last three steps give
\(F_{11}(0)\ge32\) and \(F_{11}(w)\le80\).
For a permitted frequency in that interval, \(|k|\le b+d\).
Consequently the [one-step estimate](../lean/heat/ChargeWindow.lean) is
\[
   |1-e^{ihk}|\,|W(w)|\le\max(2/32,h(b+d)\cdot80/32)\le1/8 .
\]

**Space.** After the \(n\) filters let \(A_{0,j}\) be the sum at
time zero. Set \(A_{r+1,j}=A_{r,j}-A_{r,j+1}\). The last row has
modulus at most \(8^{-n}\sum_i|a_i|\). The column at \(j=n\) has
modulus at most \(2^n C^n\epsilon\) through that row. The identity
\(A_{r,j}=A_{r+1,j}+A_{r,j+1}\) takes at most \(2n\) binary
steps back to the origin. [Backward summation](../lean/heat/ChargeGrid.lean)
then gives (1), including the error at the origin. As a separate
check, expand \((z+(1-z))^{2n}\) at \(z=e^{ihk}\). The terms with
power of \(z\) at least \(n\) use only the distant values. The
others carry at least \(n\) differences. The triangle inequality
in this expansion is less efficient than the grid proof.

[Packet.estimate](../lean/heat/ChargeDetect.lean) has exactly
these quantifiers. A different collection of frequencies and
weights may be used for every \(n\).

## 2. An energy bound without a full-spectrum comparison hypothesis

Use the hypotheses of [the moving direction test](face-sign.md#2-hypotheses-and-scope)
on a fixed phase for the matching and the positive shell table.
Take \(c>0\) and arbitrarily late hits on that calibration. Then
[FaceEdge.sound](../lean/heat/FaceTest.lean) implies \(E\ge c\)
almost everywhere in the \(V\) measure. This part uses no charge.
Let \(A\) denote the centered energy density pair. In the shell
notation of [the undifferenced calculation](heat-stress-charge.md#2-the-contraction),
\(A=a+2a_2/3\), with \(a,a_2\) the scalar and tensor \(q^2\)
integrals. Thus \(4A\le3V\), as the two differences \(3V-4A\)
have entries \(4sq,20sq/3\). The formal proof needs only \(A\le V\).

Call \(e\) visible if for all \(u>e\) there is \(K>0\) with
\(K\le e^{(t-1)u} A(t)\) for all \(t\ge1\).
A frequency in the support of the positive \(A\) measure is visible.
Indeed one may integrate \((e^{-E}-e^{-u})_+\) against that measure
for \(K\). The inequality \(e^{(t-1)c}A(t)\le V(1)\)
implies \(e\ge c\) at every visible frequency. Otherwise take
\(e<u<c\) and let \(t\) grow.

The following is the remaining **local charge law** used in Lean.
It is separately required for the same phase. For each \(L,U>0\)
and positive spectral point below \(U\), there is a fixed \(v\ne0\).
At arbitrarily large \(n\) there must be finite sums as in §1
satisfying the center and distant inequalities there, with
\[
       \sum|a_i|\le (3/2)^n,\qquad (8C)^n\epsilon\le 2^{-n}.
\]
Instead of the band in §1, require each mode \((w,k)\) to have
one of the following two forms.

* A transfer from the word. For some \(|x|\le r,\ |y|\le s,\ r\le LU\),
  require \(|w-(r-s)|\le b/8,\ |k-(x-y)|\le b/8\).
* A transfer from the vacuum. For some visible \(e\),
  require \(|w-Le|\le b/8\).

This law makes no assertion that any visible frequency has to be
low. Under \(2\pi\le Lc,\ LU\le b/4\), the first case gives
\(w+|k|\le2r+b/4\le b\) and the second gives \(w\ge\pi\).
Now (1) would force \(|v|\le(3/4)^n+2^{1-n}\) on an unbounded set.
This contradicts \(v\ne0\). With \(L=2\pi/c\) and \(U=bc/(8\pi)\)
one obtains
\[
       E>0\quad\Longrightarrow\quad E\ge c/(2^{25}\pi) .            \tag{2}
\]
The theorem [gap_from_sign](../lean/heat/ChargeGap.lean) assumes
a positive excitation in the energy set. It uses no
\(\mathrm{StressCharge.Axis}\) or assumption (3) of the sign note.
It does assume the above law, matching and hits.
Neither the law nor its joint realization with matching has been
established in Lean for Yang–Mills.

## 3. How a tempered commutator gives the finite sums

**Hand proof, unchecked.** Here are sufficient hypotheses in
\(3+1\) dimensions. Let \(D\) be the centered energy density.
For each positive spectral point below \(U\), require a compact word
\(X\) and vector \(\psi\) below \(U\) such that
\(v=\langle\psi,H X\Omega\rangle\ne0\). Suppose the distribution
\[
 B(t,\mathbf x)=\langle\psi,[D(t,\mathbf x),X]\Omega\rangle
\]
is tempered, supported in \(|\mathbf x|\le |t|+R\), and has
spatial integral \(v\), constant as a time distribution. The integral
uses a cutoff equal to one on the causal support over each compact
time test. Assume the two Fourier support inclusions below, in the
convention of waves with positive \(i\) in the exponential.

1. In the order \(DX\), the support consists of differences \(p-q\)
   of momenta in the forward cone, with \(p^0\le U\).
2. In the order \(XD\), the time frequencies are in the support
   of the energy density vacuum measure of §2.

The compact translation law and the spectral calculation at
[(1), (11) and (12)](../ym4d-fresh-attack-astra63/build.md#L99)
motivate these inputs. For instance, if the spectral projection
\(Q\) onto \((0,U)\) is nonzero and compact words on the vacuum
are total, take \(\psi=QX\Omega\ne0\). Then \(v\) is the integral
of \(E\) on that interval with weight \(d\|P(E)X\Omega\|^2\).
The assumptions concern the full word domain. An unbounded smeared
field cannot be applied to an arbitrary spectral vector without
a domain argument. I take the stated distributional inputs directly.

Rescale to \(L^3 B(Lt,L\mathbf x)\). The charge is unchanged and
frequencies scale by \(L\). Convolve with a smooth compact spacetime
test of integral one. The result \(F\) is smooth with polynomial
growth of each derivative. In fact each translated derivative test
is bounded in any fixed Schwartz seminorm by a polynomial in the
translation. The support still satisfies a cone with a fixed
enlargement. Its spatial integral is still \(v\), since a cutoff
can cover every translated test in the convolution. Multiplying
the Fourier distribution by the transform of the test preserves
the frequency restrictions.

Put \(\chi_n(\mathbf x)=\chi(\mathbf x/(nT))\) for \(n>0\),
with a smooth cutoff between zero and one, one through radius
\(3/2\) and zero beyond radius 2. For sufficiently large \(n\)
and \(|t|\le nT\) the integral
\[
      \int \chi_n(\mathbf x)F(t,\mathbf x+jh\mathbf e_1)\,d^3x
\]
is \(v\) when \(j=0\) and zero for \(n\le j\le2n\).
Indeed the cone radius is at most \(3nT/2\) there. The shifted
support of the test has nearest radius at least \(2nT\).

To control the spectral mass without assuming a measure for the
commutator, choose a Schwartz function \(\phi\) with Fourier
support in the unit ball, value 1 at zero and all derivatives of
orders \(1,\ldots,m-1\) zero there. One construction starts with a
smooth bump of total Fourier mass one in the unit ball. Take a
linear combination of its inverse transforms at \(m\) distinct
positive dilations at most one. Choose the coefficients to reproduce
evaluation at zero on polynomials of degree below \(m\), by Lagrange
interpolation. Use inverse Fourier normalization throughout.

For \(0<\eta<1\), replace \(F(z)\) by \(G(z)=F(z)\phi(\eta z)\).
It is Schwartz. Its Fourier transform has support in the old
support plus the closed ball of radius \(\eta\) by convolution.
Its absolute integral is at most \(C_m\eta^{-D}\) with \(D\)
independent of \(m\). Indeed let \(P\) bound the polynomial degrees
of all derivatives of \(F\) through order six. Those of \(G\)
have absolute integral at most \(C_m\eta^{-4-P}\) by the product
rule and the change of variables \(z'=\eta z\). Apply
\((1-\Delta)^3\) before transformation, and integrate
\((1+|\xi|^2)^{-3}\) in four dimensions. Thus \(D=4+P\) works.

Choose \(\eta=\exp(-\delta n)\), with \(0<\delta D<\log(3/2)\).
On the position region used, \(|z|\le 12nT\), Taylor's estimate
bounds the change of each spatial integral by
\(C'_m(1+n)^{3+P+m}\exp(-m\delta n)\).
Choose \(m\) after \(\delta\) so that \(m\delta>\log(16C)\).
For large \(n\) this error is at most \((16C)^{-n}/2\).
At the same time \(\eta\le b/8\). In particular the frequency
support still meets the two alternatives of §2 with their allowed
errors. Only the first spatial component of the momentum is used.

Fourier inversion gives the new readings as integrals of waves
with a complex density, the product of the Fourier transform of
\(G\) and the spatial transform of the cutoff with opposite sign.
Its absolute integral is at most
\(C''_m n^3 e^{\delta D n}\le(3/2)^n\) for large \(n\).
This cost does not depend on \(j\). Truncate to a compact frequency
box losing less than \((16C)^{-n}/4\) in absolute integral.
Subdivide the box until the oscillation of the wave on each piece
is below \((16C)^{-n}/(4(3/2)^n)\) uniformly on the compact
time interval and the required shifts. For each piece of positive
absolute mass use one point of the support in it and take the
integral of the density on the piece as coefficient. The sum of
absolute coefficients cannot increase. The total error, including
the replacement of \(F\), is at most \((16C)^{-n}\).
This proves the finite approximation claim under the stated inputs.

## 4. Scope

Equation (1) is an estimate for finite sums. Equation (2) is a
conditional bound for an energy set. Both use Lean 4.33.1 with
Mathlib, propext, Classical.choice and Quot.sound. Section 3
uses ordinary Fourier theory of tempered distributions outside
the kernel. The phase, vacuum energy density, Ward identity, cone
and spectral identifications, the matching of the two plaquette
marks and their signs still need a joint physical realization.
In particular (2) gives no value of \(c\) for any Wilson family.
The original comparison under its own hypotheses is quantitatively
stronger. No improvement of a coupling endpoint is claimed.
