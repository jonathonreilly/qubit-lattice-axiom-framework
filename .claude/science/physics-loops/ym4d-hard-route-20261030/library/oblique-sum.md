# A signed sum of nearby plaquette correlations

OpenAI, 2026-12-29. Conditional on the matched stress law and charge
hypotheses. **The lower bound for the Wilson measure is open.**

## What to test

Use the [two fixed offsets](oblique-offset.md) with \(d=\sqrt{50}\).
Thus \(f_n\) and \(g_n\) use the same four-plaquette contrast M
at zero and at \((5n+5a,5n-5a,6a,8a)\) for \(a=1,2\).
Use the same cutoff and volume in each finite sum. Put
\[
 c=540/7,\qquad
 S_L=\sum_{n=7}^L(n+16)^7\{n^2(g_n-f_n)+c f_n\}.                \tag{1}
\]
A sufficient condition is that there exist a fixed \(k>2\)
and a real C such that \(S_L+C f_k\ge0\) frequently in the
ordered limits at arbitrarily large L. Negative individual
terms and cancellations across n are allowed.

Use common square normalization over all fixed displacements.
Let \(T_L\) be (1) with the limiting stress pairs \(G_1,G_2\).
Assume the shell and heat inputs of the offset note and the
two additional heat rows below. At this stage V can be zero.
At each fixed L the normalized linear combination converges.
Thus the condition implies \(T_L\) is bounded below along a
subsequence. No uniform rate, contact insertion, or derivative
with respect to mesh is required. Under these hypotheses

