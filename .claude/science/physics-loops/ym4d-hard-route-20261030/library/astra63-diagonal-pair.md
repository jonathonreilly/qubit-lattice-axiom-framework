# From a parallel session (branch astra/mass-gap-mini, 80d4eb3fe): one pair on a lattice diagonal tests the gap

gpt-6.3-astra, 29 December 2026. Written by the author, NOT CHECKED by another model; numerical implications in Lean there. This is the whole file; its relative links point into that branch.

# One undifferenced stress pair on a lattice diagonal

OpenAI Codex, 2026-12-29. Conditional result for the full positive
energy spectrum, with [Lean proofs](../lean/heat/StressCharge.lean)
of the numerical implications. The dynamical estimate in §5 is open.

## 1. A single measurement

Use the diagonal entries of one implementing Euclidean stress \(J\),
in order \(00,11,22,33\). Take the ordinary pair, without inserting
a reflection sign, of these two fixed integer combinations
\[
 X=(2,-1,1,-2)\cdot J,\qquad Y=(-5,-3,5,-1)\cdot J,\qquad
 H(r)=\langle X(0)Y(r(e_0+e_1)/\sqrt2)\rangle .
\]
Put \(R_j=2^j\) in fixed physical units, and \(v_j=R_j^8 H(R_j)\).
Assume the stress and charge inputs below. The test on the physical
readings is
\[
 \exists k\in\mathbb N,\ k\ge1,\quad
 \forall\epsilon>0\quad\text{for arbitrarily large }n,\quad
 n\le k\,\#\{0\le j<n:v_j\le\epsilon\}.                         \tag{1}
\]
This implies a positive finite gap in the one phase. Applied to
the ordinary mixture, it implies a gap almost everywhere under
phase-wise inputs. Individual phases can have different constants.
In a gapped phase \(v_j\to0\) by the spectral theorem, so (1) also
holds there. The mixture conclusion gives no uniform lower bound.

