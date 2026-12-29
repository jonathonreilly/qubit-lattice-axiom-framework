# A sum of redraw variances on one periodic cube

Research calculation for the gap problem. The two-wall identity below is
finite. The Wilson interpretation and passage to limits are written
arguments. The kernel proofs assume the inner product identities and
do not prove a Wilson lower bound.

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