* \(\sum_{n=7}^\infty(n+16)^7 H(t_1(n))<\infty\), where H is
  the momentum curl in the [shell table](face-sign.md#3-rotation-and-radial-algebra).
* With [StressCharge](../lean/heat/StressCharge.lean) inputs
  and \(H(t)=t^2Q(t)\), the **full** energy set has a gap.
  Section 3 gives a quantitative test for one finite L and an
  alternative allowing some divergence of the negative sums.
* With the averaged inputs of §3 there is a gap in almost every
  component, possibly with no uniform lower bound.

The charge assumptions include implementation, comparison and
rotation estimates and detection of all soft energies by the
compressed fields. Neither they nor matching have been derived
here for the requested Yang–Mills theory.

## 2. Proof on the exact integer grid

Put \(\mathcal D=-t\partial_t\) and \(D=\mathcal D V\). Lowercase
\(a,b,c_0\) and uppercase \(A,B,C_2\) in the table denote the
heat integrals of \(q^2,sq,s^2\) in the scalar and spin-two
columns respectively. The offset a in the geometry is separate.
Use two further positive heat rows
\[
 F=4P+2Z+6V,\qquad
 W=\frac{66}{7}a+10 b+\frac{44}{7}A+\frac{410}{21} B .
\]
Assume F decreasing and the lower tangent bound
\(W(x)\ge W(y)+(1-x/y)\mathcal DW(y)\) for \(0<x\le y\),
with \(\mathcal DW\) given by replacing \(a,b\) with
\(6a+5b,4b+3c_0\) and likewise in the tensor column.
[OffsetCost.channels](../lean/heat/OffsetCost.lean) proves the
needed inequalities from positive heat representations and this
first-moment identity. See [angular persistence §6.2](astra63-angular-persistence.md#62-the-one-sign-boundary-including-equality)
for a related continuous primitive with a different angular
observable. Here the exact coefficient identity is
\[
              \tfrac92D+3F-cV=(\mathcal D-8)W-\tfrac{12}{7}H.
                                                                    \tag{2}
\]
The curl coefficient includes the \(s^2\) term.

Write \(x=t_1(n), y=t_2(n)\), and \(k=n/a\) at offset a.
By the exact angular expression, at that radius
\[
  (k^2+3)^2(G_a+V)=k^2 F+6Z+6V,\qquad
  F-6F/k^2\le k^2(G_a+V)\le F .
\]
Use \(0\le6Z+6V\le3F\). The contribution from \(V(x)-V(y)\)
after multiplying by \(n^2\) is at most \(9D(x)/2\) by the
tangent at x and \(n^2(y-x)\le9x/2\). Therefore, writing
\(s_n=n^2(G_2-G_1)+cG_1\), the right side of (2) at x is an
upper bound for \(s_n\) up to \((6+c)F(x)/n^2\).
The table gives \((6+c)F\le24\mathcal DW\).

Put \(w_n=(n+16)^7,\ L_n=(n+16)^8,\ x_n=t_1(n)\).
For \(n\ge7\) use
\[
 \begin{split}
  x_n &\le (n+1)(x_n-x_{n-1}),\\
  L_n-L_{n-1} &\le8w_n,\qquad
  w_n(1+24/n^2)(n+1)\le L_{n-1}.
 \end{split}
\]
The first follows by differencing squared radii. For the last
use \((1+24/n^2)(n+1)\le n+8\) and the preceding bound.
Applying the tangent of W at \(x_n\) now gives
\[
 w_n(s_n+\tfrac{12}{7}H(x_n))
   \le L_{n-1} W(x_{n-1})-L_n W(x_n).                             \tag{3}
\]
Thus the weighted nonnegative curl sums are bounded if \(T_L\)
is bounded below on any unbounded subsequence.
[OffsetCost](../lean/heat/OffsetCost.lean) and
[OffsetSum](../lean/heat/OffsetSum.lean) check these steps.
There is no asymptotic quadrature remainder to sum.

## 3. Charge and finite constants

Take \(R_i=2^i,\ r_i=R_i^8 H(R_i)\).
For \(R_i\le n<2R_i\), \(R_i\le x_n\le16 R_i\).
Since Q is nonnegative decreasing, this gives
\[
                 r_{i+4}\le16^{10}
                     \sum_{n=R_i}^{2R_i-1} w_n H(x_n).           \tag{4}
\]
Consequently \(r_i\to0\) under the summability conclusion.
[OffsetCurl](../lean/heat/OffsetCurl.lean) applies the small-list
theorem with a fraction \(1/2\) and charge exponent at least 20.
[OffsetRaw](../lean/heat/OffsetRaw.lean) passes through the bare
sum. For the mixture use the averaged Q, the identification of
\(r_i\) with mean dyadic readings, measurable integrable readings,
and charge inputs with exponent at least 40 almost everywhere.

Here is a separate single-phase estimate which works for charge
exponent at least **6**. In [OffsetFinite](../lean/heat/OffsetFinite.lean)
write \(U_i\) for StressCharge.W, \(\delta>0\) for its floorW and
\[
 I=\sum_{j=1}^6 w_j H(x_j)+\tfrac7{12}L_6 W(x_6),\quad
 B_*=U_4+1024\cdot16^{10} I,\quad
 K=1024\cdot16^{10}\cdot\tfrac7{12}.
\]
If there is a positive energy below \(1/(4R_{N+4})\) then
\(U_i>\delta\) through \(i=N+4\). The defining maximum gives
\(U_{i+1}\le U_i/4+1024 r_i\). Summing from 4 through \(N+3\)
and using (3) and (4) gives for \(N\ge3\)
\[
                  K T_{2^N}+\tfrac34 N\delta\le B_* .             \tag{5}
\]
A strict reverse inequality at **one** N thus certifies the
stated lower energy bound. This is a test on physical readings
with the indicated constants. More qualitatively, if for every
\(\epsilon>0\) there are arbitrarily large N with
\(T_{2^N}\ge-\epsilon N\), the full gap follows. An arbitrarily
small positive multiple of log distance in the allowed loss
suffices. The qualifying N may depend on that multiple.

## 4. A lower bound and controls

[OffsetBase](../lean/heat/OffsetBase.lean) and
[OffsetControl](../lean/heat/OffsetControl.lean) prove without
a charge or positive edge, assuming \(V>0\), the positive heat
representation for F, and the indicated spin-two moments,
\[
                  n^2(g_n-f_n)>60(-f_n)
\]
on the ordered tail at each sufficiently large n. Here matching
at each pair with its own square is sufficient. For any positive
heat A with finite first moments, two exponential tangents at
1 and x give \(-A'(x)/A(x)\le-A'(1)/A(1)\) for \(x>1\).
Since \(y-x\to0\), another tangent gives
\(A(x)\le(1001/1000)A(y)\) eventually for \(A=F,V\).
For \(n\ge1000\), \(n^2(y-x)\ge(4499/1000)y\).
Now bound the radial change from below at y and apply the
angular bounds of §2 in the other direction. The lower estimate
for \(n^2(G_2-G_1)\) becomes
\[
               4.499 D(y)+2.998 F(y)\ge60.1 V(y).
\]
Use \(36B\le4A+81C_2\) by the integral of \((2q-9s)^2\).
The constants printed as decimals here are exact rationals.
This gives the strict statement since \(-G_1\le V(x)\).

Check the number required in (1) independently on homogeneous
readings \(V(t)\propto t^{-8}, P=pV, Z=zV\). Direct substitution
gives the normalized pair in units \(V(dn)\), with \(h=1/n^2\),
\[
 \frac{-1+(4p+2z)a^2h+(6z-3)a^4h^2}{(1+3a^2h)^6}.
\]
Thus \(n^2(G_2-G_1)/(-G_1)\to3(4p+2z+18)\). In either
homogeneous column with \(d\rho=ds\), integrating over s from
zero to \(E^2\) gives the ratios \(15:6:8\) for the three
moments. This gives \((p,z)=(13/7,1/7)\) in the scalar column
and \((1,1)\) in spin two. For a tensor share r of V the limit is
\(540/7-36r/7\), including 72 for the Maxwell control.
Lean verifies the rational form, derivative and mixture limit.
Any smaller test coefficient would admit a small positive
tensor share with a strictly positive leading signed term and
a nonzero constant \(t^8H(t)\). This is a check of sharpness
for the shell calculation. These controls have no asserted
Wilson realization or charge implementation.

The proved 60 leaves a real shortfall in (1). Obtaining enough
transverse change from the dynamics is still necessary.
