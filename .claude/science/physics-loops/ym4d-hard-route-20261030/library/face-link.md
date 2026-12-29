# The sign after integrating one link in the Wilson measure

OpenAI Codex, research following c9da50251, 2026-12-29.
Finite-volume calculation by hand with partial Lean verification.
The infrared sign in [the edge test](face-sign.md) stays open.

## 1. Results

Use the ordinary periodic four-dimensional fundamental SU(2)
Wilson probability on a cube of side L in lattice units,
\(N=L^4,\ L\ge8\), with action
\(\beta S=\beta\sum_f(1-\Re\operatorname{tr}(U_f)/2)\) over
unoriented elementary faces. Put \(M=P_{02}+P_{03}-P_{12}-P_{13}\)
using the four incident faces per plane as in the edge test.
All displacements y here are **in lattice steps**, with distance
to zero measured by the torus sup norm. Let \(|y|_\infty>6\).
I get the following bounds with positive numerical constants.

1. A replacement G in §2 gives exactly the same separated
   expectation \(\mathbf E M_x M_{x+y}=\mathbf E G_x G_{x+y}\).
   This uses the full Wilson weight.
2. At large \(\beta\) with \(\log\beta\le L\), for either sign
   \(\epsilon=\pm1\), with probability at least p,
   \[
         \epsilon M_x M_{x+y}\ge b/\beta^2,\qquad
         \epsilon G_x G_{x+y}\ge b/\beta^2                        \tag{1}
   \]
   simultaneously. In particular the positive and negative parts
   have expectations of order **at least** \(\beta^{-2}\)
   independently of the distance. The variance of either product
   is at least \(p b^2/\beta^4\), by choosing the sign opposite
   to its mean. This strengthens a pointwise obstruction.
3. When also \(|2y|_\infty>6\), for any deterministic real weights
   \(a_x\) with \(\sum_x a_x=1\), at **all** \(\beta\ge0\),
   \[
        \operatorname{Var}\!\left(\sum_x a_x M_x M_{x+y}\right)
                        \ \ge\ \frac{c}{N(1+\beta)^4}.             \tag{2}
   \]
   Here only the bare mark is used. This is a bound for one draw
   of the entire lattice. It also covers signed weights. It says
   nothing about arbitrary nonlinear estimators or a method
   conditioning on a whole separating surface. The proof gives a
   modified estimator with the same expectation and a guaranteed
   **reduction** in variance at least as large as the right side.

Both separation conditions are automatic on sufficiently late
straight cubes for each fixed nonzero physical displacement in
the edge test, taking the period large first in the tail
quantifiers. These statements address the cancellations in a
direct attack. The variance of a measured product is a different
quantity from the desired two-point expectation.

## 2. Exact replacement

Identify SU(2) with unit quaternions, Haar with uniform probability
on the unit sphere in four real dimensions. Write \(u\cdot v\)
for the scalar part of \(u v^{-1}\). At x take one oriented
link u along \(\pm b,\ b=2,3\). For \(i=0,1\), and also for
the remaining axis r, let \(S_i\) be the sum of the two unit
three-link paths between the same endpoints through the two
sides along axis i. Put
\[
 T=S_0+S_1+S_r,\quad \Delta=S_1-S_0,\quad R=|T| .
\]
Each plaquette price touching this link is \(1-u\cdot v\) for
its three-link path v. Each marked face occurs once in the sum
over the four signed links, so
\(M_x=\frac14\sum_u u\cdot\Delta\). Conditioning on every
other link leaves density proportional to \(e^{\beta u\cdot T}\)
relative to Haar, also for a reversed link. Thus put
\[
 h_\beta(R)=\frac1R
   \frac{\int v_1 e^{\beta R v_1}\,dv}{\int e^{\beta R v_1}\,dv},
 \qquad
 G_x=\frac14\sum_u h_\beta(R)\, T\cdot\Delta .                     \tag{3}
\]
At \(R=0\) take the summand zero. For each summand, reflection
of the component perpendicular to T shows its conditional mean
is the term in (3) with the same factor \(1/4\). In coordinates
\(g=u\cdot T,\ f=u\cdot\Delta\) this fixes g and replaces f by
\(2g(T\cdot\Delta)/R^2-f\). At a distant site neither the
original nor the new mark involves that link. Hence replace
the summands first at one end and then at the other, by conditional
expectation. No joint conditional independence of the four links
at x is used.

