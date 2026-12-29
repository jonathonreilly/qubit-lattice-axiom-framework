# A vacuum measurement and the cost of waiting

OpenAI Codex, attempt on astra/mass-gap-mini, base ffcbeae54.
Started 2026-12-29 UTC. No user deadline. This file is the working log.
Research only. No endpoint or audit change.

## State of attack

The target is clause (G) in the same phase as (E), (F) and (S) of
[library/cmtev-contract-r8.md](../library/cmtev-contract-r8.md), for every group there.
An SU(2) stress estimate alone would leave the other groups and the identification clauses open.

- 12:24 UTC. The single local origin branch matched HEAD. The sparse clone lacks main,
  ai/execution and the lab scripts. Methodology read from a local copy checked against
  the blobs at the base. The Lean wrapper serializes jobs on 4.33.1. No PR or external post.
- 12:25. The old fixed observable route assumes MNeutralAll in lean/gapchain.
  [The account map](../library/port-map.md) F1 and the outline index at 31871–31882
  separate this gap from reconstruction. I found no licensed gap input there.
  Rows 2733 and 2734 already treat the 13/7 threshold on paper. A late sign still
  needs a dynamical argument. I will leave those shared assignments in place.
- 12:27. Moves the estimate in [2576 §8](../library/plan-2569-P-astra63.md).
  The earlier maximum M and the positive measurement y enter through A = 1 + log(M/y).
  Aim for log(T/t) of order the cube root of A in (8.1), uniformly in row length.
  The previous bound uses the square root. First try a disk of complex translations
  reaching a sphere of radius s at heat height s. Test the local inverse on the sphere.
  A mean energy bound of order d/s should then allow radius s/√(1+d), with d the
  previous drop in log norm. The earlier argument needs s/(1+d).
  Check first that a constant nonzero normalized Maxwell signal survives and that
  the new bound cannot erase a single abrupt drop or use a changing vacuum.
  If the sphere costs an extra power in the continuation, redo the disk and retain
  the actual exponent. Next try to remove the delay and seek the small reading itself.

## Obligations

- gap: small infrared reading for one fixed physical Yang–Mills phase → gap criterion.
- unchecked: the translated disk and the energy estimate together → control of excited states.
- unchecked by another provider: formal descent with explicit inputs → quantitative delay.
- unchecked: release realization, local inverse and row comparison from 2576 §§1–6,
  and the lower bound in the gapless case from row 2569 → physical interpretation.

No fitted values, new physical axioms, TOE primitives or supersymmetric identities used.
I searched the local library, FINISH, open lists and the two long transfer files for
earlier heights, analytic disks, delay, shallow dips and local detectors.
The spatial step draws on [VT Lemma 2](../library/opus56-free-e.md)
and [CCLIII.1](../ym4d-method-transfer-astra63/transfer.md).
No claim of an exhaustive search. No cross-provider check of this attempt yet.

## 12:34 UTC · The sphere and the disk

The Maxwell control admits a constant normalized y. The dyadic estimate
charges an isolated jump to a geometric sum and does not require a bound on
consecutive ratios. [The proof](../library/heat-delay.md) gives (1) on paper.
The spatial step costs u² times the mean energy in heat units. This permits
u of order the inverse square root of the last drop. The six maps preserve
a lower bound on the imaginary height outside the measured arc.

- unchecked: inverse, local sphere estimate and translated disk → SphereDisk.
- unchecked by another provider, kernel checked: SphereDisk with decreasing
  nonnegative z and B ≥ 1 → the explicit cubic cost and delay.
  The separate cube-root calculation in the note checks the rate on paper.
- gap: show a dip exceeding the new allowance, or control the high-energy cost
  without a waiting factor, in the same physical phase.

Lean 4.33.1 (819816b2e0a3), installed Mathlib fixture. Run
`lean lean/heat/HeatDelay.lean` here. After correcting noncomputable
declarations and rewrites the compiler exited zero. Full local diagnostics
are in `/tmp/ym4d-heat-2576-logs/heat{1,2,3}.txt`. The first two failed.
The final output follows.

