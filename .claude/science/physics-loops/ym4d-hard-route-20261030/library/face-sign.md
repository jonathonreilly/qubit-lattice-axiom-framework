# Measuring a spectral edge with the sign of a plaquette pair

OpenAI Codex, 2026-12-29, research from 4ab51555e.
**Conditional.** The new results locate an infrared question on
the ordinary action. The required Wilson signs remain open.

## 1. One mark and two tests

Number the axes 0 through 3. For each plane let \(P_{ab}(x)\) be the
average of \(1-\Re\operatorname{tr}(U_\square)/\dim_{\rm rep}\)
over its four elementary squares at x. Use
\[
 M=P_{02}+P_{03}-P_{12}-P_{13},\qquad B(y)=\mathbf E[M(0)M(d_N y)] .
\]
Here \(d_N\) is the integer inverse mesh. Exchange of axes 0 and 1
makes the mean zero. Use the same Wilson family and prescription
for both marks and throughout each test. A **hit** at a fixed
integer displacement y means \(B(y)\ge0\) at arbitrarily late
periods on arbitrarily fine meshes at each of those periods.
Equivalently use frequent occurrence on the ordered filter of
[the wall note §5](wall-step.md). The periods and meshes witnessing
different hits can differ. No demand for a fixed accuracy as
\(|y|\) grows occurs here.

* **Moving direction.** For a positive integer d use
  \[
    y_j=dj(5j+5,5j-5,6,8),\qquad j\ge2,\quad c=1/(\sqrt{50}\,d).     \tag{1}
  \]
  Hits for arbitrarily large j imply absence of spectral weight
  below c for the reflected momentum-density pair V. An edge
  strictly above c and nonzero V imply strictly positive B on
  the whole ordered tail at each sufficiently large j. If V has
  weight strictly below c, the corresponding signs are eventually
  strictly negative. Equality at the edge is left undecided.
  In particular **there is a d with arbitrarily late hits if and
  only if V has a positive edge**, when V is nonzero. Under the
  separate threshold comparison of §2 the full gap is at least
  \(1/(2\sqrt{50}\,d)\) for any passing d.
* **Fixed direction.** Use \(y_j=2^{j+1}(7,5,1,1)\), starting at
  \(j=0\). At least half hits among \(j<n\) for arbitrarily large
  n suffice for a gap with the charge hypotheses of §5. On a
  mixture this gives a gap almost everywhere with those inputs.
  The frequency and the geometric growth in this test are
  distinct from (1).

Both tests use the sign alone, including at finite cutoff. Neither
needs a normalization fitted from data, a derivative, a ratio
between radii, or a trace label. A sign of a very small expectation
can still be difficult to certify.

## 2. Hypotheses and scope

