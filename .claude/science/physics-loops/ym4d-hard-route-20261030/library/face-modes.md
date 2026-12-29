# What reaches the other box?

OpenAI, 2026-12-29, research after bb1a9d098. The goal is the
[sign at the moving displacement](face-sign.md#1-one-mark-and-two-tests).
The finite calculations below are unreviewed. The sign at that
displacement is open.

## 1. An exact reading at every list length

Here use fundamental SU(2), the experiment of
[Haar lists](haar-lists.md) and the mark
\(M=P_{02}+P_{03}-P_{12}-P_{13}\). Each P averages the
plaquette deficit over its four incident squares. The constant
terms cancel. Thus M is a signed sum of 16 normalized fundamental
traces with coefficients of magnitude 1/4.

On each marked face there is one link in each of four categories.
Take its coordinate direction in \(\{0,1\}\) or \(\{2,3\}\)
and whether it meets the central site. This assigns a consistent
category to shared links. For \(i\in\{1,\dots,N\}^4\), let \(T_i\)
be M computed with the indicated slot per category. Put
\[
                          A=\sum_i T_i .
\]
This sum is symmetric in the slots on **each link separately**,
since after distributing over faces each face selects every
slot combination once. In particular relabel the true slots to 1.
Given X any choice except the all-first one has mean zero. Pick a
category with nonfirst choice and change the center sign of every
entry at that slot in the category. The independent Haar law stays
unchanged, and every face changes sign. Thus \(\mathbf E[A|X]=M(X)\).
On disjoint marks, at any lattice separation with disjoint link
supports,
\[
                  \mathbf E[A_0 A_y]=\mathbf E[M(0) M(y)] .        \tag{1}
\]
This uses no hypotheses on the law of X. Dividing each A by
\(N^4\) gives a bounded product with the same sign. Under the
reference law Q with **all** slots independent Haar, both sides
of the corresponding identity are zero for disjoint marks.

The scaling costs something. Under Q distinct choices are
orthogonal by the same flip on a slot used by just one choice.
Each \(T_i\) has second moment 1/4. Distinct faces have a fresh
Haar link and hence zero cross term. One normalized trace has
second moment 1/4 by uniformity of a unit quaternion. Therefore
\(\mathbf E_Q A^2=N^4/4\). For a slot-symmetric square-integrable
rule R unbiased at each input, fix i and draw the true links
from product Haar in those slots. This gives Q and
\(\mathbf E_Q R T_i=1/4\). Hence
\[
            \mathbf E_Q R^2=N^4/4+\mathbf E_Q (R-A)^2 .             \tag{2}
\]
Symmetrizing a general unbiased rule preserves unbiasedness
under uniform hidden positions and cannot increase reference cost.

Even given arbitrary true X the choices are orthogonal in the
conditional second moment, by flipping a nonfirst slot used
by just one choice. Every choice using at least one nonfirst
**opposite** slot gives second moment 1/4, since that face edge
is unique among the marked faces. There are \(N^4-N^2\) such
choices. In particular \(\operatorname{Var}(A|X)\ge(N^4-N^2)/4\).
Here one can fix the true slots at 1 throughout because A is
slot-symmetric. The bounded decoder of the earlier note uses
a different guarantee, an error bound averaged over the Wilson
measure.

This calculation locates the unknown sign in a specific coefficient
of the joint likelihood \(Z=dP_{\rm lists}/dQ\) on the two patches.
It is the sign of \(\mathbf E_Q[(Z-1)A_0 A_y]\). Even for N far
above the scale for recovering a single hidden position, the
coefficient before dividing by \(N^8\) is unchanged. The
orthogonality at the reference law determines its cost and gives
no sign for this coefficient.

## 2. Strict finite-volume signal

Use a compact connected Lie group of positive dimension and
a faithful unitary representation V of degree b. Work at
\(\beta>0\) with Wilson deficit \(d=1-\Re\operatorname{tr}/b\)
on the periodic four-cube of side \(n\ge4\). Use the same mark
with this deficit. Put time along 0 and let \(M_a\) be the sum
of the marks on a slice with real spatial coefficients \(a_x\).
For \(2\le t\le n-2\) the claim is
\[
  \mathbf E[M_a(0)M_a(t)]>0
    \quad\Longleftrightarrow\quad
  a_x+a_{x+e_i}\ne0\quad\text{for some }x,\ i\in\{2,3\}.           \tag{3}
\]
If the right side fails, \(M_a\) vanishes identically. In
particular the spatial Fourier transform of the two-point
function at time t is strictly positive except at modes with
\(p_2=p_3=\pi\) modulo \(2\pi\), where it vanishes. For odd
n there is no exceptional mode.

**Hand proof.** Compare the transfer construction of
[Lüscher](https://doi.org/10.1007/BF01614090) and the
[marked slab norm](../ym4d-fresh-attack-astra63/build.md#L7721).
Here are details of the nonvanishing argument.

On gauge-invariant spatial functions in product Haar \(L^2\)
let W multiply by the spatial Wilson weight on a slice.
Let C be the tensor product of the electric convolutions with
kernel \(e^{-\beta d(U U'^{-1})}\). Integrating the intervening
temporal links gives the projection to gauge invariants on one
side, since those links effect one vertex gauge change. The
electric convolution commutes with common gauge changes,
by centrality. This holds also with an electric face deficit
multiplying one kernel. Consequently the projection can be
omitted on this space. The ordinary transfer is
\(T=W^{1/2} C W^{1/2}\).

For an irreducible representation \(\lambda\) the convolution
scalar \(c_\lambda\) has the expansion
\[
  c_\lambda=e^{-\beta}
    \sum_{j\ge0}\frac{\beta^j}{j!}\,
    \frac{\operatorname{mult}(\lambda,(V\oplus\bar V)^{\otimes j})}
         {(2b)^j\dim\lambda}.
\]
Indeed expand the exponential in powers of the normalized real
trace and use character orthogonality. The coefficients besides
the factorial and power are bounded by one, so differentiation
is legitimate. The matrix coefficients of these powers form,
under linear span, a self-conjugate unital algebra separating
points. Stone–Weierstrass and orthogonality show every
irreducible occurs. Infinitely many are needed since G is
infinite and the coefficients are dense. Only finitely many
occur through any fixed order. Thus \(c_\lambda>0\), and the
first orders \(k_\lambda\) are unbounded. Peter–Weyl and
tensor products give positive injective C. W has bounded
positive inverse at the fixed parameters. T is positive and
injective and every nonnegative power has dense range.

Inserting the deficit on a specified electric link replaces its
scalar by \(-c'_\lambda\). Write
\[
 \nu_\lambda=-c'_\lambda/c_\lambda=1-\bar j_\lambda/\beta,
                      \qquad \bar j_\lambda\ge k_\lambda ,          \tag{4}
\]
where the mean uses the summands of the positive series. Duals
give the same numbers. Denote the trivial representation's
value by \(\nu_0\).

For the two time steps adjacent to the mark, its electric part
uses, on **each** step, the weighted electric insertion E with
coefficients
\[
              b_{x,i}=(a_x+a_{x+e_i})/4,\qquad i=2,3,
\]
and zero in direction 1. This follows by adding the two endpoint
contributions to a fixed plaquette on that step. The magnetic
part D is multiplication by the spatial sum of
\(-P_{12}-P_{13}\) with coefficients a at the middle slice.
It is bounded at fixed volume. Its plaquette coefficients also
vanish if all the b's vanish, by grouping the sites in pairs
parallel to direction 2 or 3 on each relevant face. The
two-step marked kernel is
\[
      J=W^{1/2} J_* W^{1/2},\qquad
      J_*=C W D C+E W C+C W E .                                    \tag{5}
\]
All operators are real on real functions. C and E are self-adjoint
because exchanging ends preserves each electric deficit.

Suppose some b is nonzero. On the corresponding line of links
translated along direction 1, two different links have sum
\(\delta\ne0\) of their b's. Otherwise take three distinct
positions including the given one. Vanishing of all three pair
sums forces all three zero. Use these two parallel links and
two straight paths in direction 1 to form a simple rectangle.
Choose the real part of its loop character in representation
\(\lambda\) as the test vector v. It is gauge invariant and
nonzero since the value at identity is positive. The links of
the loop carry matrix coefficients of \(\lambda\) or its dual.
Other links are trivial. Hence
\[
 C v=c v,\qquad E v=c\,(s-\delta\bar j_\lambda/\beta)v,
 \qquad s=\nu_0\sum_{x,i} b_{x,i}+\delta(1-\nu_0),
\]
where \(c>0\) is the product of convolution scalars.
Only the two selected edges of this loop have possibly nonzero
electric coefficients. If \(J_*=0\), take its quadratic form
on v and divide by \(c^2\langle v,Wv\rangle>0\) to get
\[
        |2(s-\delta\bar j_\lambda/\beta)|\le\|D\|_\infty .
\]
By (4) the left side is unbounded. This proves \(J_*\ne0\)
and hence \(J\ne0\).

Cutting at both marked slabs now gives
\[
  \mathbf E[M_a(0)M_a(t)]
   =\frac{\|T^{(n-t-2)/2} J T^{(t-2)/2}\|_{\rm HS}^2}
          {\operatorname{Tr} T^n}.
\]
The kernel J is self-adjoint and Hilbert–Schmidt by the bounded
kernels on probability spaces. The displayed product is nonzero
by injectivity on the left and dense range on the right. This
proves (3), including the two endpoint separations where one
power is the identity. The spatial covariance matrix is real
symmetric by spatial inversion and translation, so the same
kernel classification holds on its complexification by taking
real and imaginary parts. Applying it to the characters of
spatial translations proves the Fourier statement.

**Use on the moving ray.** At a single site the axial covariance
is strictly positive. Dividing the Fourier weights by their sum
therefore defines probabilities \(\pi_t(p)\) on the indicated
momenta at every fixed cutoff. At spatial displacement z the
sign is that of
\[
                    \sum_p \pi_t(p)\cos(p\cdot z).                \tag{6}
\]
This gives a strictly supported version of the
[wall comparison](face-link.md#L388). It supplies no uniform
lower bound for a Fourier weight. In particular c in the
loop proof can be very small. On the placement in the sign test
with \(j\ge2\) and period sufficiently large, the spatial
component along direction 1 is nonzero and smaller than half
the period. Some character of that cyclic coordinate gives
negative cosine and the trivial character gives one. Both
are among the strict modes. Knowing the support in (6)
does not decide their relative contribution.

## 3. A check on what one-box data determine

Take two congruent translated boxes with enough space that no
face touches both. Use a box around one mark containing its
support strictly inside and small enough to leave a translate
of the mark outside at pure temporal separation between 2 and
\(n-2\). Let \(\nu\) be the actual single-box marginal and
let H be the prediction of its central mark M from its boundary
links, those also meeting action faces outside the box.
This is defined by integrating the interior links with their
conditional Wilson weight. Given the boundary, these links are
independent of the exterior because every action face involving
one of them is internal.

We have \(|H|\le4\), \(\mathbf E_\nu H=\mathbf E_\nu M=0\)
by iterated expectation and exchange of axes in the original
law, and
\[
                \mathbf E_\nu MH=\mathbf E_\nu H^2>0.
\]
Indeed zero second moment would force zero covariance with
the exterior mark on the time axis, contradicting (3).

For the actual two-box marginal the product in question is
\(\mathbf E[H_0 H_y]\) by conditional independence. Equivalently
its sign is nonnegative exactly when
\[
                   \mathbf E[(H_0-H_y)^2]\le2\mathbf E_\nu H^2.     \tag{7}
\]
Both factors may have arbitrarily small norm as the parameters
change. There is no raw coincident-mark variance in this test.

As a check, form the auxiliary couplings
\[
             (1+s H(X)H(Y))\,d\nu(X)d\nu(Y),\qquad |s|<1/16 .
\]
They have positive density, exactly the two given marginals
and the same conditional interior laws since the tilt is a
function of the boundaries. Under these couplings
\[
                     \mathbf E[M(X)M(Y)]
                         =s(\mathbf E_\nu H^2)^2.
\]
Thus both signs are possible with those particular local
data fixed. The example concerns the two boxes in isolation.
Neither coupling is claimed to be the ordinary periodic
joint law. The Wilson weight in the region between them is
precisely what still needs to be used in (7).

## 4. What is formal

* [HaarRead](../lean/heat/HaarRead.lean) proves (1) given
  measure-preserving flips and (2) given orthogonality by flips,
  diagonal moments and calibration.
* [WallCharacter](../lean/heat/WallCharacter.lean) proves the
  rectangle choice, series inequality, operator nonvanishing
  and persistence under injective left and dense-range right
  factors. The final norm there is the operator norm. For the
  trace identity the hand proof uses the Hilbert–Schmidt norm.
* [WallBoundary](../lean/heat/WallBoundary.lean) proves positivity
  and the marginal calculation for the tilt, then the product
  and its two possible signs from the second moment condition.

The group, geometry, Haar law, transfer expansion, spectral
decomposition, identification of the boundary prediction and
application to the Wilson path are hand arguments. None of
these tests gives a cutoff-uniform estimate for (6) or (7).