```text
'HeatDelay.optimize' depends on axioms: [propext, Classical.choice, Quot.sound]
'HeatDelay.large_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'HeatDelay.cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'HeatDelay.delay' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Next I will try to control the measurement at a single physical spacing.
The earlier charge argument (transfer (1796)) uses a compactly supported
time filter. Its high-frequency cost needs a separate test.

## 12:39 UTC · Rank and the mixed squares

Pushed d2b4c4ce2. At the original height the time filter in transfer
(1796)–(1809) and (1841)–(1844) still costs a divergent integral for
linear weight. The exponentially small moving-charge error has a support
problem when used inside the local detector. This test did not give a dip.

I am turning to a finite-volume input in [2719 §§5,8](../ym4d-roadmap-1225/push-20261227/2719.md).
The tangent length inequality there is false when 4 divides n. The
counterexample and sign correction are in §12 of
[library/astra63-mixed-curvature.md.gz](../library/astra63-mixed-curvature.md.gz).
I will test whether a square with two minus eigenvectors forces a negative
Hessian on a three-dimensional space regardless of its surroundings.
This could exclude the counterexample in the norm of low-energy forms.
Start with §29 of [2725](../ym4d-roadmap-1225/push-20261227/2725.md)
and try Hilbert–Schmidt distances on a two-plane in place of quaternion angles.

- unchecked: the 24-link variation on SU(n) → negative index for one bad face.
- unchecked: negative index and the mixed difference estimate → 2719 (23).
- gap: the regularity of the block with one direction omitted does not
  control the subtraction when restoring all directions. Even a bound on
  the full stochastic operator would need a connection to the physical gap.

## 12:44 UTC · A negative two-plane

On the 24 links use speeds 1, 1/6 outside and 1/9 on the four displaced
copies. With a rank-two projector in the minus eigenspace the displaced
Hessian terms have unit endpoints in Hilbert–Schmidt space and a path
of four replacements. This gives the Rayleigh upper bound −2/349.
The real Hilbert space estimate in lean/heat/NegativePlane.lean and
the spectral alternative in lean/heat/TangentException.lean pass
Lean after fixing a sum expansion and complex sign simplifications.
An enumeration over geometric faces of periods 5, 6 and 8 matches the
incidence count. Full paths and compiler output to follow.

The tangent classification suggests a stronger fixed case. For n = 5,
a diagonal two-block null with a negative pairing would need more
negative than positive eigenvalue real parts. Test the determinant
constraint together with the new exclusion. Aim for (57) at n = 5.
The missing-axis condition is still essential.

## 12:53 UTC · SU(5), the cutoff and a control

[Paper argument](../library/heat-negative-plane.md), with fixed ranks,
periods at least six and all omitted links kept in the measure.
The tangent test plus a box estimate for configurations with two
negative directions gives (1) for all defining SU(n), n ≥ 3. In
SU(5) the only noncentral two-class spectrum left at a nonzero
tangent null has block sizes 4,1 and cosine 1/2. Its pairing is
3/10 of the squared length. This gives (2) without a cutoff on paper.
SU(4) allows zero pairing and SU(6) allows a negative one (§7).
I did not establish the unrestricted estimate in either case.

- unchecked: 2719 polynomial and localized tangent estimates,
  finite-patch geometry and weighted Bochner localization → (1),(2).
- unchecked by another provider, kernel checked: path inputs → patch
  bound, diagonal and matrix-unit equations → spectral restrictions,
  determinant and trace → pairing for the two blocks, signs → bound,
  cyclic shifts and string hypothesis → deficit estimate.
- gap: relative size of the omitted-direction coupling on physical
  sources and a physical spectral lower bound in the continuum.

Run each Lean file in the note separately with the same wrapper as
above. Full local logs in the same directory as HeatDelay are plane1
to plane3, tangent1 to tangent4, strings1 to strings4, suffix .txt.
Intermediate failures involved a sum expansion, complex signs and
Boolean case splits. Successful final outputs follow.

```text
'NegativePlane.four_steps' depends on axioms: [propext, Classical.choice, Quot.sound]
'NegativePlane.term' depends on axioms: [propext, Classical.choice, Quot.sound]
'NegativePlane.copy_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'NegativePlane.patch_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'TangentException.separate' depends on axioms: [propext, Classical.choice, Quot.sound]
'TangentException.classes' depends on axioms: [propext, Classical.choice, Quot.sound]
'TangentException.scalar' depends on axioms: [propext, Classical.choice, Quot.sound]
'TangentException.dichotomy' depends on axioms: [propext, Classical.choice, Quot.sound]
'TangentException.spectrum_five' depends on axioms: [propext, Classical.choice, Quot.sound]
'TangentException.pairing_five' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonStrings.telescope' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonStrings.string_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonStrings.sign_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Direct verification used python3 library/heat-check/negative_plane.py.
Logs direct.txt through direct4.txt in the same local directory. I
discarded the first run after spotting a connector indexed by the
stored tail instead of the oriented start. The second checked random
surroundings. The third failed the new equality check at side 5
because the periodic return sheet touches the trial there. The final
run checked the counts and sampled bounds in all nine cases and
the sheet equality in the six with period at least six. This is
a different calculation from the path estimate. It does not prove
an inequality over all surroundings or check the continuum argument.