Use the real traceless diagonal lift and separated product
matching of [CXVII (798)–(799)](../ym4d-method-transfer-astra63/transfer.md#L14799)
and the exact grid convergence in [(779)](../ym4d-method-transfer-astra63/transfer.md#L14473).
For this note precisely the following form suffices. For each
fixed displacement used, with \(t=|y|,\ n=y/t\),
\[
       \kappa_{N,p}^2 B(y) \longrightarrow
       G(t,n)=\langle X(0)X(tn)\rangle,\qquad X=J_{00}-J_{11} .    \tag{2}
\]
The expectation on the right can include the phase average.
The scale is real. The plane coefficient in (799) is the sum of
the two corresponding entries of \((1,-1,0,0)\), giving M. All
coordinates of each listed y are nonzero. The order takes mesh
then volume at fixed y, as in (779). Even a matched pair error
tending to zero only at this fixed y suffices. If the limit is
strictly negative, eventually \(B(y)<0\) since the square is
nonnegative. A strict positive limit gives the other strict
sign. This explains the hit convention at zero.

Use orthogonal covariance, reflection signs, the conserved positive
stress spectral law and radial identities from
[2733 (32)–(33), (51)](astra63-angular-persistence.md#L239) and
[the charge note §2](heat-stress-charge.md#L49), with all
positive-time moments finite. These formulas must apply in the
**same limit** as (2). I have not proved (2) for the physical
fields in the scalar fixture or combined results about different
constructions. No equality of October and November families is
assumed. Use of the formulas for a mixture requires them for its
integrated readings.

Write \(V(t)=\int e^{-tE}\,d\mu\), with \(E\ge0\), for the reflected
pair of \(2J_{01}\). For the quantitative conversion in (1), take a
nontrivial energy set and this hypothesis for each of its positive
energies e
\[
                 b>2e\ \Longrightarrow\ \mu\{E<b\}>0 .             \tag{3}
\]
It follows in a single phase from the input
[AT.1](../ym4d-fresh-attack-b-astra63/build.md#L4123).
Indeed the curl threshold is at most twice the full gap and the
curl has no vacuum weight below the V threshold. For the latter
fact use the two spatial momentum multipliers on the two rotated
components. Under (3) a V edge c excludes \(0<e<c/2\). Conversely
a physical gap bounds the V threshold from below by spectral
inclusion, since there is no vacuum mean. The equality of those
two thresholds is unnecessary. In a mixture an edge of V excludes
weight below c in almost every component by positivity and
disintegration (use countably many rational lower intervals).
The resulting uniform almost-everywhere bound is stronger than
just having a gap in each phase. No converse from nonuniform
phase gaps is used.

## 3. Rotation and radial algebra

Let P and Z be the axial pairs of \(J_{00}-J_{11}\) and
\(J_{11}-J_{22}\), respectively, and \(D=-tV'(t)\).
Reuse \(H=t^2 Q(t)\) for the momentum curl of the charge note.
Write \(s=m^2,\ q=|\mathbf p|^2\). The entries below are integrated
with \(e^{-tE}2\pi\sqrt q\,dE\,d\rho_i(s)\) for \(E\ge\sqrt s\).
The longitudinal null contribution can be included at zero in
the scalar column. Use the row H **after** radial integration by
parts, as in that note. The row D uses
\(d(q^a)=(2a+2)q^a+(2a+1)s q^{a-1}\) on these integrals for
\(a=1,2\), by differentiating \(E q^{a+1/2}\).
\[
\begin{array}{c|cc}
 &0&2\\ \hline
 V&4(q^2+sq)/3&(8q^2+20sq)/9\\
 P&s^2+8sq/3+28q^2/15&2s^2/3+4sq/9+56q^2/45\\
 Z&4q^2/15&2s^2+4sq/3+8q^2/45\\
 H&0&5s^2+20sq/3\\
 D&8q^2+12sq+4s^2&(48q^2+120sq+60s^2)/9
\end{array}
\]
Hence \(0\le H\le D,\ D=V+4P-3Z+2H\) and
\[
             0\le D-4P-2Z\le4V,\qquad 3Z\le D .                  \tag{4}
\]
One can check the middle difference directly. Its two entries
are \(4sq/3,80sq/9\). In particular \(5Z\le V+2H\).

For \(A=\operatorname{diag}(1,-1,0,0)\) let \(x=n^\top A n\),
\(w=|An|^2\). In the frame normal to n the scalar part of the
mark is x times the axial scalar part of X. The mixed components
have squared length \(w-x^2\) before multiplying \(J_{0i}\)
by two. Their unreflected contribution has a minus sign.
The spatial block has squared norm \(2-2w+x^2\) and trace
\(-x\). Removing its trace leaves squared norm
\(2-2w+2x^2/3\). By rotations the traceless spatial covariance is
\(Z/2\) times the Frobenius product, and all three parts are
orthogonal. For X on axis the scalar covariance is thus \(P-Z/3\).
Combining these gives
\[
 \begin{split}
 G&=x^2(P-Z/3)-(w-x^2)V+(2-2w+2x^2/3)Z/2\\
  &=x^2P+(1-w)Z-(w-x^2)V .                                      \tag{5}
 \end{split}
\]
As a separate check take \(n=e_0\), \(e_2\), then
\((e_0+e_1)/\sqrt2\). Directly the mark is respectively axial,
transverse or twice an odd mixed entry in the new frame. Equation
(5) gives \(P,Z,-V\) in that order.

## 4. Locating the edge

On (1) the spectator squares \(6^2+8^2=100\) give
\(x=2j/(j^2+3),\ w=(j^2+1)/(j^2+3)\). This choice produces
exactly the leading combination in (4),
\[
   (j^2+3)^2G=j^2(4P+2Z)+6Z-(j^4+3)V .                           \tag{6}
\]
Thus the right side lies between
\(j^2(D-4V)-(j^4+3)V\) and \((j^2+2)D-(j^4+3)V\).
A hit gives \(D\ge(j^2-2)V\). If \(D>(j^2+5)V\) then
\(G>0\). These bounds leave a fixed width in units of the
dimensionless mean \(tE\), independent of both the mass and the
relative spectral strengths.

For \(t=t_j=j\sqrt{j^2+3}/c\), we have \(j^2\le ct\le j^2+2\).
If there is an edge \(m>c\) and V is positive then
\(D\ge mtV>(j^2+5)V\) once \(t>5/(m-c)\). This proves the
strict positive implication. For the other direction at any hit
with \(t>1\),
\[
 D\ge(ct-4)V,\qquad e^{(t-1)c}V(t)\le e^4 V(1).                 \tag{7}
\]
Indeed use \(e^z\ge e^a(1+z-a)\) with \(z=(t-1)E\),
\(a=(t-1)c-4\), integrated at time t. The mean term
\((t-1)D/t\) is at least \(aV(t)\), using the first inequality.
Finally
\[
 (t-1)\int(c-E)_+e^{-E}\,d\mu
      \le e^{(t-1)c}V(t)\le e^4 V(1)
\]
by the scalar exponential bound. Along unbounded hits the fixed
nonnegative integral has to vanish. This proves the asserted
edge, including exclusion of any weight arbitrarily close to c
from below. The same reasoning applies to nonnegative continuum
signs. Its contrapositive and (2) give the eventual strict
negative conclusion.

An independent check of the location uses concentration. For
nonzero V with lower support endpoint m, \(D/(tV)\to m\).
For any \(\delta>0\), restrict the denominator to energies
below \(m+\delta/2\) under the finite unit heat measure.
The numerator of the mean coming from above \(m+\delta\)
is bounded relative to this by a constant times
\(e^{-(t-1)\delta/2}\), using the finite first moment at time one.
Squeeze the remaining mean and let \(\delta\downarrow0\).
Dividing the bounds after (6) by \(j^2 t V(t)\) now gives the
common limit \(m-c\). This check uses no large-distance expansion
of a propagator or isolated mass pole.

## 5. Fixed direction

For the more general family \(n\parallel(k+1,k-1,1,1)\),
use \(x=2k/(k^2+2),\ w=(k^2+1)/(k^2+2)\). Equation (5) gives
\[
 \begin{split}
 (k^2+2)^2G
 &=4k^2P+(k^2+2)Z-(k^4-k^2+2)V\\
 &=k^2D-(k^4+2)V+(4k^2+2)Z-2k^2H .
 \end{split}
\]
The Z coefficient is positive. Apply \(5Z\le V+2H\) from (4)
to deduce \(D\ge(k^2-1)V\) whenever \(G\ge0,\ k\ge2\).
For \(k=6\) the exact formula is \(722G=72P+19Z-631V\).
Put \(R_i=2^i,\ t_i=\sqrt{76}R_i,\ V_i=V(t_i)\).
A hit at \(t_{i+1}\) gives
\[
                  V_i\ge e^{35/2}V_{i+1}\ge2^{24}V_{i+1} .
\]
This is the tangent bound as in (7), now across a doubling.
On a miss use \(V_i\ge V_{i+1}\). If \(h(n)\) counts nonnegative
continuum pairs among the first n tests then
\(2^{24h(n)}V_n\le V_0\). When \(2h(n)\ge n\), for
\(7n/8\le i\le n\) we have \(24h(i)\ge n+8i\) since
\(h(i)\ge h(n)-(n-i)\). Thus \(R_i^8 V_i\le 2^{-n}V_0\).
By the first-order tangent bound at \(16R_i\) and \(H\le D\),
\[
 R_{i+4}^8 H(R_{i+4})\le 4\cdot16^8 R_i^8 V_i .                  \tag{8}
\]
Indeed \(16-\sqrt{76}\ge4\). The last \(\lfloor n/8\rfloor\)
indices of the list of length \(n+4\) consequently have
arbitrarily small readings, a fraction at least \(1/9\) for
\(n\ge100\).

Apply [StressCharge.sparse](../lean/heat/StressCharge.lean)
with the implementing charge, comparison, short-time and energy
inputs there and exponent at least 90. On a probability mixture
apply StressCharge.mixture with the measurable integrable
readings, the identification of the mean in (8) and the phase
hypotheses almost everywhere with exponent at least 180.
Neither statement assumes that the individual signs agree across
the phases.

## 6. Checks and remaining question

* [FaceRay](../lean/heat/FaceRay.lean) takes six nonnegative
  integrated monomials, checks the radial table algebra, the
  angular substitutions and the positive measure estimates.
  [FaceGap](../lean/heat/FaceGap.lean) proves the fixed direction
  implications including transfer of signs, counts and application
  to one phase or a mixture.
* [FaceEdge](../lean/heat/FaceEdge.lean) proves (4), (6), the
  support bound through the integrated positive part, and strict
  positivity above calibration. [FaceTest](../lean/heat/FaceTest.lean)
  proves transfer in both directions, the criterion for any sequence
  of positive calibrations approaching zero, and the conditional
  lower bound for all positive energies under (3).
* Outside Lean here are the physical realization, separation and
  product matching, representation theory and radial integration
  giving the input table and energy moments, and the physical
  threshold and charge comparisons. The independent concentration
  check is on paper.

**Gap.** For at least one d one still needs the hits of (1), or
sufficiently many signs in §5, or a different dynamical argument.
At the homogeneous Maxwell stress control \(P=Z=V>0\),
(5) gives \(G/V=1-2w+2x^2\). It is negative for the fixed
direction and tends to \(-1\) on (1). In particular positivity
of the axial spectral measures cannot suffice for either test.
These are conditions on the physical Wilson law. Even a proof
of the signs would require the other properties in the same
phase for every group in [the contract](cmtev-contract-r8.md).
