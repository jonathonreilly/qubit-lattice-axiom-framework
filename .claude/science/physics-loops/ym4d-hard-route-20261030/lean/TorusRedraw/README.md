# Periodic Wilson predictions and the mass gap

**The mass gap is open.** The strongest direct statement here is
[the finite-torus test](#a-test-directly-on-the-calibrated-finite-wilson-tori)
in [Fixed.lean](Fixed.lean). It gives an equivalence on the
fixed-observable SU(2) space in the supplied Lean construction.
The required uniform estimate on its finite Wilson moments remains
unproved. [Reproduction instructions](#reproducing-the-checks) are below.

The stress calculation takes a separate route. Its finite identity
assumes reflected inner products and projections. The interpretation
of the redraw in terms of Wilson conditional expectations and the
matching to a continuum stress are written arguments with explicit
inputs. The fixed-observable theorem does not use those assumptions.

## A common projection

Take a real square-integrable insertion W strictly inside the positive
time half of a Wilson torus of period 2h, for instance the lattice lift
of the centered spatial shear. Translate it by i units to get W_i.
All times are in a fixed unit that is a whole number of mesh steps.
Keep the support of every insertion used strictly inside every relevant
arm, including after translating by d. Let P(u,v) condition on the
exterior of the open time interval (u,v), including the two spatial
walls. Define

\[
 f_i=P(0,h)W_i,\quad b_i=P(-d,h-d)W_i,\quad g_i=P(-d,h)W_i,
 \quad N_i=\|f_i\|^2,\qquad L_i=N_i-N_{i+1}.
\]

Given the two walls the open arms are independent. Indeed each plaquette
belongs to one closed arm and Haar measure factors on the open arms.
The weights of wall plaquettes cancel in conditional probabilities.
Consequently f and b use just the two indicated walls. Both project to g
on the common exterior by nesting. This proves both orthogonality
hypotheses in `Cuts`. The two equal arms are exchanged by reflection,
so \(\langle f_i,f_j\rangle=E[(\Theta W_i)W_j]\). Translation gives
\(\langle f_i,f_{i+2}\rangle=N_{i+1}\), and moving the origin by d
gives the shifted identities. These arguments use the same periodic
measure throughout. See row 2710, `library/astra63-what-a-proof-needs.md`,
(4)–(6), for the original difference of two losses.

## A positive test

For each \(i=k,\ldots,k+m-1\) redraw the interior of \((-d,h)\) from
its conditional law, holding its exterior fixed. Measure the expected
conditional variance of **the difference** \(f_i-f_{i+2}\). Equivalently
take half the mean square change between independent draws. Denote the
sum by R. This is a one-sided redraw of the moving wall with the distant
wall fixed. The original slab and the original undifferenced prediction
are different tests.

Write B for the same sum with b in place of f, and
\(G=\sum_i\|g_i-g_{i+2}\|^2\). The shared projection is the key.
Pythagoras and the reflected pairing give the two exact accounts

\[
 R+G=L_k-L_{k+m},\qquad B+G=L_{k+d}-L_{k+m+d}.
\]
Thus
\[
 L_k-L_{k+m}-L_{k+d}+L_{k+m+d}\ \le R\le L_k-L_{k+m}.
\]

In particular an uncontrolled far-wall loss can only **increase** R from
the lower bound by B. It need not vanish. No sign of L on a short
periodic torus is presumed. This calculation uses the half-period
predictions at all the specified translates, so each observation at age k
requires a finite window.

If \(L_{k+m}\ge0\) and \(R\ge(1-q)N_k\), \(0\le q<1\), then
\(N_{k+1}\le q^{k+1} N_0\). Indeed
\(N_{i+1}^2\le N_iN_{i+2}\) propagates the last ratio bound back.
With \(d=m\) and \(L_{k+2m}\ge0\) the missed amount is at most
\(2N_k/(m+1)\), since L decreases and the first m+1 drops sum to at most
\(N_k\). For finite data the checks on the last drops matter.

## Physical scope

Take mesh to zero at fixed physical period, then volume to infinity,
at fixed k,m,d. Suppose the reflected squares converge to moments
\(N_i=\int_{[0,1]}x^i\,d\nu(x)\) with \(x=\exp(-2E)\) in the chosen
time unit. The inequalities pass to the lower and upper limits of R
even when R has no limit, and every limiting drop is nonnegative.
Use the ratio proof on the limiting N. No cylinder limit or uniform
control of the conditional predictors is needed.

For a direct example take the reflected momentum density with
\(N_i=S(2t+2i)\), \(t>0\), in a single rotation-invariant phase.
Here S has the positive Wick sign of the physical momentum density.
Its lattice representative and the vacuum threshold of
`library/opus56-free-e.md` §3 are extra inputs. If the limiting lower
bound for R above holds and \(q^{k+1} N_0\le c(2t+2k+2)^{-8a}\)
at an allowed distance, with the constants of VT Corollary 2, that
corollary gives a gap in the phase. For shear one needs a comparison
such as row 2732 §3.3. A mixture estimate requires a separate phase
argument. No threshold or matching is assumed established for the
Wilson theory. The gain here is a finite positive test on the
construction's geometry. Its dynamical premise remains open.

## Kernel record

Run `lean Binary.lean` and `lean Redraw.lean` from this directory with
the project's Lean 4.33.1 (819816b2) and Mathlib. Only Mathlib is
imported. The runner reported the Lean version. The Mathlib commit
was not independently identified. The sources at this checkpoint have
SHA-256

```text
Binary.lean  f170f6df1f6c7ef6935092a5e5c124971ed4baf269eb1fcb0ee09b9b81b67ef2
Redraw.lean  0a7a3c7d8a08966f66d82d54b24f48674c0b4fa5a1c7200151ffa1daffcfa0d2
```

Binary evaluates a ring by summing over wall signs, with the two arcs
of the ring carrying the two powers of the sign transition matrix.
The probability after n steps is \((1+xy\,2^{-n})/2\) by multiplication.
The strict third inequality tests how using the ordinary near redraw
alone can overstate the drop. No compiled decision procedure is used
as a proof. Both files exited zero with the following output.

```text
'TorusRedraw.Binary.control' depends on axioms: [propext, Classical.choice, Quot.sound]
"4.33.1"
'TorusRedraw.Cuts.account' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Cuts.sandwich' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Cuts.oneAge' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Cuts.accuracy' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## A single difference of two predictions

With m=d=1, the interval for any ordered limit R_k becomes

\[
 \int x^k(1-x)^3\,d\nu \le R_k \le \int x^k(1-x)^2\,d\nu .
\]

The lower and upper powers differ. No assumption on joint convergence of
different windows is needed. In `Spectrum.lean` both inequalities are
encoded by expanding these polynomials. They imply the equivalence

* There is an r in [0,1) with x ≤ r almost everywhere.
* For some ε > 0 there are arbitrarily late k with R_k ≥ ε N_k.

This detects a gap for that measure only. It includes the zero measure.
An invariant atom at x=1 would prevent the test. For the reverse
direction split the upper integral at any t with (1−t)² < ε. Then
\((\varepsilon-(1-t)^2)N_k\le t^k\nu([0,1])\). Any mass strictly
above t contradicts this on such a subsequence.

There is a more useful bound from just one measured value. Let k=j+2m,
m positive, \(0<\delta<1\), \(r=1-\delta\), \(m\delta\ge r\). Then

\[
   R_k\ge \delta^2 N_k \quad\Longrightarrow\quad
       N_k\le r^{2m} N_j .
\]

Indeed \(m(r-x)x^m\le r(r^m-x^m)\) by the tangent inequality for
negative powers, or by induction including x=0. Therefore

\[
   m(1-x)x^m\le (m\delta-r)x^m+r\,r^m .
\]
Cauchy–Schwarz with the two nonnegative weights bounds
\(m(1-x)^2 x^{2m}\) by
\(\delta(m\delta-r)x^{2m}+\delta r\,r^{2m}\). Multiply by
\(x^j\), integrate and use the upper bound. The estimate is sharp
using only that upper bound, by a single atom at r and equality on
the upper side. This example concerns abstract moments. It need not
be a torus redraw.

Run `lean Spectrum.lean` in this directory with the same toolchain.
SHA-256 and full output on exit zero follow.

```text
e8ff44035afd4971e22fb557ccd52b164b20919ab35500a46c1056c1c0aba055  Spectrum.lean
'TorusRedraw.Spectral.one_age' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Spectral.envelope' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Spectral.criterion' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Spectral.to_support' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Separating the kinematic estimate from the missing dynamics

Use the point momentum density at time offset one and the positive
reflected sign. In a rotation invariant phase take \(N_k=S(2k+2)\),
where S is the single component in the VT note. One can also use the
same positive average of phases throughout. Assume the separated
stress representation of `library/astra63-scalar-channel.md` §1 with
locally finite positive measures and no constant in this channel.
The reason to switch from spatial shear to momentum here is that the
spin-two density has the following monotonicity. For \(s=m^2\), put
\(z=\sqrt{(1-s/E^2)_+}\) at positive E. Write

\[
 S(2k+2)=\int_0^\infty E^5 e^{-2(k+1)E} H(E)\,dE,\qquad
 H(E)=\frac{\pi}{2}\left[
 \int \tfrac43 z^3\,d\rho_0(s)
 +\int \tfrac19(20z^3-12z^5)\,d\rho_2(s)\right].
\]

Indeed (1) there gives **four** times the momentum reading. The shell
density in E is \(2\pi\sqrt{E^2-s}\). Substituting \(q=E^2-s\) in the
two entries for V and dividing by four gives the formula. Both
integrands are nondecreasing in E, since the second polynomial has
derivative \(60z^2(1-z^2)\). Thus the weight h on \(x=e^{-2E}\) is
antitone for \(0<x\le1\). No bound on h at zero is needed.

Take the probability reference proportional to
\(E^5 e^{-2tE}dE\), transported to x, where t=k+1. Its i-th moment is
\(A_i=(t/(t+i))^6\), by scaling the integration variable. Compare two
independent samples. The product of the differences of h and
\((1-x)^3\) is nonnegative. Integrating gives, for m=d=1,

\[
   R_k\ \ge\ N_k (1-3 A_1 + 3 A_2 - A_3).
\]
The coefficient is positive and is \(336/t^3+O(t^{-4})\) by Taylor
expansion. It is exact for the lower integral with constant h. That
case tests only the representation, without the field or charge
axioms. For a check, at \(S(2t)=C t^{-8}\) the same lower integral
gives \(720/t^3+O(t^{-4})\) as a fraction. The upper integral then
gives \(72/t^2+O(t^{-3})\). A gapless power law is compatible with
the kinematic estimate.

The same argument with \(-x^j\) at base age zero yields
\(N_j\le N_0/(j+1)^6\). Combine it with the sharp one-age inequality.
For a specified j, m, δ satisfying its restrictions and k=j+2m it
suffices for VT Corollary 2 that
\[
    R_k\ge \delta^2 N_k,\qquad
    \frac{(1-\delta)^{k-j}N_0}{(j+1)^6}
           \le c (2k+2)^{-8a}.
\]
For a mixture take c/2 and the uniform hypotheses of Corollary 5.
For any B>2 choose a permitted \(a=L/(L-4)\) with \(8a<6+B\).
Use \(j\sim k/\log k\) of the same parity as k and
\(\delta=B\log k/k\). Then \(m\delta\to\infty\) and the second
left side is \(O(N_0 k^{-6-B}(\log k)^6)\). Thus just **one**
sufficiently late value with
\(R_k\ge (B\log k/k)^2 N_k\) would work. The required age still
depends on the VT constants and on \(N_0\). This is a sufficient
condition. No optimality of B for physical theories is claimed.

`Momentum.lean` proves monotonicity of the spin-two polynomial and
the two integral comparisons, including the cubic coefficient from the
reference moments. In applying these, absorb the normalizing integral
of the reference into h. The stress representation, matching a Wilson
insertion to it, the moment evaluation by scaling, the asymptotics and
the VT application are outside that check. No lower bound of order
\((\log k/k)^2\) on the physical redraw has been proved.

Run `lean Momentum.lean` in this directory with the same toolchain.
SHA-256 and full output on exit zero follow.

```text
589561f7d42ae3aa7f286ea3d87b2c42de2777738c32a41b20c504063a2da25f  Momentum.lean
'TorusRedraw.Momentum.explicit_floor' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Momentum.spin_order' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Momentum.floor_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Momentum.earlier' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Using just the original diagonal difference

The momentum insertion can be dispensed with. Take
\(X=J_{11}-J_{22}\) and **use axis 1 as transfer time**, in contrast
to measuring X along a spectator axis. Denote its reflected reading
by P as in `library/astra63-scalar-channel.md` §1. In each invariant
phase the Euclidean diagonal difference has mean zero. At a positive
energy, remove the common \(2\pi E^5\) from each radial density and use
the same velocity z as above. The remaining weights are

| Spin | P | S |
| --- | --- | --- |
| 0 | \(z+2z^3/3+z^5/5\) | \(z^3/3\) |
| 2 | \(2z/3-8z^3/9+22z^5/15\) | \(5z^3/9-z^5/3\) |

For example for spin two insert \(s/E^2=1-z^2\), \(q/E^2=z^2\)
in \(q^2+s^2+2sq/3+q^2/5+2E^2q/3\) after dividing by \(E^4\),
multiply by z and subtract one third of the scalar P entry. As a
check, subtracting four times the S entry leaves
\(z(30-140z^2+126z^4)/45\), which agrees with
\((d-8)D_P\) in §4 of that note.

Both P entries increase with z. The spin-two derivative is
\((2-8z^2+22z^4)/3>0\). More importantly **P ≥ 3S at the same
distance**. In spin two \(45(P-3S)=z(30-115z^2+111z^4)\), whose
quadratic in \(z^2\) has negative discriminant. The scalar comparison
follows from \(1-z^2/3+z^4/5>0\). These are pointwise comparisons, so
both survive integration and mixing.

Consequently the same cubic floor, the sixth-power earlier bound and
the B>2 test apply with \(N_k=P(2k+2)\) and the allowable constant
on the right tripled. This avoids the need for an off-diagonal lattice
representative and for a change of distance. One still needs matching
of **one** diagonal difference and the VT hypotheses. For the matching
issue see §21 of the scalar note. A grade-four representative in that
interface does not automatically identify a particular raw clover.
Keep all common lattice normalizations in N and R, or divide both
by the same squared factor before applying the estimate.

`Diagonal.lean` checks the weights from the angular polynomials,
monotonicity in E and domination integrated over *arbitrary* positive
mass measures with the displayed support and integrability assumptions.
The angular representation, integration against the common positive
heat factor and the application to a physical theory are on paper.

Run `lean Diagonal.lean` in this directory with the same toolchain.
SHA-256 and full output on exit zero follow.

```text
8c262aaa9c1ad576dd754262b350a14dd5381e3f6026a145d5518368aa1cacf6  Diagonal.lean
'TorusRedraw.Diagonal.weights' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Diagonal.diagonal' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## What can be charged to separated Wilson patches

This calculation directly concerns the missing lower bound. Write
\(U=W_k-W_{k+2}\), \(F=f_k-f_{k+2}\), \(D=\mathrm{ext}(-1,h)\).
For the unit window the quantity to be bounded below is
\(R=E|F-E[U\mid D]|^2\). Everything in this section starts at
finite mesh and volume.

Take n predetermined spatial patches on the time-zero wall. Each is
inside a four-dimensional cube of fixed physical half-side r, with
a surrounding empty collar of thickness τ. Choose r+τ<1 with strict
room for rounding, and separate the patches so that D and the other
patches are outside the enlarged cube of each patch. Reveal a
measurable report from each patch in a fixed order. Write
\(D_i\) for D and the first i reports and
\(P_i=E[U\mid D_i]\). **The insertion U can be used directly.**
All \(D_i\) are inside the conditioning information for F, so
\(P_i=E[F\mid D_i]\) by nesting.

Assume `ym4d-opus56-free/snapshots/unwind-20261224.md`
Corollary S1(b), lines 696–700, on its calibrated sequence, or S2
with its calendar. For each patch let ρ be the corresponding fixed
reference law pushed onto its report. This law may depend on the
mesh and patch. The conditional report law given \(D_i\) is between
\(\alpha\rho\) and \(\rho/\alpha\) with
\(\alpha=\exp[-C(\varepsilon,\tau)(1+r)^{3+\varepsilon}]\).
Indeed first condition on the whole exterior of that enlarged cube,
use the cited comparison and then average back over the unreported
exterior. This application avoids contact with the pinned data.

In term i keep the true distribution of \(D_i\), replacing **only**
report i+1 by its independent reference. Keep the function
\(P_{i+1}\) unchanged, evaluated on that input. Denote the new law
by \(\nu_i\), and the true law by μ. If laws on full configurations
are desired, complete by the true conditional distribution of the
remaining variables given \(D_{i+1}\). This is legitimate on the
finite compact lattice with standard Borel reports. Equivalently use
the likelihood ratio on \(D_{i+1}\). The two-sided comparison
gives \(\alpha\nu_i\le\mu\le\nu_i/\alpha\). With
\(J=\sum_{i=0}^{n-1} E_{\nu_i}|P_{i+1}-P_i|^2\) one has

\[
  \alpha J \le R-E_\mu|F-P_n|^2 \le J/\alpha .
\]

In fact \(F-P_{i+1}\) is orthogonal to \(P_{i+1}-P_i\) in the
original law. Expand each square and sum. The measure comparisons
are made **after** the expansion. There is no factor exponential in
the number of patches, and no independence of successive reports
under μ. One can also lower bound J by the sum of the reference
variances of \(P_{i+1}\) at fixed history.

Thus a lower bound on \(\alpha J\) at the one-age threshold would be
enough. The S1 input controls the cost of replacing one report. It
does not bound the response to that report or control the residual
\(E_\mu|F-P_n|^2\). For example constant reports give J=0 at any
comparison cost. Allowing contacts in order to cover the entire wall
would lose the stated application of S1. I do not infer a volume
uniform lower bound on R from the patch comparison.

`Reports.lean` checks the orthogonal sum and the lower inequality for
measures satisfying the domination, with integrability and
orthogonality explicit. The upper inequality follows by the same
termwise integral comparison with measures interchanged. The Wilson
conditional distributions and S1 input are outside this check.

Run `lean Reports.lean` in this directory with the same toolchain.
SHA-256 and full output on exit zero follow.

```text
22c431022f23e0ce38754db23da0ab6eed737c83034eda488b309a82a3f90f52  Reports.lean
'TorusRedraw.Reports.Reveal.account' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Reports.Reveal.compare' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## An exact check on using patch probabilities

An attempted step is to infer a common lower fraction from fixed
one-coordinate conditional probability bounds and positivity of the
transfer. Here is a check in a different model, without the spatial
Wilson interaction. This tests only the proposed step.

Use n signs per wall and the two product laws A,B with probabilities
9/10 and 1/10 for a plus sign respectively. Put
\(\pi=(A+B)/2\), \(g=(A-B)/(A+B)\). From x infer the posterior
of the bias with equal prior, then draw the next wall with that bias.
The transition is
\[
 K(x,y)=\frac{A(x)A(y)+B(x)B(y)}{A(x)+B(x)}
       =\pi(y)(1+g(x)g(y)).
\]
The last formula gives reversibility and positivity on the real
space with weight π. Its quadratic form on f is
\((E_\pi f)^2+(E_\pi fg)^2\). In particular g is centered and is
an eigenfunction at \(\lambda=E_\pi g^2\).

Pin the two neighboring walls to l,r. Flipping any one coordinate
of x changes \(K(l,x)K(x,r)\) by a ratio at most \(9^3\), using
one factor 9 for each of the two varying numerators and the one
varying denominator. This holds given all other signs, and in
either direction. Hence the conditional distribution of that
coordinate dominates \(9^{-3}\) times the fair sign law. The same
conclusion holds after forgetting any of the other data. The
corresponding comparison for b coordinates costs at most \(9^{3b}\).

Nevertheless
\[
 1-\lambda=\sum_x\frac{2A(x)B(x)}{A(x)+B(x)}
 \le \sum_x\sqrt{A(x)B(x)}=(3/5)^n .
\]
On g, at every age with nonzero norm, the **upper** squared-difference
fraction is \((1-\lambda^2)^2\le4(3/5)^{2n}\). At n=10 this is
already smaller than the one-coordinate comparison constant.
The transfer is spatially nonlocal and the slow mode is collective.
There is no assertion here about a failure of the Wilson inequality.

`Pins.lean` checks stochasticity, the eigenfunction identity, the
pin inequality, the eigenvalue bound and the strict ten-sign check.
The application of the eigenfunction and the conditional probability
interpretation are the arguments above. An independent enumeration
by Hamming weights, using both directions of every neighboring pair,
gave the following output from `python3 pins_exact.py`.

```text
Signs 10
Eigenvalue 796258332057297235889312/797909141312642357021321
Largest conditional ratio 18761935323400361/25748161202889
Squared difference fraction below 1/729
```

Run `lean Pins.lean` in this directory with the same toolchain.
SHA-256 and full output on exit zero follow.

```text
90bfa207d6a34d85691689c2295676d6f916329c9f663f13d33778f62a960c31  Pins.lean
'TorusRedraw.Pins.eigen' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Pins.markov' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Pins.pin' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Pins.slow' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Pins.check_ten' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## What is enough on a whole Hilbert space

Here is a separate use of the same test. It does not rely on the
stress representation. Take a semigroup T of self-adjoint contractions
for nonnegative real times, with a fixed unit vector Ω. Let A range
over a dense family in that space. Center A against Ω, and put
\(v_k=T(k)(A-\langle\Omega,A\rangle\Omega)\),
\(w_k=v_k-T(2)v_k\). The convention is linearity in the second slot.
For each A and k allow any reading satisfying
\[
    \|w_k\|^2-\|T(1)w_k\|^2\le R(A,k)\le\|w_k\|^2.
\]
These are the previous bounds by self-adjointness. The interval
always contains at least its lower endpoint. Neither the choice of
reading nor its dependence on k needs a representation by a measure.

**Sufficiency.** Suppose there is a common m>0 and for every A there
is **one** k with
\[
    (1-e^{-2m})\|v_k\|^2\le R(A,k).
\]
Then \(\|T(t)v\|\le e^{-mt}\|v\|\) for every t≥0 and \(v\perp\Omega\).
Indeed \(\|w_k\|^2\le\|v_k\|^2-\|T(1)v_k\|^2\). The strict reverse of
the desired bound at time one propagates to every later unit ratio by
Schwarz applied to \(T(1)^2\). This proves the time-one bound on the
centered family and hence by continuity on the orthogonal complement.
It iterates there because T fixes Ω. At arbitrary s discard the
fractional part for an upper bound \(e^{m-ms}\). A ratio strictly
above \(e^{-mt}\) at time t would iterate to beat this bound at nt
for n sufficiently large, by the same Schwarz argument.

**Necessity with an explicit constant.** A gap of size m gives
\(R(A,k)\ge (1-e^{-2m})^3\|v_k\|^2\) for **all** A,k. First use
the reverse triangle inequality for \(w_k\), then the gap on \(w_k\).
Hence the test with some common positive fraction is equivalent to
some positive gap. The rates in the two implications need not match.

`Transfer.lean` proves both implications in the complex Hilbert space,
including the passage to the completed space and all real times. This
does not use signal estimates at successively finer times or a limit
of the predictor itself. A single P measurement is insufficient for
this argument. The hypothesis here ranges over a **dense family**
with a common fraction, regardless of how late each measurement is.

## A test directly on the calibrated finite Wilson tori

This statement uses the Sussman–Alpoge SU(2) fixed-observable limit
from `Formulation.FixedObservableContinuum`, the same interface
as `lean/gapchain`. Fix the **same** six witnesses \(K,v,\nu,S,X_2,X_4\)
and initial parameters as in that limit. Here S denotes a cumulant
family. There is no identification with the momentum density or the
stress construction elsewhere in this note.

Let \(E_j\) be the linear extension of the exported centered moments
on the finite Wilson torus with volume parameter \(v_j\), cutoff
\(K_j\) and the calibrated inverse squared coupling. For a finite
complex span element Z of separated positive-time tuples, put
\[
 C_j(Z,k)=\operatorname{Re} E_j[(\Theta Z)\,\tau_{2k} Z]
                 - |E_j Z|^2 ,
\]
where Θ includes conjugation. These are the actual finite-torus
functionals in `Fixed.torus` and `Fixed.values`. They do not assume
a transfer estimate at any cutoff.

For any m>0, `Fixed.finite_iff` identifies the semigroup gap at
rate m on the completed OS space of this family with the following
precise inequality.

> For every Z there exists a nonnegative integer k such that, for
> every η>0, there are arbitrarily late indices j with
> \[
>   C_j(Z,k+1)\le e^{-2m} C_j(Z,k)+\eta .
> \]

The order matters. The age cannot drift with j. The absolute
tolerance accommodates zero-norm vectors. The same m must apply to
all complex linear combinations, including cancellations.

Indeed the finite sums converge to the continuum centered pairing
at each of the two fixed times, by the finite-torus clause of the
witness theorem. This limit is exactly \(\|v_k\|^2\) by the matrix
element formula, the vacuum mean and self-adjointness. Passing the
inequality to the limit gives one successful ratio per test. A
strictly larger initial ratio would propagate to all ages. Density
and the all-times proof above finish the implication, with no loss
in m. Conversely the gap gives the limiting inequality at k=0, so
every positive tolerance holds eventually.

`Fixed.su2` attaches this equivalence to the release's witnesses.
It also checks the two window implications in `Fixed.Criterion`,
including vacuum uniqueness in the sufficient direction.
The finite two-value statement does not require identifying any
redraw on that construction. It remains a criterion. **No positive
m has been shown to pass it.** No bound on additional field sectors
or extension to other gauge groups is inferred.

## Reproducing the checks

The single-file runner supports Mathlib and the installed YM4 release.
The runner exposes the Sussman–Alpoge fixture under the short revision
3932084a. I did not independently audit its imported proofs or identify
the full Mathlib revision. The separate stress modules
`YangMills.Existence` and `Comparators.Existence.Solution` were unavailable.
The fixed-observable proof uses neither of those imports.

`Fixed.lean` is written with local module imports. For the runner,
`bundle_fixed.py` copies the proof bodies verbatim, including the
relevant declarations of `GapChain/Stage0.lean` and
`GapChain/Stage2.lean` from the adjacent gapchain directory.
The script pins those two files by SHA-256. Its selected lines exclude
unrelated placeholder declarations. It does not recompile the full
gapchain project. The kernel checks this combined source against
the external compiled dependencies. The individual kernel outputs
above are for the companion files before bundling.

Run these commands from this directory with the same installed runner
and Python 3. The temporary directory keeps the generated file separate
from the source modules.

```sh
python3 pins_exact.py
build_dir=$(mktemp -d)
python3 bundle_fixed.py --suite > "$build_dir/Verify.lean"
(cd "$build_dir" && lean Verify.lean)
```

The combined check covers all nine Lean files in this directory.
The direct criterion and SU(2) witness extraction are checked as part
of the bundle. For just those and the transfer proof omit `--suite`.

The suite exited zero. The following are the inventory, hashes and
full Lean output. Regenerating the bundle gave byte-identical source.
The scan of that source found no placeholders or new axioms. The
axiom reports concern proof dependencies. Hypotheses remain part of
each theorem's statement.

```text
30 axiom reports
9 Lean sources
Program bytes 69690
Source and suite hashes
f1ed4b1b1d6eda50f56b4d2f081e76267f334c6c3d1b1b5a59312c7ec907d3cc Transfer.lean
85fd880d3f381e56c4c10ebf39fed5ad0d7c3e04011950b47262b1073560d7c2 Fixed.lean
76f5b942468dda27826ad2efdbc7c620a4abb809c0c05e0835c07c9c608247b9 bundle_fixed.py
008199bacc97f881c8af12e9f6506fdb2f664640f517b763e2de1cf6a63bb34e Verify.lean
'TorusRedraw.Binary.control' depends on axioms: [propext, Classical.choice, Quot.sound]
"4.33.1"
'TorusRedraw.Cuts.account' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Cuts.sandwich' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Cuts.oneAge' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Cuts.accuracy' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Spectral.one_age' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Spectral.envelope' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Spectral.criterion' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Spectral.to_support' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Momentum.explicit_floor' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Momentum.spin_order' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Momentum.floor_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Momentum.earlier' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Diagonal.weights' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Diagonal.diagonal' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Reports.Reveal.account' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Reports.Reveal.compare' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Pins.eigen' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Pins.markov' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Pins.pin' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Pins.slow' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Pins.check_ten' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Transfer.centered_norm' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Transfer.finiteCriterion' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Transfer.allTimes' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Transfer.fromMeasurements' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Transfer.necessary' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Fixed.criterion' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Fixed.finite_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'TorusRedraw.Fixed.su2' depends on axioms: [propext, Classical.choice, Quot.sound]
```