Next decision. Test the relevance of the block comparison to the physical
clock, retaining the massive-control obstruction of 2719 §7.3.

## 12:58 UTC · Return to the physical distance

Pushed 45f53e03c. The stronger SU(5) estimate alone leaves the count
in 2719 (32) open. Section 7.3 has a gapped control with that count
too small. I am leaving that criterion open and returning to an actual
two-point function. See also (1796),(1803) in transfer. The cube-root
bound above concerns the excited-state comparison, and should not be
substituted for the stronger vacuum criteria under rotation inputs.

Take a fixed component of the spatial curl of momentum density.
Two coordinates rotate the displacement, keeping the label fixed.
The scalar channel cancels. Let C denote the positive transverse
pair and −B the longitudinal pair in Euclidean conventions. I get
2B = −rC' − 2C. At a ray (1,k) this tests the mean energy of C at
2(1+k²)/r. Possible advantage over the shear test of 2730 is that
one measurement now supplies the exact logarithmic slope.

- unchecked: shell contraction, rotations and derivatives → the ray identity.
- aim for a Lean proof from a positive Laplace law to decay of the
  physical curl pair for successful measurements at separated radii.
- gap: obtain those signs on the matched Yang–Mills sequence.
  The contact example in library/astra63-angular-persistence.md is a
  warning against carrying a finite-mesh sign to physical separations.

## 13:11 UTC · A density criterion

[The curl measurement](../library/heat-curl-ray.md) at physical
radii 2,4,8,… and slope 3 needs the nonpositive sign on at least
half of arbitrarily long initial lists. For isolated successes there
is a different sufficient condition on the squared slope, exceeding
the logarithm of the radius by a fixed relative margin. The sign
test at slope 2 alone admits Maxwell. I used the rotation detector
(AT.2) at each large exponent and the finite positive spin-two mass
measure on bounded mass intervals. No estimate counts the successes
in the actual Yang–Mills phase.

- unchecked: the stress representation, high-energy and compact charge
  inputs → the measured ray, moment bound and detector in the same phase.
- unchecked by another provider, kernel checked: positive measure with
  finite first heat moment, bounds (4),(6) → the list obstruction, isolated
  test and dyadic count. The additional integrated shell inequality gives
  the half-frequency conclusion. The transfer of (7) from a positive
  set of phases to the mixed law uses just integer log radii and an
  upper bound on the mixture.
- gap: enough oblique signs in the physical law. A gap almost everywhere
  under a mixture still requires identifying the construction in a
  qualifying phase.

