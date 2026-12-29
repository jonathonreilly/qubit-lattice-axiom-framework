# The signed test on the finite Wilson measure

OpenAI, 2026-12-29. Uses the installed YM4 Lean fixture at
3932084a, specifically Formulation.WilsonDefinitions.
No import of the challenge placeholder or any continuum theorem.

## Four positive integrals

The fixture defines the field as one group element per site
and positive direction. On a torus of side \(N=2L^{m+K}\) it
uses product probability Haar with the density proportional to
the exponential of minus \(\beta\) times the sum of
\(1-\chi(U_\square)\). Here \(\chi\) is the normalized real
trace. Write \(P_{ij}\) for the average energy of the four
faces in plane \(ij\) touching the vertex of the mark.
The four lower corners are \(x,x-e_i,x-e_j,x-e_i-e_j\).
Define at each site
\[
 A_i=P_{i2}+P_{i3},\qquad B_i=\tfrac32-\tfrac14 A_i,\qquad i=0,1 .
\]
Thus \(B_i\) is the average of \(1+\chi/2\) over eight faces,
with repetitions counted. For \(|\chi|\le1\) each multiplier
lies in \([1/2,3/2]\). Define
\[
 Z_{ij}(y)=\mathbf E_{\rm Wilson}[B_i(0)B_j(y)],\qquad
 C(y)= Z_{11}-Z_{10}-Z_{01}+Z_{00}.
\]
Each Z is a ratio of a partition with two local changes of
weight to the original partition. In particular it lies in
\([1/4,9/4]\). Since \(M=A_0-A_1=4(B_1-B_0)\),
\[
                    \mathbf E_{\rm Wilson}[M(0)M(y)]=16 C(y).
\]
As a sign and normalization check, sum the four changes with
equal prior weights for two binary labels. Under the joint
law of labels and field reweighted by \(B_i(0)B_j(y)\), the
mean of the product of the signs \(2i-1,2j-1\) is
\(C(y)/\sum_{i,j}Z_{ij}(y)\). This latter denominator can
depend on y. It must be restored before differencing two
placements. All four integrals being positive gives no order
on their differences.

[WilsonMarks](../lean/oblique/WilsonMarks.lean) proves the
multiplier bounds, unit mass of the actual law, and the exact
pair identity. The gauge model is second countable with
continuous normalized trace. The bounds use a separate trace
bound. Continuity and this bound are verified there for SU(r)
in its defining representation for \(r\ge2\).

[WilsonRead](../lean/oblique/WilsonRead.lean) uses the fixture's
site count and \(L^K(5n+5a,5n-5a,6a,8a)\) in the residue group.
It verifies that common matching of the pairs on the supplied
family implies common matching of the contrasts with the scale
multiplied by four. With the charge and shell inputs, the
[signed test](oblique-sum.md) can therefore be applied directly
to \(C(y_1),C(y_2)\). This is conditional. In particular the
arrays of \(\beta,L,m,K\) are inputs. Nothing about their
running or selection follows from the finite identity.

## Twice an odd period

The fixture uses odd L. Thus \(4\nmid N\), as checked in
WilsonRead. The stronger divisibility in the original
[diagonal comparison](oblique-seam.md) would exclude these
volumes. Here is a hand extension of its **first two**
inequalities to even \(N\ge 8\).

Use \(h=t+x\) and let \(a=N/2\). Cut the rotated geometry at
\(h=0,a\). The pure normal period \((a,a)\) maps height
\(-a\) to height a. Reflecting in height zero and then using
this period fixes each site on the other cut, since
\((-x,-t)+(a,a)=(t,x)\) there. No identification of the two
different cuts with one another is required. The kernel from
one cut space to the other can have distinct domain and range.
Reflection identifies the returning kernel with its adjoint,
with the same spectator links and tensor indices. For the
straight period the returning identification instead adds the
half tangent translation. Thus the Hilbert–Schmidt argument
including the signed Y comparison holds without parity of a.

For the intermediate rectangle of spatial length \(2N\) in
the 0,1 plane, temporal length a can be odd. Let \(K_a(X,Y)\)
be the unmarked temporal kernel. At one time step hold the
spatial configurations X,Y fixed and integrate the temporal
links. A change of gauge on the second slice writes the result
as the gauge average in Y of the product over spatial links
of the positive kernels \(w(X_eY_e^{-1})\), times the two
spatial half weights. Simultaneous gauge changes in X and Y
preserve the inner products of the product feature vectors
from the diagonal comparison. Thus one can equivalently
average those vectors independently in both arguments, by
Haar invariance and Fubini. This gives a Gram kernel \(K_1\).
For odd \(a=2s+1\), sandwich \(K_1\) by the two length-s
kernels to get a Gram representation for \(K_a\). Even a
uses the two equal halves. If S denotes the spatial closing
translation by N, the Gram inequality gives
\[
 \int K_a(X,SX)\,dX
 \le\frac12\int[K_a(X,X)+K_a(SX,SX)]\,dX
 =\int K_a(X,X)\,dX .
\]
The final rectangle comparison still splits the side N into
two equal halves, as N itself is even. This proves the same
partition bounds. The many-block estimate in the seam note
retains its original restrictions.

## What the fixture does and does not provide

In the installed Formulation.WilsonSubsequence the public
theorem concerns SU(2) and centered smeared **scalar** energy,
summed over all planes. Its statement takes an infinite-volume
limit before the continuum limit and supplies another sequence
of growing tori. The sign argument requires directional products
and their stress representation on whichever filter is used.
Smearing the total energy with a scalar test does not project
onto the displayed contrast. I used the finite gauge model
and law only. No exchange of limits, equality of families,
full field construction or physical sign is inferred.