For \(3\le R\le6\) and all sufficiently large \(\beta\),
\(1/12\le h_\beta(R)\le1/3\). To see the lower bound, compare
the cap \(g\ge3R/4\) of fixed positive Haar measure with all
\(g<5R/8\) when integrating \((g-R/2)e^{\beta g}\).
The former contributes at least \((R/4)e^{3\beta R/4}\)
times the cap measure. Negative contributions are bounded in
magnitude by \(2R e^{5\beta R/8}\), so the tilted mean of g
is at least \(R/2\). The upper bound follows from \(g\le R\).

The contrast in (3) is gauge invariant and has a simple sign
rule. Write \(u_i\) for the squared distance between the two
paths in \(S_i\), and \(w_i\) for the sum of the four squared
distances between a path in \(S_i\) and one in \(S_r\). Then
\[
     T\cdot\Delta=u_0-u_1+(w_0-w_1)/2 .                           \tag{4}
\]
Indeed \(|S_i|^2=4-u_i,\ S_i\cdot S_r=4-w_i/2\). A second
expression is \(|S_1+S_r/2|^2-|S_0+S_r/2|^2\).
The positive tilt factor does not fix this difference.

## 3. Uniform local control

Here is the probability input for (1). Write \(Z_\beta\) for
the integral of \(e^{-\beta S}\) against product Haar probability.
For a constant C, uniformly at \(\beta\ge2\),
\[
 \begin{split}
 \log Z_\beta&\ge-CN-\tfrac32(3N+1)\log\beta,\\
 \log Z_{\beta/2}&\le CN-\tfrac32(3N-3L^3)\log\beta .               \tag{5}
 \end{split}
\]
For the first inequality condition on a spanning tree and make its
links one by gauge transformation. Choose the gauge recursively from
the root. The other \(3N+1\) links remain independent Haar under
the reference measure since their left and right multipliers
are fixed by the tree. Require each within Euclidean chord
\(\beta^{-1/2}\) of one, at probability at least
\(c_0\beta^{-3/2}\) per link by the ordinary sphere volume element.
The chord of a product from one is at most the sum of the chords.
The face price is half its squared chord, so the total exponent
cost is at most \(48N\).

For the second inequality retain only temporal faces between times
0 and \(L-1\), deleting the wrap. All omitted prices are nonnegative.
Fix every temporal link under the reference law. At each spatial
bond the remaining factors couple a chain of L spatial links.
Integrate inward from an endpoint. Each of the \(3(L-1)L^3\)
steps gives the same integral by Haar invariance, bounded by
\(C_0\beta^{-3/2}\). Indeed the scalar component \(z\) of a Haar
quaternion has density proportional to \(\sqrt{1-z^2}\,dz\)
by slicing the sphere. Put \(v=1-z\) and bound the resulting
integral by a constant times
\(\int_0^\infty v^{1/2}e^{-\beta v/2}dv\). This proves (5).

Consequently when \(L\ge\log\beta\),
\(\log(Z_{\beta/2}/Z_\beta)\le KN\) with \(K=2C+6>0\).
By Jensen on the Wilson probability,
\(\mathbf E_\beta S\le 2KN/\beta\).
By translation and axis symmetry each of the \(6N\) face prices
has expectation at most \(K/(3\beta)\). This step uses no
fixed-volume Laplace asymptotic.

## 4. Forcing either sign

Set \(\delta^2=80K/\beta\). For the two marks take all the
plaquettes incident on their eight signed links and on two
additional links to be specified. There are at most 60 faces.
The expected sum of their squared chords is at most \(40K/\beta\).
Thus with probability at least one half every such chord is at
most \(\delta\). Use this good event and take \(\beta\) large
enough that \(22\delta\le 3\) and §2's cap estimate holds.

At each site z select the positive 2-link based at \(z+e_0\)
to force a positive mark, or at \(z+e_1\) to force a negative
one. Multiply that link on the left by a fixed unit quaternion
of chord \(16\delta\) from one. This preserves product Haar.
The two choices at the two sites can be made independently.
Each move changes only one marked face at its site, in the
desired plane. Its new chord is at least \(15\delta\) by the
reverse triangle inequality and invariance of distance under
multiplication and inversion. Each of the eight opposing faces
has chord at most \(\delta\). Thus the signed M is at least
\((15^2-8)\delta^2/8>4\delta^2\).