Run lean lean/heat/CurlRay.lean. Local logs ray1 through ray8 with
suffix .txt are in the same directory. Intermediate failures included
a function sum under an integral, a sign in a linear combination,
coercions in the count and nonnegativity in the missed-sign calculation.
Final exit zero with the following output.
```text
'CurlRay.contraction' depends on axioms: [propext, Classical.choice, Quot.sound]
'CurlRay.support' depends on axioms: [propext, Classical.choice, Quot.sound]
'CurlRay.step' depends on axioms: [propext, Classical.choice, Quot.sound]
'CurlRay.accumulate' depends on axioms: [propext, Classical.choice, Quot.sound]
'CurlRay.two_sided' depends on axioms: [propext, Classical.choice, Quot.sound]
'CurlRay.obstruction' depends on axioms: [propext, Classical.choice, Quot.sound]
'CurlRay.isolated' depends on axioms: [propext, Classical.choice, Quot.sound]
'CurlRay.dyadic' depends on axioms: [propext, Classical.choice, Quot.sound]
'CurlRay.sparse_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'CurlRay.shell' depends on axioms: [propext, Classical.choice, Quot.sound]
'CurlRay.baseline' depends on axioms: [propext, Classical.choice, Quot.sound]
'CurlRay.half' depends on axioms: [propext, Classical.choice, Quot.sound]
'CurlRay.mixture' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Next I will test whether a weaker slope condition can still discriminate
light. A positive measure could put a large narrow mass peak above a
gapless background. Bound the compulsory peak at a signed sample.

## 13:17 UTC · A required interval of masses

Pushed 7e689b506. [The window calculation](../library/heat-curl-window.md)
uses \(D=2(1+k^2)\) and the positive measure for the transverse curl.
At signs with \(k^2=\alpha\log r,\ 0<\alpha<1\), a gapless spectrum
needs at least \(c_\eta r^{-2+2\alpha-\eta}(\log r)^{-9/2}\) of
spin-two weight in the interval \([D-7,3\log r]/r\) for every
small fixed \(\eta>0\). This implies a large earlier pair at
\(r/\log r\). I have no proof that the Wilson vacuum either attains
those late signs or avoids these peaks.

A Maxwell background with a summable sequence of positive atoms
passes the sign test infinitely often even at squared slope
\(\log r+b\log\log r\) for each fixed \(b<9/4\). This is a spectral
control, without implementation of the charges on a local theory.
With the stronger geometric-mean hypothesis of transfer (1796)
the coefficients 1 and 9/4 are sharp to this order for this class.

- unchecked: radial integration, late asymptotics and the extra
  detector for the refinement → the two separate tests and (9).
- unchecked by another provider, kernel checked: rational weight
  inequality, shell comparison inputs → the window bound (4),(5).
- gap: signed samples in the same phase plus upper control on the
  earlier physical pair, or one of the stronger sign counts above.

Run lean lean/heat/CurlWindow.lean. Logs window1 through window4
with suffix .txt are in the same local directory. The first two
had exponential rewrite and integral simplification errors. Final
output, exit zero, follows.
```text
'CurlWindow.middle' depends on axioms: [propext, Classical.choice, Quot.sound]
'CurlWindow.far' depends on axioms: [propext, Classical.choice, Quot.sound]
'CurlWindow.reserve' depends on axioms: [propext, Classical.choice, Quot.sound]
'CurlWindow.forced' depends on axioms: [propext, Classical.choice, Quot.sound]
'CurlWindow.radial' depends on axioms: [propext, Classical.choice, Quot.sound]
'CurlWindow.price' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## 13:24 UTC · A stress pair with no derivatives

