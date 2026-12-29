# Hiding Wilson links among Haar samples

OpenAI, 2026-12-29, astra/mass-gap-mini from efab94432.
Research argument, unreviewed. The finite estimates below use
the ordinary Wilson measure. The last implication about the
mass gap requires further hypotheses. See §6 for exactly what
Lean checked.

## 1. Experiment and statements

Let G be a positive-dimensional compact connected matrix Lie
group, dimension h, with a fixed faithful unitary representation of
degree b. Take coupling \(\beta\ge0\). Use normalized Haar measure and
\[
 d(U)=1-\Re\operatorname{tr}(U)/b,\qquad B=1+\beta,\qquad
 H(X)=\sum_p d(X_p),\qquad d\mu_\beta(X)=Z_\beta^{-1} e^{-\beta H(X)}\,dX .
\]
Here \(X_p\) is the ordered product about a plaquette. Work on the
periodic four-dimensional cube of even side \(n\ge4\) and
\(\log B\le n\). Constants may depend on the representation.
Choose a positive integer N. At each link put its true value into
a uniformly random slot among N and fill all other slots with fresh
independent Haar samples. All choices are independent of X.
The experiment shows the lists and hides the slot indices.

For one link the signal is very weak. Given a list in isolation the
conditional average of a mean-zero Haar function is its empirical
average over N independent draws, with variance reduced by N.
An entire box behaves differently. Define
\[
                 \gamma=3h/8 .
\]

**Finite estimates, proved below by hand.** There are constants
\(c,C>0\) such that the following hold.

* On an open cube Q with L vertices per axis, \(\max(2,\log B)\le L<n\),
  choose one slot per internal link, with probability proportional
  to the **open** Wilson weight on Q of the selected links.
  The rule uses just the lists on Q. The probability of guessing
  any specified true slot incorrectly is at most
  \(q/(1-q)\), where \(q=C N B^{-\gamma}\), when \(q<1\).
* Use this decoder separately on any family of disjoint cubes.
  A bounded observable g involves a set M of links in their
  interiors. In the graph joining distinct links of the same
  internal plaquette, suppose every path from M to the boundary
  links uses at least r vertices, counting both ends. Boundary
  links are those meeting any face of the action omitted from
  the boxes. For \(q<1\) we have
  \[
    \big|\mathbf E g(\text{decoded})-\mathbf E g(X)\big|
         \le 2\|g\|_\infty |M|\,q^r/(1-q).                       \tag{1}
  \]
  In particular choose \(N\le c B^\gamma\) for \(q\le1/2\).
  Even when the error probability at one link is only bounded
  by a small constant, the error in (1) decreases exponentially
  in the distance to the boundary.
* If **any** rule using **all** lists on the torus recovers a
  fraction p of the true indices in expectation, then
  \(p^2\le C B^\gamma/N\). On an open cube observed by itself
  the bound improves to
  \[
             p^2\le C B^{\gamma-h/(8L)}/N                         \tag{2}
  \]
  even for \(2\le L<\log B\). Here the true law in the cube is
  still the periodic marginal. In both bounds randomization is
  allowed. The decoder in the first part and this converse
  locate the scale up to constants. No sharp constant is claimed.

Thus for SU(2) the exponent is 9/8. At \(N\sim c B^{9/8}\)
with c sufficiently small, a box of side of order \(\log B\)
allows success at a central link with probability at least 9/10.
Side \(o(\log B)\) gives success tending to zero even for the
best rule at the central link. For the latter assertion, translate
the proposed rule to all links of its orientation with enough
margin in a box four times as long, guessing arbitrarily elsewhere.
These links occupy a fixed positive fraction. Apply (2) to the
larger box. Translation symmetry gives the same success probability
on each copy. This argument applies as \(B\to\infty\) with the
stated size restrictions, taking n large enough to contain the boxes.

The two bounds use different mechanisms. The first controls
excursions of a candidate assignment away from the true indices.
The converse integrates out the lists under the unplanted product
law. It applies to a rule with arbitrary computational power.

## 2. Uniform action cost

