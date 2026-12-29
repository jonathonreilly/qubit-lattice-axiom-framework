# A bound on one time slice that a massless example breaks (row 2682, second extract)

gpt-6.3-astra, max, 66 sessions, state of 29 December 2026, 01:28 UTC. Written by the author of the attack, NOT CHECKED by another model, and its Lean drafts have not been run. Section and equation numbers are those of the whole working file (516 sections); the first extract is 2682-heavy-charges.md.

## Current summary

**Aim, ARGUED.** Keep the Clay spectral target. Excluding one
massless pole still leaves a continuum down to zero. I ask how a
putative photon could carry its response through the actual SU(2)
Wilson measure. No owner resources are needed. **The mass gap and
general photon exclusion remain open.** The latest work is in
§§473–516. The shortest route to its main result is §§506, 508–509,
512–513, followed by the comparison in §511.

**A pure Wilson bound violated by a massless example, PROVED in
writing (§513).** On one time slice let \(F_f=\beta D_f\) for the
\(M\) spatial plaquette deficits, with the prescribed signs.
For any \(K\) real readings of this array which change by at most
the mean absolute change of its entries, at fixed physical size
and \(\beta\asymp\log N\),
\[
 E\max_{j\le K}|T_j(F)-ET_j(F)|
 \le C_L\sqrt{\beta^{-\alpha}\log\beta+\log(2K)/M}.
\]
Here \(N\) is the number of steps per physical unit.
\(\alpha=1/4\) on ordinary tori and \(1/6\) on the reflected
spatial box with the centre twist. Neither bound needs a
continuum construction input. The proof compares small boxes
to projected Gaussian curls in relative entropy and allows
a different maximizing test on every time section. It retains
touching regions. In §511 all face deficits are \(O(1/\beta)\)
pointwise, yet two Fourier readings violate the bound. That
translation-invariant gauge law encodes a gapless transverse
Maxwell covariance with a fixed physical momentum cutoff. It
changes the action. The theorem still allows a field seen only
after large renormalization or through colour orientations.

**A test of motion, PROVED conditionally (§§379, 469, 514–515).**
With the ordinary compact half-flux lift, reflecting a spatial
direction forces odd magnetic charge. Hold that sector fixed.
Observe opposite cuts of a thermal history of physical period
\(L\), shifting one by one physical unit or leaving it still,
with equal probabilities. Add independent group heat noise of
duration \(s\) to each observed link. Let \(R_e(s)\) be the
reduction in mean squared error from revealing the shift when
predicting the true six-face force on link \(e\). Its sum
integrated over noise time is exactly the information about
the shift in the two cuts. If thermal trials changing momentum
by one step in both directions cost at most \(B/L^2\) as in
(1309), then
\[
 \liminf_L L\liminf_{\rm fine}
    \int_{s_-}^{S_c(\log\log N)}\sum_e R_e(s)\,ds
                   \ge (\log2)\pi^2/(16B).
\]
Both omitted tails vanish at fixed \(L\), by local orthogonality
at one end and the Wilson estimate on conditional deficits at
the other. The comparison in §511 also violates the latter
estimate at a specified noise level. Odd charge alone does
not give the trials. The conflicting upper bound (1411) remains
open. The first smaller estimate to try is (1415).

**Other exclusions.** Four thin noisy slabs with per-link degree
\(O(\beta^{1/3}\log\beta)\) simulate the two cuts to all inverse
powers on ordinary Wilson tori (§488). The signed version requires
(1356) or a local comparison. This excludes a high-character
construction retaining Wilson time plaquettes and elementary
translations. A second version passes the leading visibility test
(§498). A separate reflection bound rules out a seven-piece hiding
mechanism given bounded transverse heat (§§502–503). The examples
have different spatial laws. The conclusions cannot be combined
into an exclusion of every massless sector.

**Checks.** [Reflection and character checks](work/mirror_windows_run.log)
and [heat and geometry checks](work/heat_window.log) are finite
evidence. The first run's timing wrapper failed after printing the
checks. [First Lean draft](work/MirrorWindows.lean) and
[second Lean draft](work/HeatWindow.lean) are **unrun**.
No kernel or independent review of the proofs. The current
checkpoint at the end includes the limitations and source revisions.

## 506. A constant cost per softened face

**PROVED.** In the ordinary boxes of §490 and
on the glide with its \(Q_N\), for every list
of \(j\) distinct faces one has
\[
  E\exp\!\left(\frac{\beta}{2}\sum_{f\in I}D_f\right)
                  \le Q_N C^j .                              \tag{1385}
\]
This holds for all sufficiently large \(N\)
at logarithmic running, with an absolute \(C\).
The change from (1359) is to **halve** the coupling
on the marked faces. The factor per face no
longer grows. In particular
\(\sup_f E D_f^2\le C/\beta^2\) on the ordinary
torus. On the glide the same last conclusion
with \(C_L\) holds under the local comparison
of §494. Merely applying the full deletion
estimate would leave logarithms in this step.

Here is the pressure argument. Write \(V\)
for the total number of sites of the ordinary
four-torus and \(n_1\) for the first period.
For \(\beta\ge2\) on such a torus,
\[
 \begin{split}
 Z(\beta)&\ge e^{-C V}\beta^{-3(3V+1)/2},\\
 Z(\beta/2)&\le
         (C\beta^{-3/2})^{3(V-V/n_1)} .
 \end{split}                                                 \tag{1386}
\]
For the lower estimate fix a spanning tree to
the identity by vertex transformations. This
leaves \(4V-(V-1)\) independent Haar coordinates
before inserting the action. Indeed condition on
the tree links and translate the remaining
independent links by the transformations they
determine, with one root fixed. Restrict all
remaining coordinates to a ball of radius
\(\beta^{-1/2}\). Each such ball costs at most
the stated logarithmic power and a constant,
and each face costs at most a constant by the
product triangle inequality. For the upper
bound retain only the mixed faces between
successive first-coordinate layers up to but
excluding the wrap. Set the first-coordinate
links on these open lines to one by the same
tree argument on a forest. In each of the
three remaining directions the retained
factors integrate one link at a time starting
from the last layer, with integral
\(\int e^{-(\beta/2)(1-\cos r)}\,d{\rm Haar}
\le C\beta^{-3/2}\) by the radial element.
This gives (1386).

