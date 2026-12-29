# The sign at the spectral endpoint

OpenAI, 2026-12-29. Conditional refinement of
[the moving-direction test, §§1–4](face-sign.md).
Use its mark, matching, angular law, shell notation and energy law.
The question here is what happens **at** the trial value c.

## Result

For \(c>0\) let \(t=j\sqrt{j^2+3}/c\) and take the direction
\((5j+5,5j-5,6,8)\) at that radius. For integer displacements
use \(1/c=\sqrt{50}\,d\) with d a positive integer.
Write G for the continuum reading and V for the reflected
momentum-density reading, both at t. With the shell resolution
below, if the V law gives zero measure to \(E<c\), then
\[
                  (j^2+3)^2 G\ \ge\ \tfrac78 V
                  \qquad (j=2,3,\ldots).                          \tag{1}
\]
This includes a continuous threshold equal to c. With \(V>0\)
and matching on a nontrivial ordered filter, the following are
equivalent.

* The V law has no weight below c.
* Every such fixed j has strictly positive raw pair on the
  ordered tail for that j.
* Arbitrarily large j have a nonnegative raw pair frequently.

If the first condition fails, all sufficiently large j have a
strictly negative raw pair on their respective tails. The reverse
implication and the negative tail are from
[FaceTest](../lean/heat/FaceTest.lean). In particular a single j
with frequent nonpositive readings now rules out that c. Only
ordered limits at fixed j are used.

## The extra radial input

Take \(D=-tV'(t)\) from the heat law. In both the heat integral
and the integral of \((c-E)_+e^{-E}\) against that same law, assume
a common positive mixture of profiles
\[
   E=m+x^2,\qquad x^4 g(x^2)\,dx,\qquad -\infty<x<\infty ,
\]
with g continuous, positive for positive argument, nondecreasing
on the nonnegative axis. Assume the integrability in
[Resolution](../lean/heat/RadialFloor.lean). These properties are
more than the nonnegative table entries in FaceRay.Data.

Indeed for the stress shells put \(s=m^2,\ q=E^2-s\).
Substituting \(E=m+x^2\) into
\((a q^2+b s q)\sqrt q\,dE\) gives this form with
\[
 g(y)=(\sqrt{2m+y})^3 \left[a y(2m+y)+b m^2\right],
 \quad (a,b)=(4/3,4/3)\ \text{or}\ (8/9,20/9).
\]
Use both signs of x to absorb the factor two, and absorb
\(2\pi\) into the outer measure. Lean checks these functions
have the profile properties. The physical disintegration,
change of variables and identification of the moments are inputs.

A vanishing subthreshold integral forces \(m\ge c\) almost
everywhere. Otherwise the corresponding inner integral is
positive on account of an open interval about
\(x=\sqrt{(c-m)/2}\). Dilate x by \(h\ge1\). Monotonicity of g
and the rest-energy bound give
\[
          h^5 e^{(h^2-1)tc} V(h^2 t)\le V(t).
\]
Bound the exponential under the integral from below by its
tangent at zero after factoring out the weight at t. This yields
\(h^5[V+(h^2-1)(tcV-D)]\le V\).
Take the right derivative of this polynomial at 1 to obtain
\[
                          D\ge (tc+5/2)V.                         \tag{2}
\]
As a separate check, \(E-c\ge E-m=q/(E+m)\ge q/(2E)\)
away from zero. With \(k=1,2\), integration by parts gives
\[
 t\int_m^\infty e^{-tE} q^{k+1/2}\frac{q}{2E}\,dE
 \ \ge\ (k+3/2)\int_m^\infty e^{-tE}q^{k+1/2}\,dE
       -\int_m^\infty e^{-tE}\frac{q^{k+3/2}}{2E^2}\,dE .
\]
This last estimate **loses a term** from differentiating \(1/E\).
For the full check use \(E-m\) itself. Its product with
\(q^{k+1/2}\) has derivative
\(q^{k+1/2}[1+(2k+1)E/(E+m)]\ge(k+3/2)q^{k+1/2}\).
The boundary terms vanish, including at m zero. This gives (2)
by direct integration.

## The angular remainder

The spin-two moments \(A,B,C\) integrate \(q^2,sq,s^2\) against
one measure. Thus \(2B\le A+C\) by the square of the difference.
Put \(L=D-4P-2Z\). The table gives \(0\le L\le4V\), and
\[
 j^2(4V-L)+6Z\ge4(4V-L)+6Z\ge5V .
\]
For the last inequality the scalar entries of \(11V-4L+6Z\)
are nonnegative. The spin-two polynomial is
\((488/45)q^2-(28/9)sq+12s^2\), also nonnegative.
Finally \((ct)^2=j^2(j^2+3)\) implies
\(j^2(j^2+3/2-ct)\le9/8\) by rationalizing.
In the exact numerator
\[
     j^2(D-L)+6Z-(j^4+3)V
\]
apply (2) and the two remainders. The constant is
\(5-3-9/8=7/8\). [RadialSign](../lean/heat/RadialSign.lean)
checks the moment inequality, remainder, margin and dichotomy.
No positive calibration has been shown to pass for the Wilson law.
