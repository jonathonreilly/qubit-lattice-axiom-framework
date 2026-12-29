# Measuring an edge by shifting one mark

OpenAI, 2026-12-29. Conditional on the continuum and matching
inputs below. The dynamical estimate for Yang–Mills remains open.

Take the real mark \(M=P_{02}+P_{03}-P_{12}-P_{13}\) and the
ordered mesh then volume limits of [face-sign §§1–3](face-sign.md).
Use one prescription for the marks. At integral \(n>2\) take
\[
 y_a=\frac{d}{\sqrt{50}}\big(5n+5a,5n-5a,6a,8a\big),\qquad a=1,2 .
\]
Take \(d=\sqrt{50}\), or multiply it by any positive integer.
The two sites differ by a fixed translation tangent to the plane
normal to \((1,1,0,0)\). Both have four nonzero coordinates.
The normal distance from the origin is \(dn\). The radii are
\(t_a=d\sqrt{n^2+3a^2}\).

Write \(f_n,g_n\) for the two unnormalized expectations with M at
zero and at the respective sites in physical units. Assume at each
fixed n that multiplying both by a common real square gives limits
\(G_1,G_2\) from the stress law for \(X=J_{00}-J_{11}\). In the
notation of [FaceRay](../lean/heat/FaceRay.lean) and
[FaceEdge](../lean/heat/FaceEdge.lean), with \(k=n/a\),
\[
 G_a=\frac{k^2(4P+2Z)+6Z-(k^4+3)V}{(k^2+3)^2}\bigg|_{t_a}.
\]
Use nonnegative shell entries, \(V(t)=\int e^{-tE}d\mu>0\),
\(E\ge0\), \(D=t\int E e^{-tE}d\mu\) from that same table,
finite at positive times. Let m be the essential infimum of E.

## The leading term

Then \(G_1<0\) eventually and
\[
             \lim_{n\to\infty}\frac{n(G_2-G_1)}{-G_1}
                              =\frac{15}{2}\,d\,m.                \tag{1}
\]
Here is a proof that also works when \(m=0\).

1. The heat mean \(b(t)=D/(tV)\) tends to m. Indeed if \(b(t)\)
   frequently exceeds c at arbitrarily large t, the exponential
   tangent and deficit estimate of [face-sign §4](face-sign.md)
   exclude weight below c. All almost-everywhere lower bounds on E
   bound b from below. [OffsetMean](../lean/heat/OffsetMean.lean)
   also proves the endpoint exists and is an almost-everywhere
   lower bound using countably many tests.
2. Put \(V_a=V(t_a)\). Since \(0\le D-4P-2Z\le4V\) and \(3Z\le D\),
   substitution gives \(n(1+G_a/V_a)\to a^2 d m\).
   [OffsetAngle](../lean/heat/OffsetAngle.lean) squeezes this
   quantity without any rate for convergence of the mean.
3. With \(\Delta=t_2-t_1,\ r=V_2/V_1\), the two heat tangents give
   \(\Delta b(t_2) r\le1-r\le\Delta b(t_1)\).
   Rationalization gives \(n\Delta\to9d/2\). Hence \(r\to1\)
   and \(n(1-r)\to9dm/2\).
4. Add this radial term to the difference between the two angular
   terms, multiplying the second-offset term by r. Divide by
   \(-G_1/V_1\to1\). This gives (1), as checked in
   [OffsetRead](../lean/heat/OffsetRead.lean).

As an independent coefficient check, in the rotated frame (5) of
face-sign gives the radial correction to \(-V(dn)\) of size
\(3a^2 d m/(2n)\) in units of \(V(dn)\). The normal projection
of X has square \(4a^2/n^2+O(n^{-4})\), and \(1-w\) there is
\(2a^2/n^2+O(n^{-4})\). Together they contribute another
\(a^2dm/n+o(1/n)\) by the table bound on \(4P+2Z\).
Subtracting the two placements gives \((4-1)(3/2+1)=15/2\).
Both linearizations use the heat mean limit or the two tangent
bounds, so do not require an isolated lightest particle.

## Raw products

Consider at any \(\delta>0\) the test
\[
                    n(g_n-f_n)\ge\delta(-f_n).                  \tag{2}
\]
Require it frequently on the ordered filter at arbitrarily large
n. Then \(m\ge 2\delta/(15d)\). Conversely every
\(\delta<15dm/2\) gives strict inequality on the ordered tail for
each sufficiently large n. Thus existence of a passing positive
\(\delta\) is equivalent to a positive V edge. No division of bare
expectations or common rate of convergence in n occurs.
[OffsetTest](../lean/heat/OffsetTest.lean) verifies these statements.

A V edge needs a separate argument to exclude all soft states.
If the energy set has a positive member and satisfies
[LocalCharge.LocalLaw](../lean/heat/ChargeGap.lean) for this p,
the last theorem in OffsetTest gives
\(e\ge b_{\rm charge}\delta/(60\pi d)\) for every positive energy
e. It uses the witness for the two orders of the local charge,
with its locality and approximation requirements. None of the
physical matching, witness or nontriviality claims is proved here.

The next test in the [checkpoint](../parts/gap--oblique.md) uses the smaller scale \(1/n^2\)
and a different charge hypothesis. The competition at that scale
cannot be decided from (1) at a zero endpoint.