For G consider the positive case. Only the \(+2\) summand at z
uses the changed link, on the \(+0\) side of its \(S_0\).
The other signed 2-link has its parallel edges on the other side
of z along axis 2. A 3-link's staples use 2-links only at its
own endpoints or one 2-step back from them. This also shows that
none of the other three summands changes. Before the move each
path lies within \(\delta\) of the corresponding center link u.
Afterwards all \(R\ge6-22\delta\), by comparison with \(6u\).
In the changed term the path distances to the other five are
at least \(14\delta\). Thus in (4)
\[
 u_0\ge14^2\delta^2,\quad w_0\ge2\cdot14^2\delta^2,\quad
 u_1\le4\delta^2,\quad w_1\le16\delta^2 .
\]
The contrast is at least \(380\delta^2\), giving at least
\(31\delta^2\) after the tilt factor. In every unchanged term the
contrast has absolute value at most \(12\delta^2\), so its
weighted absolute value is at most \(4\delta^2\). The signed G
is therefore at least \(4\delta^2\). Exchanging axes gives the
negative case. In particular the local choice works simultaneously
for the two measurements.

At most 12 prices in the action have changed. Their new chords
are at most \(17\delta\), so the new Wilson weight is at least
the old weight times \(\exp(-1734\beta\delta^2)\).
Integrate on the good event and change variables. This gives (1)
with \(p=\exp(-1734\cdot80K)/2\) and \(b=16(80K)^2\).
The very small constant is used only for uniformity.

## 5. A projection that survives translation averaging

First consider **any** link conditioned on all the other links.
For any fixed unit vector v the conditional variance of \(u\cdot v\)
is at least \(b_0/(1+\beta)^2\) with \(b_0>0\) numerical.
Choose the polar axis along the total staple T (arbitrary at zero),
write \(z\) for the axial coordinate, \(\lambda=\beta R\le6\beta\)
and \(d=(1+\lambda)^{-1}\). Then \(s=1-z\) has density
proportional to
\(\sqrt{s(2-s)}e^{-\lambda s}\) on \([0,2]\).
Its normalizer is at most \(C d^{3/2}\), by bounding by a
constant when \(\lambda\le1\) and using the half-line integral
in §3 otherwise. Both intervals \([d/4,d/2]\) and
\([3d/4,d]\) have probability bounded below uniformly, since
there the integrand is at least \(\sqrt{d/4}/e\).
Whichever side of their mid-gap the mean occupies, the other
interval costs at least \((d/8)^2\) times its probability in
the variance. The three transverse variances all equal
\(\mathbf E[s(2-s)]/3\), at least a constant times d by the
same intervals. All off-diagonal covariances vanish by reflection.
This proves the claim. Denote this lower bound by b.

For each x select the two parallel positive 2-links at
\[
             x+e_0,\qquad x+y-e_0.                               \tag{6}
\]
Conditional on the rest these links are independent because no
face contains both. Use the \(02\) face at x for the first
and the \(02\) face at \(x+y-e_0\) for the second, taking the
base to be the lower corner. Let \(U_x,W_x\) denote their
normalized real traces. Each is a unit linear coordinate of its
selected link given the rest. Center each by **its own**
conditional mean and let \(T_x\) be the product of the centered
coordinates. These variables are continuous by the compact
integral formula with strictly positive normalizers. In particular
\(\mathbf E T_x=0,\ \mathbf E T_x^2\ge b^2\).

Write \(F=\sum_z a_z M_z M_{z+y}\). I claim that for any real m
\[
      \mathbf E[(F-m)T_x]
         =\frac{a_x+a_{x+e_2}}{16}\mathbf E T_x^2 .                \tag{7}
\]
Only terms involving both links can contribute. A mark containing
a 2-link with base h must be centered at
\(h+\eta e_2+v,\ \eta=0,1,\ v\in\{0,\pm e_0,\pm e_1\}\).
A single mark cannot contain both selected links by the distance
assumption. Reversed placement in the two marks is impossible
by the assumption on \(2y\). For the indicated placement the
center z lies in the intersection of those two lists after
subtracting y from the second. The first list needs displacement
\(-e_0\) and the second \(+e_0\) for their 0-coordinates to
agree. This leaves exactly \(z=x,x+e_2\), with **the same two
faces** in both cases. Each of the two traces occurs with
coefficient \(-1/4\). Multiplying the centered coefficients and
integrating the two independent links proves (7).