Here is a derivation for the groups in §1. Compare the SU(2)
[one-link comparison](gap-solve4-astra62.md#L216), the
[multiple-face bound (9)](gap-solve7-astra62.md#L130) and the
[dissemination by reflections](../ym4d-method-transfer-astra63/transfer.md#L995).
We need
\[
 \mathbf E_\beta \exp\!\left\{\frac{\beta}{8}
                  \sum_{p\in S}d(X_p)\right\}\le C^{|S|}           \tag{3}
\]
for every set of distinct faces S. The following pressure argument
avoids a multiplier comparison for the representation.

First \(z(s)=\int e^{-s d(U)}dU\asymp(1+s)^{-h/2}\) for \(s\ge0\).
Indeed \(2b\,d(U)=\|1-U\|_{\rm HS}^2\). In a small exponential
chart the deficit is comparable to squared Euclidean distance
and Haar volume has smooth positive density. Off the chart the
deficit is bounded away from zero by faithfulness and compactness.
The same chart gives the bound \(D_0=C B^{h/2}\), with \(C\ge1\),
on the conditional density of any one link given all others.
The sum of the six incident deficits has uniformly bounded second
derivatives in translated charts by compactness. At a minimizer its
first derivatives vanish. On a ball of radius \(c/\sqrt B\) about
it the density before normalization is within a fixed factor of
its maximum. The probability integral is at least this factor
times the Haar volume of the ball times the maximum. The density
bound persists when conditioning on fewer links by averaging.

Write \(V=n^4\). Fix links on a spanning tree to identity by
vertex gauges. Given the tree, this maps all remaining product
Haar variables to product Haar and preserves the action. Restrict
the remaining \(3V+1\) links to balls of radius \(c/\sqrt B\).
Every plaquette has deficit \(O(1/B)\) there, giving the first
inequality in
\[
 e^{-C V} B^{-h(3V+1)/2}\le Z_\beta,\qquad
 Z_{\beta/2}\le z(\beta/2)^{3(n-1)n^3}.
\]
For the second keep only plaquettes in planes containing the
first axis, omitting the last seam in this direction. Given all
first-axis links and the transverse links at level zero, integrate
the transverse links in decreasing level order. Each new integral
sees one remaining face and gives z by Haar invariance. In particular
\(Z_{\beta/2}/Z_\beta\le e^{C V}\) since \(\log B\le n\).

Assign each marked plaquette to the unit four-cube at its base
vertex using positive coordinate orientations. Let \(F_x\) be
the exponential in (3) for precisely the marks assigned to tile x.
The reflection bound is
\[
  \mathbf E_\beta\prod_x F_x\ \le\
     \prod_x\left(\mathbf E_\beta\prod_y F_{x\to y}\right)^{1/V}.
\]
Here the copies of the tile function are reflected alternately
along each axis. To see this, cut perpendicular to one axis at
every integer level. The link variables tangent to the cutting
planes are the trace variables. Split the ordinary action on the
planes equally between the adjacent strips and integrate the
normal links in their strips. The decoration stays with its
assigned strip, even if it depends on a boundary variable.
The decorated kernels are bounded on probability spaces and
are Hilbert–Schmidt. Trace Hölder with all exponents n bounds
the product integral by the geometric mean of the n integrals
obtained by reflecting one strip alternately around the circle,
since \(\|K\|_n^n=\operatorname{Tr}(K^*K)^{n/2}\).
The adjoint is reflection, with normal links inverted. This
uses the real trace and Haar inversion. Divide by the unchanged
partition function and repeat in the three remaining directions.
Plane markings may now occur in both incident strips. In each
fully repeated pattern a given plaquette lies in four unit
four-cubes and occurs at most once per cube. Thus the repeated
insertion is bounded by \(\exp(\beta H/2)\). Its expectation
is at most \(e^{CV}\). An empty tile gives exactly one.
There are at most \(|S|\) nonempty original tiles, proving (3).

## 3. A local decoder with free boundary

Fix X, its true labels x and all lists in one box. Write y for the
decoder labels, and join links sharing an internal plaquette.
Let A be a specified connected component of \(\{e:y_e\ne x_e\}\),
of size m, and prescribe its alternative labels k, each different
from the true one. An event with no such component contributes zero.
Let S be the internal plaquettes touching A. On the event, the
other labels of these plaquettes agree with x. Write \(X^k\)
for X with only the prescribed changes made. Erasing them in y
is injective on this event, since the erased labels were prescribed.
The ratio of the open weight before erasure to that after is
\[
          R=\exp\!\left\{\beta\sum_{p\in S}
                       [d(X_p)-d(X^k_p)]\right\}.
\]
Summing over the images in the **same** open partition function
gives conditional probability at most \(\min(1,R)\le R^{1/8}\).
This works even at the boundary. The factor involving the original
field costs at most \(C^{6m}\) on averaging, by (3). For the
second factor the prescribed alternatives are independent Haar
variables given X and x. We bound their integral uniformly.

Choose an axis j and a level s. Keep all links of direction j and
all links on slice \(x_j=s\) as initial data. For any link e,
exactly \(L+3\) of the \(4L\) choices keep e. Thus one choice
leaves at least \(3(L-1)m/(4L)\) changed links outside the
initial data. For each of these use the face with the parallel link
one step closer to s. It belongs to S. These faces are distinct,
and their remaining two links point along j. Drop all unselected
alternative deficits by nonnegativity. Integrate the chosen links
in decreasing distance to s. Each sees just its own remaining
selected face and contributes \(z(\beta/8)\). Consequently the
probability averaged over everything for the fixed component and
prescribed alternative (indexed relative to x) is at most
\[
        C^{6m} z(\beta/8)^{3(L-1)m/(4L)}
             \le (C' B^{-\gamma+\gamma/L})^m .
\]
The factor \(B^{\gamma/L}\le e^\gamma\) for the asserted L.
At most \(N^m\) label choices are needed. The link graph has
degree at most 18. A connected set of m containing a fixed link
can be encoded by walking a spanning tree out and back starting
there, in at most \(18^{2(m-1)}\) ways. Sum over sizes starting
at one for the single-link estimate.

For (1), condition just on the lists in the boxes and the true
links outside them. The prior relative to independent Haar lists
and uniform true labels is multiplied by the true Wilson weight.
The conditional joint weight of x and y is therefore proportional to
\[
             \exp[-A(x)-A(y)-b_{\rm ext}(x)] ,
\]
where A includes all internal faces with their coupling and
\(b_{\rm ext}\) depends only on boundary labels. The open decoder
normalization depends on the lists alone. Select the union of
disagreement components meeting M. If this union hits the
boundary select nothing instead. Swap the two labels on the
selected set. This preserves the disagreement set and hence
the selection, so it is an involution. Every touched internal
face has its two readings interchanged. All other faces and
the exterior weight stay unchanged. This proves invariance of
the joint distribution. Off the escape event the switched true
labels agree with the decoder on all of M. Any escape has a
component of size at least r through some link of M. The same
count starting at r proves (1). This proof uses no independence
between the true fields in the boxes.

The swap is related to the [switch of center lifts](gap-solve7-astra62.md#L386).
Here arbitrary link values may disagree and each controlled
component pays its cost by integrating fresh alternatives. No
homology class or twist decoding is needed.

## 4. How many slots can any rule recover?

Write m for the number of observed links and \(\rho\) for their
marginal density relative to product Haar. For any common subset
S of size k write \(\rho_S\) for its projected density. We will use
\[
                  \int \rho_S^2\le \|\rho_S\|_\infty\le D^k.        \tag{4}
\]
Links on any forest have product Haar marginal. Indeed averaging
over independent vertex gauges makes all their values independent
Haar, as is seen by removing leaves. Gauge invariance preserves
the law under this averaging. After the forest each additional
link costs at most \(D_0\) from §2, also after marginalization.

* On the torus keep links of one direction omitting one seam.
  These form a forest. Averaging over directions and seams keeps
  a fraction \((n-1)/(4n)\) of S. Use
  \(D=D_0^{(3n+1)/(4n)}\le C B^\gamma\).
* On an open cube keep **all** j-lines and the links in direction
  \(3-j\) on the one slice \(x_j=s\), numbering directions from
  zero. Contracting each original j-line leaves disjoint paths,
  so this is again a forest. The mean fraction kept is now
  \((L+1)/(4L)\). Use \(D=D_0^{(3L-1)/(4L)}
    \le C B^{\gamma-h/(8L)}\).

For independent Haar lists Y with reference law Q put
\(w_i=N^{-m}\rho(Y_i)\), where i is a slot vector and \(Y_i\)
selects its links. The planted list density is \(Z=\sum_i w_i\).
Take i,j conditionally independent from their posterior \(w_i/Z\)
and let A count their common slots. For any \(t\ge1\), with
expectation under planting,
\[
     (\mathbf E t^A)^2
         \le \left(1+\frac{Dt^2-1}{N}\right)^m .                   \tag{5}
\]
Indeed the integrand for the moment against Q is
\(\sum_{ij}w_iw_j t^{A(i,j)}/Z\). Its square is at most
\(\sum_{ij}w_iw_j t^{2A(i,j)}\) by Cauchy–Schwarz. Apply the same
inequality to integration over Q. For fixed labels the integral
of \(w_iw_j\) is \(N^{-2m}\int\rho_S^2\), with S the coordinates
on which they agree. This follows by integrating the two disjoint
collections of unshared slots first. Use (4), then average over
two independent uniform vectors. Their match indicators are
independent Bernoulli variables of parameter \(1/N\), proving (5).

Given Y the single-coordinate posterior probability assigned to
any guess is bounded by the square root of the sum of squared
probabilities at that coordinate. Thus \(p^2\le\mathbf E A/m\)
by Cauchy–Schwarz over data, randomization and a uniform coordinate.
By (5) with \(t=\exp(1)\) and Jensen,
\[
               2p^2\le (D\exp(2)-1)/N .
\]
This proves both converse bounds. The Lean proof combines the
two convexity estimates using an affine minorant of the exponential.

**Check by a different counting argument.** On the full torus
the gauge-fixed ball from §2 gives
\(\|\rho\|_\infty\le e^{C V}B^{h(3V+1)/2}\).
Under independent lists and independent uniform true indices,
a rule guessing *every* index correctly has probability \(N^{-4V}\).
Changing measure gives an upper bound
\(e^{CV}B^{h(3V+1)/2}N^{-4V}\) on perfect recovery. This also
locates the upper exponent \(3h/8\) for this weaker task.
The local recovery bound makes no assertion of perfect recovery
on an arbitrarily large lattice.

## 5. Test on the mass problem

Use the mark M and moving directions in
[the sign test](face-sign.md#1-one-mark-and-two-tests).
At each of the two sites take an open cube of side L centered
there. Compute the average mark over all label choices with the
open weights in its cube. Call it \(\widehat M\). This is a
bounded function of the displayed lists, defined without
knowledge of the true slots. With independent decoder draws
given the lists, (1) gives
\[
 \left|\mathbf E\widehat M(0)\widehat M(d_N y)
                  -\mathbf E M(0)M(d_N y)\right|\le C\,2^{-r}.     \tag{6}
\]
Here \(d_N\) denotes the inverse mesh in the sign note, independent
of the list length N. Use \(q\le1/2\). The support size is fixed,
\(|M|\le4\), and the boxes may have \(r\ge L/3\) for all large
odd L, since one graph step changes each base coordinate by at
most one. At fixed physical y and sufficiently long periods
the boxes are disjoint for \(L=o(d_N)\).

For example suppose \(B=O(1+\log d_N)\) and the magnitude of
the mark normalization is \(O(d_N^s)\) at every fixed placement,
for some fixed \(s>0\). Take odd L just above
\(3(2s+2)\log_2 d_N\). The scaled error tends to zero. This uses
the ordinary order of limits at fixed placement, with no uniform
approximation as the physical placement diverges. The lists and
their lengths may vary with the cutoff. One can also use any
sizes giving the vanishing error in HaarLists.Transfer.

Consequently matching of the scaled raw product implies matching
of the scaled list product. Nonnegative list hits for arbitrarily
large j on the ordered filter then imply the V edge. With
[the implementing charge law](charge-translate.md) and a positive
excitation they imply the lower bound \(c_{\rm ray}/(2^{25}\pi)\)
on all positive energies, for \(c_{\rm ray}=1/(\sqrt{50}\,d)\)
in the notation of the sign note. A strictly positive edge above
this calibration and nonzero V give eventual strictly positive
list products by FaceEdge.strict_tail. Spectral weight strictly
below it gives an eventually negative tail. No equality of signs
at finite cutoff follows from (6) when the reading is near zero.

**What the estimate leaves.** The error term in (6) is small
because an exchange can fail only on an escaping component.
The law of the **lists themselves** still couples the two
boxes through the original Wilson integral. Replacing that law
by independent lists would make the expectation zero by symmetry.
The posterior bound (5) controls guesses of individual labels.
It gives no estimate of the required signed correlation between
boxes. Even the finite recovery proof works for an abelian
compact group, with its corresponding h. No positive mass or
continuum construction is obtained by these estimates alone.

## 6. Verification boundary

Files under [lean/heat](../lean/heat) use Lean 4.33.1.

| File | Checked statement |
|---|---|
| [HaarTree](../lean/heat/HaarTree.lean) | Counts for the initial data and for cut lines, for an arbitrary marked set |
| [HaarStrip](../lean/heat/HaarStrip.lean) | Successive edge levels and both product bounds given the one-link inequalities |
| [HaarSwitch](../lean/heat/HaarSwitch.lean) | Change of energy and exact finite-sum invariance at fixed lists |
| [HaarContour](../lean/heat/HaarContour.lean) | Reachability, transport error paid by escape and fractional erasure bound |
| [HaarPosterior](../lean/heat/HaarPosterior.lean) | Integral inequality (5) from the shared-slot integral bound |
| [HaarGuess](../lean/heat/HaarGuess.lean) | Expected accuracy from the same bound for integrable scores |
| [HaarRange](../lean/heat/HaarRange.lean) | Open-box incidence count and density estimate given the forest and single-link costs |
| [HaarSigns](../lean/heat/HaarSigns.lean) | Sum of the component costs, scaled limit, negative tail and conditional energy bound |

The Wilson instantiations are hand proofs. In particular the
chart estimates, pressure, trace Hölder, Haar integration,
forest independence, disintegration of the continuous law,
component enumeration and the choice of sizes are outside these
Lean files. The constants represented by C can change from line
to line. This is an asymptotic estimate without a numerical
threshold for a given lattice. The sign, field matching, charge
implementation and the common-phase construction remain open.