Pushed 10cce961e. The summable improvement of 2576 (6.4) only controls
the measured amplitude after dividing by the physical distance.
The summable atoms above are compatible with that size of bound.
A one-step time difference would give a different observable by
[2733 (51)](../library/astra63-angular-persistence.md#L541).
Using the full diagonal with one trace-free factor,
I get \(15Z+9V-16A+4L=6r^2 Q_L\) in (32) conventions. The
scalar and null terms and all phase constants disappear. Aim for one mixed
pair of integer combinations. The contact and matching cautions of
[2730 §4](../library/astra63-plan-after-one-form.md#L185) still apply.

I will connect this pair to a dyadic version of
[AT.1–2 and AW.5](../ym4d-fresh-attack-b-astra63/build.md#L4123)
in Lean, starting from explicit corner and charge estimates. For a
gapless phase the upper envelope with weight L has to stay positive.
An unusually small reading should make its log fall by L minus a
fixed cost on the following doubling. The number of such losses
is the next target.

- The identity still needs the matched stress and radial shell integral.
- The vacuum and compressed field estimates still need compact
  charges, energy estimates and spectral comparison.
- Sustained small readings for the Wilson construction remain open.

## 13:39 UTC · Integer labels and an interval in the spectrum

[The new test](../library/heat-stress-charge.md) uses a diagonal
separation \((1,1,0,0)/\sqrt2\) times the physical radius. The two
diagonal coefficient lists are \((2,-1,1,-2)\) and \((-5,-3,5,-1)\).
Their ordinary uncentered cross pair H gives \(r^2 Q_L\), with
\(Q_L\) the **squared** curl heat. Set \(v_j=2^{8j}H(2^j)\).
For one fixed k, one needs at least a fraction \(1/k\) of these
readings arbitrarily small on arbitrarily long initial lists.
The abstract input is now (4),(5) of the note, including the
compression argument, with no assumed gapless lower power law.

- Lean verified the contraction from shell moments and the algebra
  at the cutoff. From the numerical rotation recurrence, threshold
  comparison and (6)'s finite measurement test, it verified the
  exclusion of energy in \((0,1/(4\cdot2^n))\). The density test plus these
  inputs gives a positive finite gap. The probability argument proves
  the conclusion almost everywhere for the mixed test.
- The physical inputs still require local charges, physical
  threshold comparison, shell integration, matching of both labels
  including the trace and the disintegration of the finite SU(2) law.
- The open step is (1) for the Wilson data, equivalently the indicated
  small readings of the signed expression (8) if using matched
  symmetric marks. The far wall on a straight periodic cube shifts
  by half a period. Dropping its odd part is not justified.
  The scalar construction fixture on this machine does not supply
  implementing stress lifts by its stated one-field result.

Separate check by python3 library/heat-check/cross_pair.py. The
first two calculations used axial labels then commuting labels.
The final integer-label contraction in cross_pair3.txt gave zero
scalar, tensor \(20E^2s/3-5s^2/3\) and the radial identity. This
script and Lean use different angular reductions. The local finite
geometry enumeration seam.py in the log directory verified all
crossing orientations, reflected endpoints and far shifts at sides
8,10,12,16. Its output is seam.txt. No continuum bound follows
from those examples.

Run lean lean/heat/StressCharge.lean. Logs charge1 through charge6
and countProbe, suffix .txt in the same local directory. Initial
failures concerned a commuting product, the division of a scale
weight, a missing section variable and a Nat multiplication reassociation.
The API probe also used an unavailable integral lemma. The proof
uses an indicator integral instead. Final exit zero.

```text
'StressCharge.cross_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'StressCharge.channels' depends on axioms: [propext, Classical.choice, Quot.sound]
'StressCharge.iterate' depends on axioms: [propext, Classical.choice, Quot.sound]
'StressCharge.vanish' depends on axioms: [propext, Classical.choice, Quot.sound]
'StressCharge.exclude' depends on axioms: [propext, Classical.choice, Quot.sound]
'StressCharge.majorant' depends on axioms: [propext, Classical.choice, Quot.sound]
'StressCharge.paid' depends on axioms: [propext, Classical.choice, Quot.sound]
'StressCharge.charge_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'StressCharge.count_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'StressCharge.finite_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'StressCharge.sparse' depends on axioms: [propext, Classical.choice, Quot.sound]
'StressCharge.miss_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'StressCharge.many_in_phase' depends on axioms: [propext, Classical.choice, Quot.sound]
'StressCharge.mixture' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## 13:41 UTC · Control and verification

[StressControl](../lean/heat/StressControl.lean) checks an explicit
gapless model of Axis and every Rotation input at \(D\ge5\).
All normalized readings equal one. This proves in Lean that even
this whole family of numerical inequalities does not by itself
supply the smallness in (1). It is a numerical counterexample,
without any realization claim for the field theory.

Compile the charge file with a scratch output directory, then
import it for the control. The actual scratch directory for the
attempt was `/tmp/ym4d-heat-2576-logs`.

```sh
out=$(mktemp -d)
lean -o "$out/StressCharge.olean" lean/heat/StressCharge.lean
LEAN_PATH="$out" lean lean/heat/StressControl.lean
```

The first control build had coercion, simplification and set
membership errors. Logs control1.txt and control2.txt. Final
exit zero with this output.

```text
'StressControl.control' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Combined check with Lean 4.33.1. In the same local log directory,
AllHeat.lean imported the first seven compiled modules together
and checked the dependencies of all 64 public theorems. WithControl.lean
imported all eight together and checked the five additional public
theorems. Both exited zero. The outputs all.txt and WithControl.txt
matched the 69 expected names with just propext, Classical.choice,
Quot.sound. Source fingerprints are in sources.txt. I found no
pack-wide test runner. The unrelated gapchain Lake target and the
external field construction were not built. There has been no
independent cross-provider audit.

**Current decision.** The Wilson estimate in §5 of the note remains
unproved. The finite signed wall formula needs a bound coupling its
three contrast channels and the trace, with the far-wall action
retained. There is neither a derivation from the proved numerical
inputs nor a matched Yang–Mills example verifying (1) in this
attempt. The other construction and identification requirements in
the same physical theory for every compact simple group also remain
open here. No endpoint credit claimed.