The key is an identity for the *same* squared spatial curl used in
[AT](../ym4d-fresh-attack-b-astra63/build.md#L4123).
With \(J_i\) the physical momentum density, set
\[
 Q(t)=\|e^{-t H_{\rm phys}/2}
                   (\partial_1 J_2-\partial_2 J_1)(0)\Omega\|^2 .
\]
I obtain
\[
                         H(r)=r^2 Q(r) .                           \tag{2}
\]
There is no derivative or position integral in the experiment.
\(X\) has mean zero in every rotation-invariant phase. Thus (2)
commutes with mixing, even if the means of \(Y\) vary. The signal
is nonnegative and sees only spin two. There is no absolute value
inside the measured pair. Both facts matter for the proof.

## 2. The contraction

Assume the conserved positive shell representation of
[AU.1](../ym4d-fresh-attack-b-astra63/build.md#L4185), finite heat
moments, and the separated stress continuation and Euclidean
covariance used in [2733 (32)](astra63-angular-persistence.md#L239).
Use its notation \(A,L,T\) for the axial centered time-time,
time-trace and trace-trace covariances, \(V\) for the **reflected**
square of \(2J_{01}\), and \(Z\) for that of \(J_{22}-J_{33}\).
These are at separation \(r e_0\). Write \(\Theta=\operatorname{tr} J\).

In the orthonormal frame with initial axes \((e_0+e_1)/\sqrt2\)
and \((e_0-e_1)/\sqrt2\), a diagonal mark \((a,b,c,d)\) has time
coefficient \(u=(a+b)/2\), off-diagonal coefficient \(a-b\) on
\(J_{01}\), and spatial coefficients \((u,c,d)\). Its rotational
scalar part is \((u-x)J_{00}+x\Theta\), with \(x=(u+c+d)/3\).
The three pieces are orthogonal under the axial pair by rotations.
The odd pair costs \(-V/4\) times the product of the off-diagonal
coefficients. On traceless spatial diagonals the covariance is
\(Z/2\) times the dot product by permutation symmetry.

For \(X,Y\) the scalar parts are \(2J_{00}/3-\Theta/6\) and
\(-4J_{00}\), the off-diagonal coefficients are 3 and \(-2\),
and the spatial traceless vectors are \((2/3,7/6,-11/6)\) and
\((-4,5,-1)\) with dot product 5. Therefore
\[
                    6H=15Z+9V-16A+4L.                            \tag{3}
\]
Centering does not change the left side. On the right, even adding
a constant multiple of the metric cancels in the time and trace terms
when using uncentered pairs of a rotation-invariant state.

Write \(s=m^2,\ q=|\mathbf p|^2=E^2-s\). Suppress the heat and
the measure \(d^3\mathbf p\,d\rho_i(s)/(2E)\) in each column.
The angular averages in (32) give
\[
\begin{array}{c|cc}
     &0&2\\\hline
 A&q^2&2q^2/3\\
 L&-3sq&0\\
 V&4(q^2+sq)/3&(8q^2+20sq)/9\\
 Z&4q^2/15&2s^2+4sq/3+8q^2/45\\
 H&0&5s^2+20sq/3
\end{array}
\]
The longitudinal null column also cancels. For \(Q\) the tensor
entry is \(sq^2/3\), since summing three curl squares multiplies
the two transverse momentum-density entries \(sq/2\) each by q,
then one divides by three. There is no scalar contribution. Use
\(2\pi\sqrt q\,dE\) for the radial measure. Twice integrating by
parts from \(E=\sqrt s\) to infinity gives (2), since
\[
 \tfrac{s}{3}\partial_E^2 q^{5/2}
              =\sqrt q\,(5s^2+20sq/3).
\]
The lower boundary terms vanish through the first derivative and
the heat kills the upper ones. Both sides are positive shell integrals.
This uses precisely the radial computation of
[2733 §8](astra63-angular-persistence.md#L541), which there also
gives an alternative using a time derivative of \(V\).

**Separate calculation.** [cross_pair.py](heat-check/cross_pair.py)
rotates the actual two matrices. It contracts both projectors before
averaging, using \(D=(-E,i\mathbf p)\) and \(DD^\top-sI\).
It integrates degree at most four on the sphere by the six axes
with total weight \(2/5\) and eight cube corners with \(3/5\).
Sign symmetry removes odd monomials, second moments are \(1/3\),
and fourth moments \(1/5,1/15\), so the rule is exact here.
The output before using \(q=E^2-s\) in reverse is zero in spin
zero and \((20E^2s-5s^2)/3\) in spin two. It also differentiates
the radial factor symbolically.

## 3. A finite criterion

Take an energy set with a positive excitation. Use the nonnegative,
nonincreasing heat \(Q\), and the increasing nonnegative corner
\(N(u)\), maximum over the three spatial curls compressed to energies
through u on the curl cyclic space. The output concerns the **full**
energy set through this hypothesis
\[
 N(u)=0\ \Longrightarrow\ E\ge u/2
                  \quad\text{for every positive energy }E.       \tag{4}
\]
For the physical interpretation this uses [AT.1](../ym4d-fresh-attack-b-astra63/build.md#L4125)
including the local translation law on the word domain, the cone,
cyclicity and the commutator support argument. The compression
includes the vacuum, so its vanishing excludes the curl vacuum
spectrum below \(u\). Equation (4) is an input to Lean.

For a sufficiently large integer D use positive constants \(B,C\),
independent of j. The exact remaining assumptions are as follows.
Use \(t^{2D}Q(t)\le B\) for \(0<t\le1\), from polynomial growth.
For \(R=R_j\), put
\[
 \alpha_j=R^5\sup_{u>0}\frac{N(u)}{(1+Ru)^D},\qquad
 x_i=R^5N((1+2^{-i})/(2R)).
\]
The numerical theorem needs only nonnegative \(\alpha_j\) with
\[
 \begin{split}
 x_0&\le 2^D\alpha_j,\\
 x_{i+1}&\le C4^{5i}\left(x_i^2+4^{-12i}\alpha_j^2\right),\\
 R^{10}Q(t)&\le W\max(1,R/t)^{2D}\ \text{for all }t>0
        \quad\Longrightarrow\quad\alpha_j^2\le C W
                                     \quad(W\ge0).
 \end{split}                                                      \tag{5}
\]
The second uses [AT.2](../ym4d-fresh-attack-b-astra63/build.md#L4145)
with at least 48 integrations by parts and more than \(2D+24\).
The last uses [AP.5](../ym4d-fresh-attack-b-astra63/build.md#L3947)
on the curl cyclic space. The squared vacuum norm through energy u
is at most \(e Q(1/u)\) by rotations and heat on that interval.
Use \(\max(1,Ru)\le1+Ru\) and increase C for the squared comparison.
I take the underlying locality, smooth domains, corner growth, local
rotation implementation, clustering and preparation estimates there
as hypotheses. They have not been verified for a Yang–Mills
construction in this proof.

Let
\[
 a=\frac{2^D}{C4^6(2^{2D}+1)},\qquad b=\frac{a^2}{C},\qquad
 h_n=\#\{0\le j<n:v_j\le b/2^{10}\}.
\]
Then
\[
 \boxed{\,2^{10n}B\le 2^{2D h_n}b
     \quad\Longrightarrow\quad
       E\ge1/(4\cdot 2^n)\quad\text{for all positive energies }E\, .\,} \tag{6}
\]
No numerical values for the physical \(C,B\) are claimed.

First, if \(\alpha_j\le a\), induction in (5) gives
\(x_i\le2^D\alpha_j4^{-6i}\).
Indeed the next cost is at most
\(C(2^{2D}+1)\alpha_j^2 4^{-7i}\). Monotonicity yields
\(N(1/(2R_j))=0\). Now use (4).

To bound all t from point samples set
\[
 W_0=B,\qquad W_{j+1}=\max(2^{10-2D} W_j,2^{10}v_j).
\]
This gives the premise in the last line of (5) with \(W=W_j\).
At zero use the short-time bound and monotonicity after unit time.
In a doubling split at \(t=R_j\). For earlier times the old cost
multiplies by \(2^{10-2D}\). At later times use \(Q(t)\le Q(R_j)\)
and \(v_j=R_j^{10}Q(R_j)\).

Suppose some positive energy is below \(1/(4\cdot2^n)\).
Then every \(j\le n\) has \(\alpha_j>a\), so \(W_j>b\).
At a small reading \(v_j\le b/2^{10}\) with \(j<n\), the first
entry of the maximum must win. At other readings monotonicity and
the preceding majorant imply \(W_{j+1}\le 2^{10}W_j\).
Multiplication gives \(2^{2D h_n}W_n\le 2^{10n}B\), contradicting
(6)'s premise. This proves (6). For (1) take \(D\ge10k\) large
enough for (5), then choose the tolerance \(b/2^{10}\). Along
the lists in (1), \(2D h_n\ge20n\), proving the criterion.

## 4. Transfer to a probability mixture

This adapts the frequency conclusion of [AW.5](../ym4d-fresh-attack-b-astra63/build.md#L4386).
The finite proof uses only the charge recurrence, a short-time
bound, positivity and monotonicity. It does not assume the geometry
of any low-mass window or a lower estimate for \(Q\) in advance.

Take the probability integral of \(v_j\) before doing the count in
(1). Require each phase's readings to be measurable and integrable
in the phase variable. Fix \(\epsilon>0\), a minimum length m and
consider the set of phases for which **no** list of length \(n\ge m\)
passes with tolerance \(\epsilon\) and denominator \(2k\). Suppose
this set has outer probability \(p>0\). Use a mixed successful
list of length \(n>m\) at tolerance \(p\epsilon/4\) and let I be
its successful indices. Then \(n\le k|I|\). On each phase of
the failure set, fewer than half the indices in I can have
\(v_j\le\epsilon\). Hence \(\sum_{j\in I}v_j\ge |I|\epsilon/2\)
on a measurable superset of probability at least p, namely this
sum's upper level set. Its integral is at most \(p|I|\epsilon/4\),
a contradiction. Intersect over m and \(\epsilon=1,1/2,1/3,\ldots\).
Now apply (6) separately almost everywhere, using any available
\(D\ge20k\) there. No simultaneous choice of uniform physical
constants is needed.

## 5. On the ordinary periodic Wilson law

The desired estimate is (1) for this specific limit. At each fixed
physical list use the same implementing diagonal stress labels in
the prescribed family. On a torus of even side \(2M\), mesh
\(\epsilon_{\rm lat}\), place them at \(\pm(l,l,0,0)\), rounding
\(l\) from \(R_j/(2\sqrt2\epsilon_{\rm lat})\). Use a sufficiently
large physical period for each finite list. Take the prescribed
separated mesh and then volume limits before testing the smallness
or increasing n. For a sequence of upper estimates in this order an
additive error tending to zero at each fixed list is harmless.
The two-point convergence, matching including the trace, and
validity of (4),(5) are separate physical obligations. Using a
finite plaquette stencil in their place requires a proof of matching.
The one-field result in the installed scalar fixture does not by
itself supply these stress labels.

Here is a finite action calculation for real, gauge-invariant local
diagonal marks with the signed coordinate symmetries of a tensor.
It applies, for example, to coordinate-symmetric combinations of
Wilson clovers at the indicated sites. The bulk weighting remains
the ordinary Wilson measure throughout. Define
\[
 U=(J_{00}+J_{11}-J_{22}-J_{33})/2,\qquad O=J_{00}-J_{11},
       \qquad S=J_{22}-J_{33}.
\]
Now \(X=U+3O/2+3S/2,\ Y=-6U-\Theta-O+3S\).
Interchange \(0,1\) and separately \(2,3\). These operations
preserve the sites and kill all cross terms except \(U\Theta\).
Writing \([A,B]\) for the ordinary pair at these two sites, the
identity before taking any limit is
\[
 [X,Y]=-\tfrac32[O,O]+\tfrac92[S,S]-6[U,U]-[U,\Theta].            \tag{7}
\]

### The far wall has a shift

In the original cube take layers \(h=x_0+x_1\bmod 2M\), with
walls 0 and M, and assume \(M\ge4\). Reflection
\(\sigma(x_0,x_1)=(-x_1,-x_0)\) exchanges the two open arms.
It fixes the near wall but shifts every site of the far wall by
\((M,M)\). This is why simply inserting diagonal reflection
positivity at finite straight periods is unsafe. Compare
[LXXV.1](../ym4d-method-transfer-astra63/transfer.md#L11299)
and the different period geometry of
[LXXXIII.1](../ym4d-method-transfer-astra63/transfer.md#L11922).

For the fundamental SU(2) action, expose the spectator links in both
walls. A plaquette meeting both open arms has axes 0,1 with two
opposite vertices on a wall. Join these two vertices in direction
\(e_0-e_1\) by each of the two length-two paths. In SU(2) unit
quaternions their transporters \(a,b\) satisfy
\(\operatorname{ReTr}(ab^{-1})/2=a\cdot b\). Thus its Boltzmann
weight has a positive factorization with an independent standard
four-dimensional Gaussian z before weighting,
\[
 e^{-\beta(1-a\cdot b)}
      =\int e^{\sqrt{\beta} z\cdot a-\beta}
              e^{\sqrt{\beta} z\cdot b-\beta}\,d\gamma(z).
\]
This follows by the Gaussian moment generating formula and
\(|a|=|b|=1\). Expose these auxiliary variables as well. All
remaining factors are now in one arm or in the walls. Conditional
on the exposed data D in the **weighted** joint law, the open arms
are independent. Integrating out the Gaussian variables restores
the original action exactly. The construction does not alter the
physical field content.

Let \(\tau\) on D be the identity on the near data and the above
shift on the far data. The orientation \(e_0-e_1\) is fixed by the
linear part of \(\sigma\), so the crossing paths swap and the
Gaussian variables need just this permutation. The wall law is
\(\tau\)-invariant and \(\tau^2=1\). For marks supported within
their arms put \(p_A(D)=\mathbf E[A(l,l,0,0)\mid D]\). Reflection
and conditional multiplication give
\[
 [A,B]=s_A\mathbf E[p_A(\tau D)p_B(D)],\qquad
 s_O=-1,\quad s_U=s_S=s_\Theta=1.
\]
Define \(p_A^\pm=(p_A\pm p_A\circ\tau)/2\) and
\[
 {\cal J}(p)=\tfrac32\|p_O\|^2+\tfrac92\|p_S\|^2
       -6\|p_U\|^2-\langle p_U,p_\Theta\rangle
\]
in the real \(L^2\) of the walls. Orthogonality of the two parities
turns (7) into the exact expression
\[
                          [X,Y]={\cal J}(p^+)-{\cal J}(p^-).       \tag{8}
\]
In particular the proof has no step discarding the odd far-wall
part or asserting positivity of (7) at finite cutoff.

This displays the missing estimate on the action itself if using
a matched symmetric realization. The contribution of the normalized
difference in (8) needs to be arbitrarily small with the frequency
in (1). Separate contraction or positivity does not do this. Even
at the level of arbitrary even wall predictions the form \({\cal J}\)
has either sign by retaining only S or only U. Moreover in the
homogeneous Maxwell spin-two control \(d\rho_2(s)=c\,ds,\ c>0\),
the tensor kernel and scaling give \(v_j\) a strictly positive
constant for every j. This passes all shell positivity and rotation
identities above and fails (1). It tests the inference from those
identities, without identifying a Wilson continuum phase.

There is also a separate control **of the numerical hypotheses**
in [StressControl.lean](../lean/heat/StressControl.lean). Give the
energy set all nonnegative reals, take \(Q(t)=1/t^{10}\),
\(N(u)=u^5\), \(B=1,\ C=1024,\ \alpha_j=1\) for every \(D\ge5\).
Here the \(\alpha_j\)'s are admissible bounds in (5), with no
requirement to be the least bounds. Then \(1/32\le x_i\le1\) for
all i and j, so the recurrence holds even by its first term. At
\(t=R_j\) the premise of the comparison forces \(W\ge1\).
The corner never vanishes at a positive cut, so (4) holds too.
Nonetheless every \(v_j=1\), (1) fails for every k, and the
spectrum is gapless. This isolates the missing dynamical input
even when all the numerical estimates in the Lean implication hold.

## 6. Scope of the verification

[StressCharge.lean](../lean/heat/StressCharge.lean) uses bisector
for the axial decomposition and verifies the cancellation for the
integer labels from the shell moment inputs, and the channel
algebra of (7) under the vanishing cross terms. Its Axis and
Rotation declarations specify the input laws for (6). In particular
the measurement identity is required there and the physical energy
set is a parameter. The file proves the vanishing of the low
corner, the finite bound, the density criterion and the almost
everywhere implication over probability spaces. The analytic
construction, representation theory, integration by parts,
charge inputs, action disintegration and physical smallness are
outside those Lean proofs. See the [work log](../parts/gap--heat.md).