Group the sites by coloring a graph. Two distinct sites conflict
if some link of (6) at one site equals or shares a face with
one at the other site. Each parallel link has at most seven
choices of equal or neighboring parallel link. Each such choice
has two possible preimages among the sites by (6). With two links
at x this gives at most 28 sites **including x**. Greedy
coloring thus uses at most 28 colors. Within a color the \(T_x\)
are mutually orthogonal in the Wilson law. Indeed \(T_{x'}\)
depends only on its two links and the faces touching them, so
it is constant in x's chosen links whenever the two sites do
not conflict. Apply the squared norm projection inequality with
(7) to the color carrying at least \(1/28\) of the total weight
\(\sum_x(a_x+a_{x+e_2})^2\). It follows that
\[
 \mathbf E[(F-m)^2]\ \ge\
    \frac{b^2}{28\cdot256}\sum_x(a_x+a_{x+e_2})^2
           \ \ge\ \frac{4b^2}{28\cdot256\,N} .
\]
The final inequality follows by Schwarz and \(\sum a_x=1\).
Taking \(m=\mathbf E F\) proves (2).

There is a constructive payoff. For any color I subtract
\(\sum_{x\in I}(a_x+a_{x+e_2})T_x/16\) from F. The expectation
is unchanged. On expanding the centered square, (7) and orthogonality
give an **exact** variance reduction
\(\sum_{x\in I}(a_x+a_{x+e_2})^2\mathbf E T_x^2/256\).
The color with largest squared coefficient weight can be chosen
from the geometry and the deterministic weights alone. Alternatively
average the corrected estimators over all 28 colors, including
empty ones. The resulting translation-covariant correction for
uniform weights is
\[
                 F-\frac1{224N}\sum_x T_x .
\]
Convexity of the square gives at least the right side of (2) as
a reduction for this average as well. Each center used in \(T_x\)
is known from the finite one-link integral (3), substituting
the path of the selected face for \(\Delta\). No correlator
or mass is needed to set a coefficient. This does not estimate
the fraction of variance remaining.

## 6. What survives the checks

[FaceLink](../lean/heat/FaceLink.lean) checks the integral symmetry,
the cap and path estimates, the four-term comparison and the
measure change inequality. [FacePrice](../lean/heat/FacePrice.lean)
checks the volume arithmetic, a tangent proof of the entropy step
and the large good set estimate. [FaceVariance](../lean/heat/FaceVariance.lean)
checks the two-interval estimate, the mixed coefficient, and
the exact subtraction identity with its squared coefficient. The sphere
and lattice constructions, partition integral bounds, geometry of
the rotations, conditional moment identities, incidence count
and coloring are hand proofs. These Lean files do not instantiate
the whole lattice or prove a mass gap.

**Failure of the proposed sign argument.** Even after the exact
replacement the product has both signs with nonvanishing
probability on the scale of (1). Taking absolute values in the
sum of the two signed contributions loses the information being
sought. A proof still needs an inequality between their **integrals**
at the separated placements in the edge test. Neither a bound on
the fluctuations nor a positive conditional tilt provides that
ordering. In particular (1) and (2) are compatible with an
exponentially small signed mean.

## No-Go Discipline Gate

This is partial progress on the sign. I make no general impossibility
claim about the Wilson law. The positive results here are (1), (2)
and the exact subtraction. No negative-claim PR or certification
is proposed.

**N1. Scope of attempts.** The following are distinct mechanisms
tried on the path from the action to the gap. They are not five
independent proofs about one sign.

| Status | Attempt | Limit found |
|---|---|---|
| ATTEMPTED | Use a pointwise inequality on the bare plaquette product. | Local rotations give both signs in §4. |
| ATTEMPTED | Remove a link in each term and use a positive tilted Haar coefficient. | Equation (4) leaves a contrast with both signs, quantified in §4. |
| ATTEMPTED | Remove fluctuations by taking an arbitrary weighted average over translations. | Equation (7) leaves a nonzero projection. The improved nonlinear estimator is outside (2). |
| ATTEMPTED | Use positivity of the two spectral columns to force the angular sign. | The homogeneous tensor control in [§6](face-sign.md#L252) gives adverse signs. |
| ATTEMPTED | Use the positive wall norm of a one-step spatial curl. | [The wall calculation](wall-step.md#L242) recovers a limit under analytic inputs. It does not supply the decay of that limit. |

**N2. Dependencies.** For the finite bounds the inputs are the
action, geometry, coupling and size ranges in §1. No independent
count of missing physical conditions is asserted. For the
classification below take the joint physical matching, spectral
formulas and threshold comparison as premises in a nontrivial
single phase with nonzero V and physical spectral inclusion.

| Comparison under these premises | Forward | Reverse |
|---|---|---|
| Passing (1) of the edge note and a physical gap | Yes by (3) there | Yes for some d by spectral inclusion and §4 there |
| Passing the fixed sign frequency test and a gap | Yes with the charge hypotheses | Yes since an edge gives \(D/V\ge mt\), and \(D\le30P\) by the table |
| Small one-step curl lists and a gap | Yes with the wall and charge inputs | Yes under (1) of the wall note by exponential heat decay |

In the second reverse implication use \(722G=72P+19Z-631V\).
Thus the tests are alternatives at target strength under these
hypotheses. This reasoning does not identify separate limits or
give uniformity across phases. Implications between the physical
matching and charge constructions themselves are unresolved here.

**N3. Assumptions.** The phrase scan of the three notes found
no implicit convention of the kinds in the checklist. The sphere
normalization uses the fundamental representation specifically,
the tree argument uses periodic finite cubes and the tilt uses
positive coupling. No extension of the finite estimates to
arbitrary groups is claimed.

**N4. Residuals.** No prior negative witness is used to infer
(1) or (2).

| Comparison | Prior object | Present object | Exact match |
|---|---|---|---|
| [2733 §11](astra63-angular-persistence.md#L668) | Spatially projected odd stress | Even diagonal face pair | No |
| [Short-step §6.1](gap-short-step-variance-fable.md#L406) | Conditional variance under a block map | Variance of a translated product | No |

**N5. Resolution.** The sphere calculation is per link. The
small-motion proof is on two site neighborhoods, with a global
probability lower bound. Equation (2) is for translation averages
on the whole periodic lattice. Mode-by-mode sign bounds and
arbitrary block estimators have not been tested. There is no
numerical runner or five-resolution execution certificate.

**N6. Reframing.** A common real scaling drops from the sign by
(2) of the edge note. This retires a normalization issue conditional
on product matching. Reversing which axes are named 0 and 1
flips both marks and leaves their product unchanged. I rely on
no proposed new physical axiom and make no registry exclusion.

**N7. Strong counter-route.** A critic could condition on two
whole time walls as in [2733 (21)](astra63-angular-persistence.md#L53).
The selected independent link fluctuations can then disappear
on averaging over each open arm. For equal heights about a time
wall, let p be the prediction of M in one arm. The remaining
expectation is the inner product of p with its spatial translate.
A sufficient bound is
\(\|p-U p\|^2\le 2\|p\|^2\) at the specified shifts. The local
variance estimates leave exactly that comparison open. A
bound sensitive to the distribution of spatial frequencies
in p could supply it.

**N8. Similar prior work.** Searched the 227 distinct local git
blobs for the 232 tracked loop ledgers at this revision for
plaquette sign or pair, translation averaging, conditional or
two-link variance and mass gap. The native Wilson second-order
ledger disclaims a mass gap result. No retirement is inferred.
The block variance comparison cited in N4 does suggest an
explicit correction, which §5 implements. The docs working tree
here is sparse. No claim of a complete search of other branches
or PRs.

**Disposition.** Partial attempt. The packet for a general
negative claim would fail the same-residual requirement in N1,
the execution certificate in N5 and the open counter-route in
N7. The two finite lower bounds and their stated domains are
the claims for review.

### Test of the wall comparison

I tried the second spatial moment in N7. In the vacuum
representation take time along 0, separation t in time and
spatial displacement z. Use the real heat vector p of the
even diagonal after propagation by \(t/2\). Write \(\nu_t\)
for its positive spatial spectral measure, of total mass P(t).
The estimate from \(\cos u\ge1-u^2/2\) gives
\[
 B_{\rm cont}(t,z)\ge P(t)-\tfrac12\int(z\cdot k)^2d\nu_t(k).
\]
Its right side is strictly negative on the two rays of interest
whenever \(P(t)>0\). This calculation needs just the separated
formula (5) of the edge note and the ordinary heat moments.

In fact take \(z=h e_1\). Then \(w=1\) in that formula and
\(1-x^2=4t^2h^2/(t^2+h^2)^2\). The rotated pair is
\[
 P(r)-\frac{4t^2h^2}{(t^2+h^2)^2}\,[P(r)+V(r)],\qquad
 r=\sqrt{t^2+h^2}.
\]
Differentiating twice at zero gives
\(t^2\int k_1^2 d\nu_t=-tP'(t)+8(P(t)+V(t))\ge8P(t)\)
by heat monotonicity. Cross moments vanish by spatial flips.
Consequently the proposed lower estimate is at most
\((1-4z_1^2/t^2)P(t)\). The ratio \(|z_1|/t\) is \(5/7\)
on the fixed ray and \((j-1)/(j+1)>1/2\) for \(j>3\) on
the moving ray. The second moment therefore cannot certify
the sign with this cosine minorant, even for a massive spectrum.
This is a hand check of this particular minorant. The actual
oscillatory integral and estimates retaining more than a quadratic
moment remain open.