It follows that
\(\log[Z(\beta/2)/Z(\beta)]\le
 CV+C(1+V/n_1)\log\beta\le C' V\)
in the stated range. In §490.1 now halve
the entire contribution of each four-cube
incident to one of the \(j\) faces, enlarging
the numerator. All transfer and sign arguments
there still hold, with coefficients either
one or one half per cube. After repetition
in the four axes the geometric mean is over
the ordinary full and half couplings, with
weight at most \(4j/V\) for the latter.
This proves (1385). To bound the second
moment use \(x^2\le 2e^x\) on \(x=\beta D_f/2\).
For the local comparison take just the chart
containing the face after removing the signs.
No comparison at a physical distance growing
with \(L\) has been used.

**A consequence for the original prediction.**
Even with no observation, \(E|W_e|^2\le C\beta\)
on ordinary tori by
\(|\nabla_e D_f|^2=\sin^2 r_f\le2D_f\)
and (1385). This order by itself is much
too large after summation. Information about
the *change* in the prediction is required.

## 508. Pure spatial dynamics buys a further power of the coupling

The tail in §507 compares individual backgrounds
to a flat field. It still charges for a small
face deficit that is *the same in both predictions*.
The following gain uses the actual law of those
deficits. It applies also when the field observed
on the rest of the slab is available to the
predictor. All logarithms below are natural.

**PROVED in §§508–510.** For ordinary isotropic
Wilson tori, and on the signed glide given just
the local comparison of §494, one has
\[
 J(s)\le C_L\,\frac{m}{\beta^2}
       \left(\beta^{-1/4}(\log\beta)^2 e^{-24s}
                              +e^{-26s}\right),
          \qquad s\ge s_* .                                  \tag{1390}
\]
Consequently one can use (1381) with
\[
       S'=\frac1{24}\log
           \left(\frac{m(\log\beta)^2}{\beta^{9/4}}\right)+b  \tag{1391}
\]
in place of \(S\), for any \(b\ge0\) and
sufficiently fine mesh at fixed \(L\). Indeed
the second term at this endpoint divided by
\(e^{-24b}\) tends to zero since \(m\) grows
exponentially in \(\beta\). In particular at
the **old** time \(\frac1{24}\log(m/\beta^2)+b\),
\(J\) tends to zero even for any fixed negative
\(b\). The noise duration removed diverges.
Section 511 tests precisely this improvement.

### 508.1 Transport along thin rectangles

**PROVED.** On the ordinary torus let \(w_j\)
be the expected real quaternion part of a
\(1\)-by-\(j\) Wilson rectangle along any two
axes. For \(0\le j\le n\),
\[
               1-w_j\le j(1-w_1)\le Cj/\beta .              \tag{1392}
\]
Read the long axis as time. In temporal gauge
write \(K\) for the one-layer transfer with the
two spatial half weights and **without** vertex
projection. It is positive by the Wilson
convolution. More explicitly the kernel of a
single link is a positive multiple of
\(\exp(\beta u\cdot v)\), positive by its
nonnegative sum of tensor powers. The product
and the spatial multipliers preserve positivity.
The closing average is the vertex projection
\(P\) commuting with \(K\). Let \(M\) be
multiplication by the fundamental matrix on
the chosen spatial link, including its two
matrix indices in a two-dimensional auxiliary
space. Then
\[
 w_j=\frac{{\rm Tr}[(P K^{n-j}\otimes I)M
                           (K^j\otimes I)M^*]}
                    {2\,{\rm Tr}(P K^n)} .
\]
Indeed fix the temporal links to one except
at the seam, with its remaining Haar variable
performing the closing gauge average. The
rectangle then inserts its two spatial matrices
with opposite orientations. At \(j=n\) the
seam transport is included through \(P\).
Equivalently the formula up to \(j<n\) is
enough here. In a common eigenbasis the
numerator is a sum of nonnegative multiples
of \(\lambda_u^{n-j}\lambda_v^j\), including
the squared matrix entries of \(M\).
Each sequence is convex in \(j\), also at
a zero eigenvalue by continuity. The sums
are finite by boundedness of \(M\) and
trace class of the heat powers at the endpoints.
Since \(w_0=1\), the chord from zero to one
bounds \(w_j\) below by extrapolation. Use
(1385) for the last bound. The comparison on
a chart gives the same \(C_L j/\beta\) bound
for the expected **deficit** of each contractible
thin rectangle after removing its local signs
on the glide. The argument does not require
the pure action to be ferromagnetic in
individual link coordinates.

### 508.2 Coordinates on boxes

Partition the lattice into disjoint vertex
rectangles of side lengths in \([r,2r]\),
\[
                           r=\lfloor\beta^{1/4}\rfloor .
\]
On the glide cut the displayed fundamental
rectangle open at its joins first. Internal
faces can be made ordinary by a choice of
link signs in each box. All other faces will
be called lost, even though they remain in
the actual action. Use a coordinate tree
from a corner of each box with one fixed
axis order, and the independent vertex
gauges of the inverse tree change with root
fixed. Let \(z\) be principal log coordinates
on the nontree links in this gauge. Let \(d\)
be the ordinary oriented curl from nontree
coordinates, zero on tree links, to the
three-vector on each internal face. Write
\(H=d^t d\). For every link \(i\) inside the
box its linear coordinate is a signed sum
of at most \(C r\) face vectors of \(d z\).
Indeed a single extra step in the ordered
path has to pass just the later legs of the
path. The traversed faces are distinct.
This proves injectivity and
\(\|H^{-1}\|\le C r^5\), since there are
\(O(r^4)\) links. Also each individual real
coordinate has variance \(\le Cr/\beta\)
in the Gaussian of precision \(\beta H\).
For the latter bound use that \(d z\) has
covariance \(1/\beta\) times the orthogonal
projection onto the curl image.

Under the **true** law there are uniform estimates
\[
 E|z_i|^2\le C_L r/\beta,\qquad
 E|z_i|^4\le C_L r^3\log\beta/\beta^2.                         \tag{1393}
\]
For the first, form the corresponding group
word. Moving the extra step past each entire
later leg sweeps one thin rectangle. The
word is a product of at most three conjugated
rectangle holonomies or their inverses.
Use the triangle inequality, comparison of
squared angle with deficit, then (1392).
For the second, for any fixed large \(K_0\),
except on a set of probability \(O_L(\beta^{-K_0})\)
in this one box all face angles are below
\(C_{K_0}\sqrt{\log\beta/\beta}\). This follows
from (1385), the one-face chart comparison
where needed and a union bound. Sorting one
step now bounds \(|z_i|\) by
\(C_{K_0}r\sqrt{\log\beta/\beta}\). Multiply
its square by the first moment bound for
\(|z_i|^2\) and use \(|z_i|\le\pi\) on the
bad set. No simultaneous good event for all
boxes of the lattice has been assumed.

For an internal face set
\(F_f=\beta D_f,\ Q_f=\beta |(d z)_f|^2/2\).
Here and below \(Q_f\) is unrelated to the
partition ratio \(Q_N\). Then
\[
       E|F_f-Q_f|
             \le C_L\,\delta,\qquad
        \delta=\beta^{-1/4}\log\beta .                        \tag{1394}
\]
Indeed the chord displacement of the product
from one, in four real coordinates, differs
from the embedded oriented linear sum by at
most \(C\sum_{i\in f}|z_i|^2\) by Taylor
expansion with bounded second derivatives.
In the difference of squares use the true
chord in the cross term. On the good set
bound it by \(C\sqrt{\log\beta/\beta}\).
The expected two terms after scaling are
at most \(C_L(r\sqrt{\log\beta/\beta}
+r^3\log\beta/\beta)\), by (1393). On the
complement use a crude \(C\beta\) bound.
This proves (1394) and explains the power
chosen for the box size.

## 509. A relative entropy estimate for an observed slab

**PROVED.** Let \(\Gamma\) be the product of
the untruncated real Gaussians of precisions
\(\beta H\) in these boxes. Retain only their
nontree coordinates. For the full actual law
\(\Pi\) in these coordinates,
\[
             {\rm KL}(\Pi\mid\Gamma)\le C_L V\delta,           \tag{1395}
\]
where \(V\) counts spacetime sites. A slab of
\(h+O(1)\) consecutive layers, with all spatial
sites included and its own box partition, has
the same bound with its volume in place of
\(V\). The latter statement is about the
marginal of the thermal measure, with all
exterior links integrated, and has **no**
factor of the ratio of the time period to
the slab thickness.

### 509.1 Lower bound on the full normalization

Use product Haar on all lost links and
independent Haar on the inverse tree gauges.
For each block of real dimension \(p\), write
\(G=(2\pi^2)^{-p/3}(2\pi/\beta)^{p/2}
(\det H)^{-1/2}\). We need
\[
              \log Z\ge\sum_{\rm boxes}\log G-C V\delta .
                                                               \tag{1396}
\]
First put all local sign repairs on the
internal links by a global change of link
variables. Any remaining face signs can be
placed on at most \(C V/n^2\) faces before
this change by the stack of §379. Choose
the coordinate cuts so that this stack lies
on lost faces, requiring **no** internal
sign repair. Concretely the \(yh\) stack
uses a fixed \(y\) join and the distinguished
\(h\) edge. Place the \(y\) partition cut
there. This choice works also on the
reflected join with the same \(y\) coordinate.
For any other box partition related by an
exact translation use the transported
representative. In applying the slab bound
we will fix the spatial partition once.
Time placements do not move the stack.
On the ordinary torus there are no signs.

In each box add \(\beta\) to the diagonal
precision for all real coordinates on links
incident to lost faces. Call this diagonal
projection \(P_\partial\). The ratio of the
new Euclidean normalizer to the old costs
at most \(C\,{\rm rank}(P_\partial)\log(2r)\)
in log by \(\|H^{-1}\|\le Cr^5\).
There are at most \(C V/r\) such coordinates.
Each selected coordinate now has variance
at most \(1/\beta\), since
\(|P_\partial z|^2\le z^t(H+P_\partial)z\).
All original coordinate variances are
still \(\le Cr/\beta\). Restrict each box
separately to \(\max_i |z_i|\le1/10\).
Gaussian tails and the union bound cost
at most \(\log 2\) per box and increase
nonnegative moment upper bounds within
that box by at most two. Restrict inverse
tree gauges at endpoints of boundary links
and all lost links to radius \(1/\sqrt\beta\)
caps. This costs \(O((V/r)\log\beta)\)
in log. Fixed roots need no restriction.

Under this product trial every unsigned
lost face has expected cost \(O(1)\), by
the boundary variance and cap bounds on
its four links. Charge \(2\beta\) each for
the possible signed exceptions. Internal
faces have expected absolute error from
their quadratic action
\(O(r/\sqrt\beta+r^2/\beta)\). To see this
use the linear sum in the cross term, with
second moment \(O(1/\beta)\) by the curl
projection and the smaller covariance.
Each link fourth moment is \(O(r^2/\beta^2)\)
by the Gaussian fourth moment before
restriction. The Haar log Jacobian costs
\(O(r/\beta)\) per link on average since
\(-2\log(\sin u/u)\le C u^2\) on the cap.
In comparing the true integral to the
trial the added boundary quadratic term
has favourable sign and may be dropped.
Jensen's inequality on the restricted
product trial now gives (1396), using
\(\beta/n^2=O(\delta)\). The box interiors
were enlarged compared with the pressure
calculation of §449, so this lower bound
has been derived directly.

### 509.2 Entropy and restriction

Compare the full coordinate density with
\(\Gamma\) times product Haar on the remaining
variables. Its log ratio where the true law
is supported is
\[
 \sum\log G-\log Z+\sum_{f\ {\rm internal}}(Q_f-F_f)
       -\sum_{f\ {\rm lost}}F_f
              +\sum_i 2\log(\sin|z_i|/|z_i|).
\]
The last two sums are nonpositive. Apply
(1394) and (1396) and integrate. Marginalizing
to the real coordinates proves (1395) by
convexity of \(x\log x\).

For the slab assertion choose a time tiling
with at least \(c n/h\) disjoint translates
of the prescribed slab partition. Fill the
rest with intervals of length in \([r,2r]\),
leaving room for at least one such interval
by reserving a portion of the circle first.
The spatial grid is unchanged. Relative
entropy against the product reference is at
least the sum of the marginal relative entropies
over these disjoint groups. This follows by
subtracting the sum, leaving relative entropy
against the product of the marginals after
discarding the unused coordinates. All terms
are equal by time translation. Division proves
the claim. For each one of the observed arms
the marginal is also the same after the
motion by spatial symmetry, with its sign
repair. Only the separate slab marginals
are used here. No claim of independence
between the arms is needed.

## 511. A photon visible at exactly the old noise scale

**PROVED for an explicit comparison.** There is a
translation-invariant gauge law on ordinary SU(2)
links for which every \(D_f\le C/\beta\) pointwise,
the three elementary spatial plaquette readings
recover a free transverse magnetic field with
a fixed physical ultraviolet cutoff, and
\[
       \liminf_{N\to\infty} J\!\left(
             \tfrac1{24}\log(m/\beta^2)+b\right)>0            \tag{1401}
\]
for a unit displacement and every fixed real
\(b\), at a fixed sufficiently large integral
\(L\). In (1401) \(J\) is solely the information
in the two noisy window experiments. The
force identity of (1382) is reserved for
pure Wilson. This example violates (1390)
on an ordinary box. It also proves sharpness
of the scale in §507 for the broad class
defined just by gauge symmetry and the
face moment bound. It is a different example
from the exact temporal-convolution laws of
§477. It does **not** preserve that convolution.

### 511.1 The input law and its readings

Take even \(N\) tending to infinity, and a
nonnegative smooth radial \(\chi\) equal to
one near zero and vanishing outside a ball of
fixed physical radius in momentum space. On
the physical spacetime torus of side \(L\)
take a centered real Gaussian field with
magnetic covariance
\[
 E B_i(t,x)B_j(u,y)=
 \frac1{L^3}\sum_{p\ne0}e^{ip\cdot(x-y)}
 \chi(p)^2\,\frac{|p|}{2}
 \left(\delta_{ij}-\frac{p_i p_j}{|p|^2}\right)
 \frac{e^{-|p|d}+e^{-|p|(L-d)}}{1-e^{-|p|L}},
 \quad p\in(2\pi/L)\mathbb Z^3,\quad d=|t-u|\le L .           \tag{1402}
\]
It suffices to sample finitely many time
sections at each mesh. The time factor is the
periodization of \(e^{-|p||t-u|}\), with
nonnegative Fourier coefficients
\(2|p|/[L(|p|^2+(2\pi k/L)^2)]\) by direct
integration. The transverse matrix is a projection
and the spatial sum is finite and real. These
facts construct the required Gaussian laws.
They are mean-square continuous in physical
spacetime, uniformly on this fixed torus.

Write \(\psi(v)=(2/\pi)\arctan v\),
\(a_i=(1+\psi(B_i)/2)^{1/2}\).
For cyclic spatial indices \((i,j,k)\)
use, at a site \(v\) in lattice coordinates,
\[
 U_j(v)=
     \exp\!\left(E\,\epsilon_k(-1)^{v_k}
                         a_i(v/N)/\sqrt\beta\right),\qquad
 U_{\rm time}(v)=1 ,
\]
where \(E\) is one fixed unit imaginary quaternion
and the three \(\epsilon_k\) are independent
fair signs. Finally gauge-transform by independent
Haar vertex gauges. All translations by one
lattice step preserve this law, since the signs
absorb the stagger and the Gaussian covariance
is stationary. The signs need not be observed.
Each link before gauging is within \(C/\sqrt\beta\)
of one. This proves the pointwise deficit bound
including temporal faces and in particular the
conclusion of (1385) with \(Q_N=1\).

The links before gauging commute. In the \(jk\)
face the \(j\)-edge phases add, since the
stagger changes on stepping in \(k\). The
\(k\)-edge phases subtract, with unchanged
stagger on stepping in \(j\). Thus uniformly
in the site, in \(L^2\),
\[
                 \beta D_{jk}(v)=
                     2+\psi(B_i(v/N))+o(1).                  \tag{1403}
\]
Indeed \(\sqrt\beta\) times the face angle
before taking absolute values equals
\(2\epsilon_k(-1)^{v_k}a_i(v/N)+o_{L^2}(1)\)
up to orientation. All scaled angles are
bounded and the cosine remainder costs
\(O(1/\beta)\). Applying the inverse of
\(\psi\) clipped to \([-K,K]\) in its output,
extended constantly at the ends, gives each
field component in the successive limits of
mesh refinement and \(K\to\infty\). This is
a bounded continuous test for every fixed
\(K\). It works at finitely many physical
points by mean-square continuity, and for
smooth smearings by the same bound and
Riemann sums. The unclipping error vanishes
by the finite Gaussian second moment.

For \(L\to\infty\) at fixed separations the
limit of (1402) is the transverse integral
with multiplier \(\chi^2 |p|e^{-|p|d}/2\).
Indeed the nonzero momenta have \(|p|L\ge2\pi\),
so near zero the summand without the volume
factor is bounded by \(C|p|\) for large \(L\).
Away from zero use uniform convergence on
the compact support and Riemann integration.
A spatial test nonzero on a transverse cone at
arbitrarily small \(|p|\) has positive spectral
weight in every interval \((0,\varepsilon)\)
of positive energy. This supplies a gapless
magnetic covariance with a physical cutoff
and an explicit local reading. There is no
claim of a continuum Yang–Mills construction,
an unsmeared ultraviolet Maxwell field or an
identification with a magnetic charge.

### 511.2 A bounded test at the noisy endpoint

Use \(p_*=(2\pi/L,0,0)\) with \(\chi(p_*)=1\)
and any \(i\) perpendicular to it. In each
window separately take the \(jk\) faces for
that component on every complete spatial
section of its two arms. If their number is
\(q\), with \(q\asymp m\), form
\[
 Z=\frac{\beta e^{12s}}q\sum_v
                  e^{-ip_*\cdot v_{\rm space}/N}
                         (1-{\rm Re}\,Y_{jk}(v)).
\]
The total of the constant Fourier weights
at each time is zero. Given the input the
conditional mean of the real plaquette
reading is \(e^{-12s}{\rm Re}\,U_{jk}(v)\),
since the four independent link means each
have the factor \(e^{-3s}\). Consequently
the two conditional means of \(Z\) converge
in \(L^2\) to the spatial Fourier averages
\(Z_0^*, Z_{L/2}^*\) of \(\psi(B_i)\) at
those times. In the moved window the second
limit acquires a phase \(e^{\pm 2\pi i/L}\).
This follows from (1403), the vanishing
physical thickness and the Riemann sums.
The means are uniformly bounded by the
pointwise input deficit estimate.

The real number \(E Z_0^*\overline{Z_{L/2}^*}\)
is strictly positive. Indeed the two time
sections in (1402) have the same covariance
\(C\) and cross covariance \(C'\) with
\(0\le C'\le C\) as operators, mode by
mode. They can be generated as a common
Gaussian \(G\) of covariance \(C'\) plus
independent residuals of covariance \(C-C'\).
The displayed expectation is a squared
conditional-mean norm given \(G\). To see
it is nonzero, correlate one Fourier average
with the corresponding Fourier component
of \(G_i\). Gaussian linear regression gives
the variance of this component times
\(E[B_i\psi(B_i)]/E[B_i^2]>0\), with the
one-point quantities taken at zero separation.
This regression follows by subtracting the
linear multiple with zero covariance from a
joint Gaussian. The component variance is
positive by the chosen momentum and polarization.

At the time of (1401) the fourth moments
of the two noisy statistics are bounded by
\(C_{L,b}\). Conditional on the input, split
the plaquettes into a bounded number of
classes of disjoint link supports by greedily
colouring their bounded-degree incidence graph.
In each class the centered summands before
normalization are independent, bounded by two
and have fourth moment of their sum \(O(q^2)\).
In the expansion with conjugates, any index
appearing just once gives zero. Sum the
classes using the triangle inequality in
\(L^4\). The normalized bound follows from
\(\beta^2 e^{24s}/q=O_b(1)\), including the
bounded conditional means.

The two windows use independent noise given
the input. The real part of the product of
the first statistic and the conjugated second
therefore has a limiting mean difference equal
to the positive cross average just proved times
\(1-\cos(2\pi/L)\). Its second moment is bounded
by the fourth moment bounds. Clip that real
part at a sufficiently large **fixed** height.
The mean difference stays positive, by bounding
the discarded expectation by the second moment
divided by the height. This is a bounded TV
witness. Finally \({\rm TV}^2\le2D_s\) by
Cauchy–Schwarz on the square roots, so (1383)
proves (1401).

**What the example rules out.** The pointwise
bound on all deficits is stronger than the
one-face moment hypothesis of (1387). The
coherent variation of their scaled values
survives averaging in the observation. It
is excluded in pure Wilson at this signal
strength by (1398). This construction deliberately
puts the weak wave into the plaquettes. A
physical emergent field may couple much more
weakly to these particular plaquettes or
become visible only at less noise. Neither
possibility is excluded by (1390).

## 512. Removing the chart input from the high-noise bound on the glide

**PROVED.** Use the signed glide with \(L\)
fixed, \(N\) tending to infinity, and
\(\beta\asymp\log N\). Without (1356), (1299)
or any outside construction result,
\[
 J(s)\le C_L\,\frac{m}{\beta^2}
       \left(\beta^{-1/6}(\log\beta)^2 e^{-24s}
                              +e^{-26s}\right),
          \qquad s\ge s_* .                                  \tag{1404}
\]
This version does not upper bound the information
lost **before** reaching \(s_0\). In particular
it does not remove the glide hypothesis from
the decoder.

### 512.1 Averaged moments

Write \(q=\log Q_N\) and \(V\) for the number
of spacetime sites. By using the same link
coordinates in a fundamental rectangle, the
ordinary and glide weights differ only in the
faces at the \(x\) closure and the marked stack.
There are \(O(V/n)\) of these, each with log
difference at most \(2\beta\). Thus
\(0\le q\le C\beta V/n\). In (1385) pay \(q\)
**once**. If \(M_y\) counts the faces with
\(F_f\ge y\), then
\[
 {\mathbb P}(M_y\ge l)
        \le e^q (C V/l)^l e^{-yl/2}.
\]
This is the union bound over \(l\) distinct
faces using \({6V\choose l}\le(6eV/l)^l\).
For \(y\ge1\) and \(l\) above both
\(CV e^{-y/4}\) and \(8q/y\) the bound becomes
\(e^{-yl/8}\). Sum in \(l\) to get
\[
        E M_y/V\le C e^{-y/4}+C q/(Vy)+ C/V .                \tag{1405}
\]
Since \(F_f\le 2\beta\), integrating against
\(j y^{j-1}\) gives uniformly bounded averaged
moments for every fixed positive integer \(j\).
Even the averaged moments on \(F_f>C_j\log\beta\)
are smaller than any **specified** inverse power
of \(\beta\) upon choosing the constant for that
power. The terms involving \(1/V\) and \(q/V\)
are exponentially small up to polynomial factors.
By stationarity in time the same bounds hold
averaged on each full spatial slab, with the
obvious counting adjustment at the ends. The
number of positions per spatial layer is fixed
and the bound counts both spatial and temporal
orientations. Transporting the entire window
does not change the estimates.

### 512.2 Alterations to the proof

Here take \(r=\lfloor\beta^{1/6}\rfloor\).
For a coordinate edge in the tree convention
of §508 the angle is bounded by \(C r\)
times the largest face angle in its box. The
fourth powers therefore have average at most
\(C r^4(\log\beta)^2/\beta^2\) by (1405).
For precision, a box with even one exceptional
face accounts for at most \(C r^4\) edges per
exceptional face. The averaged contribution
of such boxes, even using the bound \(\pi\)
on angles, can be made smaller than any
prescribed power by (1405). On all other
boxes the asserted deterministic angle bound
applies. On the good boxes the difference
of squares used in (1394) costs at most
\[
       C\left(r^2(\log\beta)^{3/2}/\sqrt\beta
                        +r^4(\log\beta)^2/\beta\right)
\]
by taking maxima. For the stated logarithmic
power in (1404) use Cauchy–Schwarz instead
in the cross term, with the true face chord
having averaged second moment \(O(1/\beta)\)
by (1405). This replaces the first term by
\(C r^2\log\beta/\sqrt\beta\). The second is
\(O(\beta^{-1/6}\log\beta)\) as well.
This gives (1394) **in average**, with
\(\delta=\beta^{-1/6}\log\beta\), sufficient
for both (1395) and the posterior comparison.
The lower trial in §509.1 works at this
smaller \(r\), since the surface penalty
is \(O((\log\beta)/r)\).

For (1389) sum the squared bounds over links
before taking the square root. A face lies in
at most \(C k^4\) of the chosen neighbourhoods
at fixed \(k\), by the four-dimensional volume
bound. Hence the averaged squared maximum
costs at most \(C k^4/\beta^2\) by (1405).
The geometric series again proves (1397)
and the estimate starting at degree 13.
For (1398), discarded partition faces number
\(O(m/r)\). In averaging their second moments
one should not use an unknown uniform
single-face estimate. Instead choose the
spatial and time partitions with cuts of
low total weight as follows.

For each coordinate interval of length \(l\),
place \(j=\lfloor 2l/(3r)\rfloor\) subintervals,
moving each interior dividing point independently
and uniformly within \(r/10\) of its nominal
equal-spacing position before integer rounding.
For sufficiently large \(l/r\) and \(r\) the
side lengths are in \([r,2r]\) and the chance
of any specified interior edge crossing a cut is
\(O(1/r)\). A face touches a cut with the same
order of probability. At the *fixed* outer
joins and the ends of the slabs their number
is \(O(m/n+m/h)\). Charging \(C(\log\beta)^2\)
each at those locations plus the total tail
from (1405) costs \(o(m/r)\). Thus some
deterministic partition has total expected
discarded second moment \(O(m/r)\), using
the full-slab second moment for the random
cuts. It is the same for both motion labels
by the marginal symmetry. The stack can stay
at the outer join. The time repetition used
for the entropy proof works for each fixed
choice of the interior divisions.

Finally for any nonnegative variable \(F\)
the squared tail of its conditional mean
above \(2K\) is bounded in expectation by
\(4E[(F-K)_+^2]\), by conditional Jensen.
Apply this for \(K\) a large multiple of
\(\log\beta\) using (1405), and absorb the
bounded \(b_f\) by changing the constant.
This gives the logarithmic truncation of
§510.1 in average. The rest of the proof
of (1390) now gives (1404). In particular
with just (1356) the high endpoint of (1381)
can be reduced to
\[
          S''=\tfrac1{24}
          \log(m(\log\beta)^2/\beta^{\,2+1/6})+b .           \tag{1406}
\]
Only the low endpoint uses (1356).

## 513. A direct test on one spatial cut, without noise or a decoder

**PROVED.** Here is a simpler consequence of the
entropy method that tests the *unmodified* Wilson
law on the very cut of interest. It needs no
heat assumption, outside chart input, or
control of \(Q_N\) beyond counting seam faces.
Let \(M\) be the number of spatial plaquettes
on one time section and \(F=(\beta D_f)\) on
them, with the indicated face signs. Equip
this space with distance
\(M^{-1}\sum_f|F_f-F'_f|\). Let \(\mathcal T\)
be **any** predetermined family of \(K\ge1\)
real 1-Lipschitz functions in this distance.
Set
\[
 \begin{split}
 \alpha&=1/4\ \text{on ordinary tori},\qquad
 \alpha=1/6\ \text{on the signed glide},\\
 \xi&=\beta^{-\alpha}\log\beta+\frac{\log(2K)}{M}.
 \end{split}
\]
Then at fixed physical size and logarithmic
running
\[
 \boxed{\displaystyle
 E\max_{T\in\mathcal T}|T(F)-E T(F)|
                                 \le C_L\sqrt{\xi}.}          \tag{1407}
\]
The glide can also use \(1/4\) with the
comparison of §494. Thus an adaptive selection
from \(\exp(o(M))\) predetermined nonlinear
readings still gives vanishing mean discrepancy
at bounded sensitivity. In particular, for this
distance one can allow a growing Lipschitz
constant \(o(\xi^{-1/2})\) by scaling. The
statement controls a whole cut, with touching
parts and no discarded seams in its conclusion.

### 513.1 Gaussian estimate for nonlinear tests

Use the boxes and Gaussians of §§508–509
or §512 throughout the spacetime volume.
Put \(Q_f=0\) on lost faces and keep the
quadratics of §508 elsewhere. In the true
law
\[
    \sum_{t=0}^{n-1}\sum_{f\ {\rm spatial\ at}\ t}
                     E|F_f-Q_f|\le C_L nM\beta^{-\alpha}\log\beta .
                                                               \tag{1408}
\]
For the internal sum use (1394) or its averaged
version. Lost faces have proportion \(O(1/r)\).
Even charging \(C\log\beta\) for each plus
the entire exceptional tail gives (1408) by
(1385) or (1405), with \(r=\lfloor\beta^\alpha\rfloor\).

For each time choose any \(T_t\in\mathcal T\)
and a sign \(\sigma_t\). Under the Gaussian
reference let
\[
        G=M\sum_t \sigma_t T_t(Q(t)).
\]
Here \(Q(t)\) denotes just the spatial entries
at time \(t\). In terms of a standard normal
vector \(x\) of dimension \(O(nM)\), the
full vector of scaled linear curls is \(P x\)
as in (1399). Thus the gradient of \(G\)
in \(x\) has norm at most \(|x|\). Indeed
the derivative with respect to any scalar
\(Q_f\) is at most one in absolute value.
The blocks of the gradient before composing
with \(P\) are the corresponding multiples
of \((P x)_f\), with zero on unused faces.
For nonsmooth functions extend first from
the positive orthant by taking positive parts
coordinatewise, then convolve with smooth
compactly supported probability densities in
shrinking balls. This preserves the coordinate
bounds, and the approximation is uniformly
accurate in the given distance at each fixed
mesh.

For independent standard normals \(x,y\)
interpolate by \(x_u=x\sin u+y\cos u\),
\(0\le u\le\pi/2\). The derivative \(x'_u\)
is standard normal independent of \(x_u\).
First use Jensen in \(y\) to replace the
centering of \(G(x)\) in its exponential
moment by subtracting \(G(y)\). Next write
the difference as the integral of
\(\nabla G(x_u)\cdot x'_u\) and apply Jensen
with the uniform measure on this interval.
Conditionally integrating the latter scalar
normal gives the bound
\[
 E_\Gamma e^{\lambda(G-E_\Gamma G)}
          \le E\exp(\pi^2\lambda^2|x|^2/8)
          \le \exp(C nM\lambda^2)
                 \quad (|\lambda|\le c).                     \tag{1409}
\]
The last step follows by the product of
the one-dimensional Gaussian integrals.
Pass to the limit in the smooth approximation.
No independence of the Gaussian sections
has been used.

### 513.2 Paying once per time, then using stationarity

The sum over \(t\) of the separate maxima
\(M\max_T|T(Q(t))-E_\Gamma T(Q(t))|\)
is the maximum of these centered \(G\)'s
over \((2K)^n\) choices. The exponential
moment of that maximum is bounded by the
sum of (1409) over the choices. Apply the
entropy inequality with the **full** true
coordinate law and (1395), divide by \(nM\)
and use (1408) and the Lipschitz property.
For \(0<\lambda\le c\) this gives
\[
 \frac1n\sum_t E\max_T
       |T(F(t))-E_\Gamma T(Q(t))|
 \le C_L\left(\beta^{-\alpha}\log\beta
                          +\xi/\lambda+\lambda\right).
\]
For each \(t\), replacing the Gaussian center
by the actual mean costs at most another copy
of the corresponding expectation by Jensen.
The resulting quantities are identical at
all times by stationarity. Choose \(\lambda\)
proportional to \(\sqrt{\xi}\) for \(\xi\le1\).
For \(\xi>1\) compare every function to its
value at zero. The normalized sum of expected
deficits is bounded by (1385) or (1405) and
time translation. This proves (1407). Using
one time section alone in the full entropy
inequality would have lost a factor \(n\).
Instead the maximizer is allowed to change
on every single time section.

### 513.3 A violated pure bound and its resolution

**PROVED.** In §511 use the real and imaginary
parts of \(M^{-1}\sum_v e^{-ip_*\cdot v/N}
F_{jk}(v)\) at **one time**, where \(v\)
ranges over the sites of that section. These
two functions have the required sensitivity.
Their means vanish by translation. By (1403)
the complex reading tends in \(L^2\) to one
third of the Fourier average of \(\psi(B_i)\).
It has nonzero second moment by §511.2,
and is bounded, so the expected maximum of
the two absolute parts has a positive limit.
This violates (1407) for \(K=2\). The same
argument works for a nonzero component
coupled through any bounded Lipschitz function
of a fixed stencil of scaled deficits, whenever
a smoothed nonconstant mode of that function
survives with a nonzero limiting mean absolute
fluctuation. Bounded overlap of the translated
stencils gives a bounded Lipschitz constant
in the normalized distance by summing their
individual changes.

**FAILED as a general exclusion.** A field
visible only after multiplying a spatial
average by a power of \(N\) can pass (1407).
The bound also does not control colour
orientations of different face holonomies
transported to a common point, or the supremum
over all bounded functions on even a single
cut. Small local plaquette angles and one
weakly visible collective mode are quite
compatible with a large response at other
resolutions. The exclusions in §§493, 503
and 513 have different observables and
different comparison laws.

## 514. Two cuts suffice for a force test without the glide hypothesis

**PROVED.** There is a second version of the
force calculation which needs no outside input,
including on the spatially signed glide. Its
cost is keeping the very low noise range.
Use **only the two exact cuts** of §488,
with no arms, and \(m_c\) their total number
of spatial links. Write \(J_c,R^c_e\) for
(1380)–(1382) with just those links measured.
The force still includes the two incident
temporal faces on the hidden neighbouring
layers. Put
\[
      S_c(b)=\frac1{24}\log
           \left(\frac{m_c(\log\beta)^2}{\beta^{2+\alpha}}\right)+b
\]
with \(\alpha\) as in §513. For sufficiently
fine mesh at fixed physical size and \(b\ge0\),
\[
 \begin{split}
 (\log2)\mathcal D_L-C_L e^{-24b}
     &\le\int_0^{S_c(b)}\sum_e R^c_e(s)\,ds
                                   \le\mathcal D_L ,\\
 \int_{S_c(b)}^\infty\sum_e R^c_e(s)\,ds
     &\le C_L e^{-24b}.                                      \tag{1408a}
 \end{split}
\]
The estimates concern the unprojected shift.
There is no small production probability in
their normalization. At fixed mesh the two
cut densities are strictly positive and smooth
on a compact product, by integration of the
original positive action. The heat kernels
approximate the identity as \(s\downarrow0\)
by (1384). Thus \(J_c(0)\) is between
\((\log 2)\mathcal D_L\) and \(\mathcal D_L\)
by the exact cut affinity and (1383).
The force calculation applies from \(s=0\)
by integration and continuity. This proves
the first line given the second.

### 514.1 Replicating the observations, without independent histories

The single-cut graph is a union of two
ordinary or locally signed three-dimensional
graphs, so the high-noise expansion remains
valid. Use three-dimensional boxes within
each cut for the local gauge in (1389), and
the same or smaller counting bounds. From
(1385) or the time-stationary average (1405),
the squared estimates over these graphs
and the information bound (1397) hold with
\(m_c\) in place of \(m\). It remains to
justify (1398) when the exposed layers no
longer contain even one full four-dimensional
box.

Take one thermal history. For **every** time
\(t\) in the period generate the noisy experiment
on the cuts at \(t,t+n/2\) by the channel
\(K_U\) of §507, with private gauges and noise
for each experiment. Use a single fair label
\(A\) for all of them. Write \(\mathcal Y\)
for the total data. Conditional on the true
history \(\omega\) and \(A\), the noise
experiments are independent. Hence
\[
 I(\omega;\mathcal Y\mid A)
       \le \sum_t I(\omega;Y^{(t)}\mid A)
       \le C_L n m_c\beta^{-2} e^{-24s}.
\]
The first inequality follows by subtracting
the joint entropy from the sum of marginal
entropies given the label, with conditional
entropies given the history cancelling. The
second uses the fact that each channel depends
only on its two framed cuts and the bound for
one experiment. The repeated measurements
are for proving a bound on one experiment.
They are not given to its predictor.

To bound the first member of each pair apply
(1395) to the full history in the ordinary
reporting frame. To bound the second apply
it separately to the history with **every**
time section transformed by \(A\). Each full
history in its chosen coordinates has law
independent of \(A\), by the exact symmetry.
Use the same box partition in reported
coordinates for both labels. Conditional on
the label this frame change on histories is
invertible. Thus the expected entropy of the
posterior of the full tree coordinates against
\(\Gamma\), given \(\mathcal Y,A\), is at most
\[
       C_L n m_c(\beta^{-\alpha}\log\beta+
                                     \beta^{-2} e^{-24s}).
\]
For either frame use (1399) on the full lattice,
with coefficients only on internal spatial
faces. Apply the posterior argument of §510
including the truncation. For lost faces use
the partition of §512 chosen for the full
period on the glide, with the same expectation
over random divisions and fixed seams. This
gives (1398) averaged over all times, at exponent
\(\alpha\). Now project the predictors for the
selected faces at each time down to
\((Y^{(t)},A)\). Each squared discrepancy from
the deterministic Gaussian center can only
decrease by conditional Jensen. The centers
may vary with the time placement of the boxes.
When bounding the difference from the mixture
score in (1400), one may use **any** common
center for that placement. Therefore the
squared score difference is bounded in average
over \(t\) just as in §510.2. Its true value
is identical at each \(t\) by time translation.
This proves (1390) for the two cuts with
the indicated exponent, including the version
(1404) without a chart on the glide. Integrating
or evaluating at \(S_c(b)\) proves (1408a).

### 514.2 What is left of the physical photon question

**PROVED implication.** Choose for example
\(b=\log\log N\). Denote the middle integral
in (1408a) by \(\mathcal I_{L,N}\). Under
the thermal momentum trial condition (1309)
in the flat-even sector, \(0<B<\infty\),
the result at one physical unit of displacement is
\[
      \liminf_{L\to\infty} L\liminf_{\rm fine}
                \mathcal I_{L,N}\ge
                      \frac{(\log 2)\pi^2}{16B}.              \tag{1410}
\]
This follows from (1317) as in §493, now
without (1356) or a local comparison. The
trial assumption is still essential. At
every finite cutoff the prediction on a
spatial link includes a deterministic spatial
staple term if the cut is observed exactly.
Specifically at \(s=0\) that term is measurable
given the two reported cuts, independent of
the label in the reported frame. Only the
conditional expectations of the two temporal
terms can differ there. At positive noise the
spatial terms can change as well. Removing
them throughout the integral by the same
argument would be unjustified.

**FAILED.** I cannot prove
\[
       \liminf_{L\to\infty} L\limsup_{\rm fine}
                                  \mathcal I_{L,N}=0 .         \tag{1411}
\]
By (1408a) it is equivalent to (1318) in
this order of limits. The equivalence is
not counted as progress. The actual gains
are the upper end of the integral, the
cut concentration bound (1407), the
separations from explicit field laws, and
the independent availability of a low-noise
decoder for four arms under its own hypotheses.
The two experiments have different numbers
of links. Their noise endpoints may not be
spliced into a proof for one experiment.

## 516. Controls, open inference and scope

**ARGUED.** The test is aimed at the ordinary
compact photon for which the microscopic
centre background has the half-flux lift
of §379.1. In that lift the sum of fluxes
on the two identified faces changes from a
half-integer \(f\) to \(-f\). Subtracting
gives odd total magnetic charge \(-2f\) on
each time section, including configurations
with additional pairs. Neither existence of
that lift for a general infrared sector nor
the momentum trials of §469 follow from
the entropy or reflection estimates. The
alternative aim of excluding a sector that
carries the response *in a particular way*
does give strict tests of massless models.
They do not exhaust the possible infrared
sectors. The original positive gap question
also concerns neutral excitations and continuous
spectrum down to zero. The spectral issue
in §1 remains.

| Supplied control | Where an attempted exclusion stops |
|---|---|
| Weak four-dimensional compact U(1) | A transverse field read from an oriented curvature with its physical normalization need not produce an order-one fluctuation of a bounded-sensitivity function of **scaled deficits**. Small deficits and (1407) can coexist with such a field. The character powers in (1384) and conjugation argument in (1389) are for SU(2). A single U(1) tangent vector survives conjugation. The argument has no bound (1411) even for SU(2). With the half-flux lift and finite \(B\), the thermal implication would oppose it. |
| The proposed softly broken \(N=2\) SU(2) example | Matter can change the conditional score even on the same gauge group. After integrating out matter, differentiating the density need not give the six Wilson faces in (1380), or the sparse Laplacian ratios of (1413). The pure Gaussian reference comparison also has no justification for that matter law. There is no extrapolation to large scalar mass. This uses the scenario of [no-gap-account §3.3](drafts/no-gap-account.md#L88) as a test. |
| Three-dimensional abelian Higgs without monopoles | The three-dimensional spatial block and odd-charge world line do not occur on a two-dimensional spatial section. A forbidden magnetic charge cannot be assigned the trial families of (1309). The Higgs weight also changes the prediction identity. |
| Three-dimensional compact U(1) | A point magnetic event in three Euclidean dimensions need not cross every time section as a moving charge. The logarithmic four-dimensional clock, the size of the observed graphs and the three-sphere heat powers do not apply unchanged. Confinement at each fixed coupling supplies no uniform positive physical mass in this argument. |

**Next calculation, GUESS.** For the two exact
cuts there is a natural subdivision of the
part left in §515. Try to bound
\[
 \int_{s_-}^{c/\beta}\sum_e R^c_e(s)\,ds=o_L(1)
                       \quad\text{at some fixed }c>0.         \tag{1415}
\]
This would remove a range reaching the order
of the intrinsic single-link angular variance.
A possible entry is to condition first on
all spatial links at the two *adjacent*
time layers of a cut and the intervening time
links. Given them the cut density is a spatial
Wilson action with the two temporal staples
as linear external fields. This follows by
listing the incident faces. With the observed
link kernels included, the observation factors
are independent at fixed true cut, whereas
the adjacent layers seen by the two labels may
have different conditional laws. An estimate
must average the difference of their conditional
predictions with the **same** observation. The
short-time bound (1412) loses \(\sqrt{m_c}\)
at the proposed endpoint. Replacing the true
posterior of a neighbouring layer by an
independent copy would discard the effect
being tested. No argument for (1415) is
claimed, and even (1415) would leave the
rest of (1411).
