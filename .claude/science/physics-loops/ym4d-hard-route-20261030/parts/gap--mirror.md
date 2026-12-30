lead: OpenAI/GPT-6/configured mirror-20261230
lease_until: 2026-12-30T08:59Z

# Periodic cuts for the Wilson stress pair

## State of attack

**Open.** The strongest conditional reduction here is the
[single smooth test](#0858-utc--a-contraction-criterion-with-smeared-matching).
It compares two ordinary finite Wilson sums on adjacent scales.
No proof of their contraction or the physical matching. The
[reflection identity](#0745-utc--exact-power-of-an-antipodal-cut),
[time estimates](#0835-utc--discrete-recovery-and-the-missing-weight)
and [large-β estimate](#0825-utc--volume-independent-large-coupling-estimate)
are finite results. None establishes the continuum mass gap.

2026-12-30 07:37 UTC. Starting at 1307a1b53709ba448c4ab89c0bc7720bbf19cba8
on astra/mass-gap-mini. No user deadline. Research only. The target is
[§0.1](../library/cmtev-contract-r8.md#01-done-the-clay-contract), including
a positive finite mass on the full physical space in the same theory as
E, F and S, for every compact connected group with simple Lie algebra.
The gap lies outside the claim of CA-I Theorem 0 per
[port map F1](../library/port-map.md). No change to the endpoints.

## Repo search

Searched the supplied branch with rg for opposite planes, projections onto
both planes, periodic predictions, reflection positivity and conditional
planes, including FINISH, open-core, l17c, open-registry, library, parts
and Lean. [WilsonPair](../lean/oblique/WilsonPair.lean) uses separated
supports. In the [last experiment](gap--front.md#0518-utc--why-two-opposed-planes-require-care)
the antipodal cuts interlace. The two-projection shortcut lost part of
the correlation on a sign ring. The missing Wilson estimate is open here.
Only the local campaign branch is advertised. No main, planning ref or
PR inventory available. Used methodology files matched by git blob hashes
to this revision. Checked the registry. None of Lattice, Qubit, Admissibility,
Record, scale reference, kinetic isotropy or realized state is a premise.
No fit, known mass or unproved physical identification allowed.
[Clay](https://www.claymath.org/millennium/yang-mills-the-maths-gap/) and
[Osterwalder and Seiler](https://www.sciencedirect.com/science/article/pii/0003491678900398)
were search context only, no external result used in a proof.

## Obligations

- gap: uniform control of the transverse signed pair in the Wilson
  refinement regime. First test the periodic correction on finite rings.
  Seek a bound using the same pair at macroscopic separation. Preserve
  the opposite path or move the conditioning surface if this fails.
- gap: simultaneous field normalization and charge estimates. Seek an
  exact normalization by reflection for the actual finite Wilson mark.
- gap: common continuum vacuum with field, short-distance and spectral
  identifications. A lattice bound alone gives none of these.

This attempt targets upstream support for G. Local build directory
/tmp/ym4d-mirror, machine Lean wrapper 4.33.1, branch-local lock.
Machine and push preflight passed, no model floor test or ulimit cap.
The vocabulary YAML is unavailable in this partial clone.

## 07:39 UTC · Finite tests to try

For a sign ring or a symmetric nonnegative transfer T on N=2H slices,
let X be one real site test, C(t)=E[X₀ Xₜ]. Take u=E[X₀ | 1,1+H],
v=E[X₄ | 3,3+H] with slice numbers after the bar. Test
|C(4)−E[uv]| ≤ C(H) with a nonconstant odd test, H even and at least 4.
A strict violation argues for keeping a conditional variance term.
Check the controls E[u²]=E[v²]=C(2), E[u X₄]=E[X₀ v]=C(4) first.
Tests are diagnostic only. Separately try to control every function of
a *single* distant plane by reflection through a closer pair of opposite
planes. This avoids interlacing. The open issue is joint dependence on
two planes even when predictions from either distant plane are small.

## 07:42 UTC · Dependence on two planes

The test script /tmp/ym4d-mirror/test.py uses powers of a transfer
matrix to sum the four retained slices with rational arithmetic.
All controls passed. No hit in the first generated cases, then a
violation at H=8 for rows (7,5,1,1), (5,7,1,1), (1,1,6,6),
(1,1,6,6) and f=(1,−1,2,−2). See log/test2.log. The even block
in the two pairs of states has diagonals 12 and off-diagonals 2,
the odd block has diagonals 2 and 0 with no mixing. Nonnegative
spectrum alone gives no immediate proof. This is a diagnostic,
no Wilson conclusion or decision to abandon the estimate. The
numeric lock worked, nice reported setpriority denied. Neither
this computation nor a search hit is a proof input.

New construction for the finite Wilson law, N=2H. Cut at s and
s+H with the origin in the open half between them. Use a Depth
whose layer 3 is precisely these walls. A full site layer includes
a time link on each wall, and these links do not stay fixed under
reflection. The proposed remedy is to gauge them separately from
the next slice. If the prediction really depends only on spatial
links, reflection exchanges the marks while fixing the prediction.
Then its exact squared norm should be the signed pair at 2s. This
would give normalization at every coupling without an input about
the power of a box prediction. Prove this first in Lean.

Checked all 221 heat and oblique source hashes against the previous
five batch manifests. Using their individual module caches in development.

## 07:45 UTC · Exact power of an antipodal cut

Lean 4.33.1 accepted [WilsonTime](../lean/oblique/WilsonTime.lean),
[WilsonTimeLaw](../lean/oblique/WilsonTimeLaw.lean),
[WilsonTimeSlab](../lean/oblique/WilsonTimeSlab.lean) and
[WilsonTimePower](../lean/oblique/WilsonTimePower.lean). All 14
axiom reports use only propext, Classical.choice and Quot.sound.
Passing files in log/ have suffixes 29R7ML, PXFMc4, 4AmLBa and
70myJW respectively. Earlier builds needed the second cyclic
permutation on a reflected face, explicit right Haar invariance,
annotations on site subtraction and qualification of Fold.gauge.

Let N=2H, 3≤a≤H−3, b=a+H. Use any second countable GaugeModel
with continuous cyclic inversion-invariant normalized real trace
and any real β. Write Mₜ for the mark at t e₂. Let F be the
prediction of M₀ given the link origins with time in [a,b].
Time.spatial makes F a function of spatial links on the two
walls only. Time.identity proves

    E[F²] = E[M₀ M₂ₐ].

A gauge one slice after each wall sets the outgoing time links
there independently. Reflection of a time link also shifts its
origin. Its inverse and the cyclic trace preserve the energy,
and the corner average removes the shift in the mark. Thus F is
fixed by reflection. Pair M₂ₐ against F using the exterior test
identity, then reflect back and use the projection identity. In
particular there is no assumption here on how well the second
wall predicts the first. One check by a different calculation in
the sign-ring tests summed the conditional squares using matrix
powers. This does not check SU(2) or supply cross-provider review.

Next quantify simultaneous use of two such cuts. The identity
only treats one at a time. Try to charge any loss to the excess
prediction from bringing the far wall closer, without the raw
variance of M₀. Physical decay, normalization and identification
remain open.

## 07:46 UTC · The longer exterior

Work with N=2H and 3≤a, 3a+3≤H. Keep the near wall at a.
Extend the exterior [a,H+a] through H+3a, giving a new prediction
F on a,H+3a. Denote the old prediction by u and reflection about
2a by θ. Put C(t)=E[M₀ Mₜ]. Check these identities in Lean.

    E[F θF] = E[u θF] = E[F θu] = C(4a)
    E[u θu] − C(4a) = E[(F−u) θ(F−u)]
    |E[u θu] − C(4a)| ≤ E[F²] − C(2a).

The RHS of the last line would only charge sensitivity to moving the
far plane by 2a, with no cost for predicting the near plane. Another
test is to control the excess by successive contractions on single
far walls with the near plane fixed. This might allow a volume-first
limit if the contractions persist uniformly as the period grows.

## 07:49 UTC · Correction proved and a replacement estimate to test

Lean accepted [WilsonTimeTest](../lean/oblique/WilsonTimeTest.lean)
and [WilsonTimeCross](../lean/oblique/WilsonTimeCross.lean), all eight
axiom queries standard. See logs xBpJ4h and CAq7co after removing
unused variables and a simp argument. The three statements at 07:46
hold. The reflected long prediction reads times 3a,H+a and the
reflected short one reads 3a,H+3a. Both are in the longer exterior.
This proves the mixed pairings, even if one pair or both vanish.

For any b from H+3a to N−4 write f and g for the predictions on
[a,b] and [a,b+1], respectively. The new target on the actual field is

    E[(f−u)²] ≤ (1−δ) E[(g−u)²].

Try replacing only time b by a fixed Haar sample. It leaves g and u
fixed, turns f into a function of a and the sample, and so kills the
integrated cross term with g−u. If the density pays a fraction δ for
that replacement, the innovation E[(g−f)²] pays at least δ E[(g−u)²].
First prove an explicit all-β bound for δ with the cost of one plane.
A cost exponential in area will deteriorate on cubic tori. Seek a
version charging only actual mean squared errors under replacement.
Test by summing a finite ring before relying on the derivation.

## 07:50 UTC · Independent sum

The check in /tmp/ym4d-mirror/check.py enumerated the full sign ring
for four choices of (H,a) and four bond weights, including zero
coupling and an antiferromagnetic example. On all 16 the exact
defect held and was bounded by the excess. Wherever b+1<N the
replacement inequality held with δ the squared ratio of smaller
to larger bond weight. See log/check1.log. This is a Markov-chain
control with site marks. No Wilson, continuum or proof input.
The priority adjustment again reported denial. Lock released.

## 07:54 UTC · A finite Wilson estimate at every real coupling

Lean checked [WilsonTimePrice](../lean/oblique/WilsonTimePrice.lean),
[WilsonTimeReplace](../lean/oblique/WilsonTimeReplace.lean),
[WilsonTimeDrop](../lean/oblique/WilsonTimeDrop.lean) and
[WilsonTimeError](../lean/oblique/WilsonTimeError.lean).
The nine axiom queries returned only the same three standard axioms.
Logs gzwIIO, xxs77V, mWwBQa, qJfNic. Earlier attempts needed a
space after an absolute value, an explicit continuity hypothesis and
an explicit integral for the square.

In addition to the 07:46 hypotheses take |normalized real trace|≤1.
With δ=exp(−64 |β| N³), Window.error gives

    |E[u θu] − C(4a)| ≤ (1−δ)^(H−3a−3) (16−C(2a)).

Only times b and b−1 can anchor faces affected by replacing all
outgoing links at b. There are at most 32 N³ such faces, allowing
all 16 ordered direction pairs at both times. Heat bath averaging
is unnecessary. Swap this slice with its independent Haar copy.
At each field the ratio of the new to old weight is at least δ.
The squared innovation after replacement, averaged over the old
law for each fixed substitute, is at least the squared error of g
against its optimal earlier predictor u. Indeed the modified f now
reads only a, g is unchanged, and u is its projection onto the
short exterior. Integrating in the substitute proves far_drop.
Iterate up to N−3, paying E[M₀²]≤16 at that end. The proof also
works for one arbitrarily large jump per step. At zero steps the
coefficient is one, even at β=0.

This answers the finite error question with a volume-dependent
price. At fixed nonzero β, the exponent H−3a−3 grows at most
linearly, whereas δ vanishes exponentially in N³. This estimate
does not give a small error in the physical regime. Next use
the original measure to price a variance on a selected subset of
planes. No Wilson-independent-slice assumption in that test.

## 07:59 UTC · Alternative to the uniform minorization estimate

Try a two-sided estimate using averages in the original law. Retain
[a,H+a] throughout. Start with M₀ and alternately resample the
unretained even and odd time slices from their Wilson conditional
distributions. For any iterate f after one such step use v obtained
by averaging f over the complementary step with β reset to zero.
This erases every input of f except the exterior. Candidate bracket

    E[f²] − E[(f−v)²] ≤ C(2a) ≤ E[f²].

Neither end contains a price for replacing all links on a plane.
For convergence at fixed cutoff, compare the Haar error to the
Wilson error under the complementary step. Compactness and strict
positivity should suffice for this use only. Try to feed finite
brackets, at unrelated iteration counts at each cutoff and scale,
into the physical gap implication. An outstanding question is whether
the two bracket ends at successive scales can be compared uniformly
without putting in the desired decay.

## 08:03 UTC · Finite bracketing without a density factor at either endpoint

[WilsonTimeColour](../lean/oblique/WilsonTimeColour.lean) defines the
two conditional updates. At n=0 retain the exterior and all even times.
At odd n retain the exterior and all odd times. The two sets intersect
in precisely the exterior, even across the periodic seam. This holds
for outgoing links too. [WilsonTimeBracket](../lean/oblique/WilsonTimeBracket.lean)
proves the 07:59 estimate. Every step preserves pairing against
any exterior test, in particular against u and v. Thus with fₙ
the output after n+1 updates, Uₙ=E[fₙ²], Dₙ=E[(fₙ−v)²],

    Uₙ−C(2a) = E[(fₙ−u)²] ≤ Dₙ.

[WilsonTimeCompare](../lean/oblique/WilsonTimeCompare.lean) and
[WilsonTimeConverge](../lean/oblique/WilsonTimeConverge.lean) use
d=min(weight)/max(weight)>0 on this compact field space.
The zero-coupling update producing v is the best approximation
under Haar on that set of retained links. Compare with the next
Wilson iterate under Haar, then change densities to obtain

    d Dₙ ≤ Uₙ−Uₙ₊₁
         ≤ Uₙ−C(2a) ≤ (1−d)ⁿ (U₀−C(2a)).

Thus Dₙ→0 at fixed cutoff. No order exchange with the physical
limit. Although d is extremely costly the bracket itself needs
no d. Lean logs CRx4ST, t6t2s8, IhQVS4 and SpiBPE. The 16 axiom
reports used only the same standard axioms. Fixed an implicit
finite measure requirement and a letI style warning. The base
replay of all 221 original modules passed with 721 axiom reports
and zero warnings. See log/base.log and out/ in the working directory
under /tmp/ym4d-mirror.

[oblique_mirror.py](../checks/oblique_mirror.py) independently
computed the pair by transfer eigenvalues for a three-site source
on sign rings and summed each update by conditional tables. All
16 cases × 10 stages passed with rationals. See log/mirror.log.
Priority adjustment denied again, memory check passed, lock released.
These are separate checks of the algebra on a different model only.
Next derive a scale test from these endpoints and assess possible
obstructions to obtaining its uniform bound.

## 08:05 UTC · One signal on a common pair of planes

Consider Jₐ(U) obtained from the predictor on a,H+a by translating
the field by −a along e₂. Goal E[Jₐ J_b]=C(a+b). If so, even
pairs are log-convex. Reflection in the period should then force
them to decrease up to the midpoint. For aₖ=2ᵏa₀ even, try

    Sₘ = ∑_{k<m} 256ᵏ C(2aₖ)
    Tₘ = E[(∑_{k<m} 16ᵏ J_{aₖ})²]
    Sₘ ≤ Tₘ ≤ (1+512/15) Sₘ.

The point of the upper estimate is that a single collective test
would have the same critical rate as the diagonal sum. Use the
charge recursion to ask whether no gap forces linear growth of
either sum in reference units. No mixed-distance matching input
planned. The issue would become proving sublinear growth.

## 08:11 UTC · Conditional dichotomy

Lean verified the 08:05 identities and inequalities. For every 3≤a,b≤H−3
translate Jₐ back to a,H+a and test against the shifted J_b,
which reads only these same walls. Replace the first prediction
by the original mark. Translate the second prediction back to
b,H+b and reflect in b. This moves the other mark to b+a, proving
the Gram formula. Cauchy–Schwarz gives C(a+b)² ≤ C(2a) C(2b).
To bound C(2b) on [a,H−a], reflect a maximizer k to k≤H/2,
then compare with a and 2k−a. This also works at zero. Thus all
off-diagonal terms in Tₘ are nonnegative and the terms with higher
index k+1 are bounded by the k-th diagonal times 512/15 including
both orientations. See [gram](../lean/oblique/WilsonTimeGram.lean),
[order](../lean/oblique/WilsonTimeOrder.lean),
[dyadic](../lean/oblique/WilsonTimeDyadic.lean) and
[sum](../lean/oblique/WilsonTimePacket.lean).
Logs euv2XX, Hi2ddV, A8pj0N and 4PXh0g. Fixed shadowed parameters,
a reflection rewrite, an ambiguous move and several rewrites on sums.

Now specialize to aₖ=shell c k. Put Zₖ=(p.u (R (k+8))).Z.
Assume the same Axis, Rotation with D≥6 and curl matching as in
[TransversePeak](../lean/oblique/WilsonTransversePeak.lean),
and a single normalization wᵢ² Cᵢ(2aₖ)→Zₖ at every fixed k.
All are unconstructed physical inputs. Let Cref=C(2a₀).
For no gap, the charge inequalities give

    4 W(m+8) + 3m floorW ≤ 4 W(8) + factor(8) ∑_{k<m} 256ᵏ Zₖ.

Indeed four times the next envelope is at most the preceding
one plus the individual contribution. Each preceding envelope
is above floorW. For some ε>0, for all sufficiently large m,
eventually in cutoff εm Cref < Sₘ. No positive reference limit
or uniformity in m needed. Sₘ≤Tₘ when room holds on the list.

For the converse assume in addition that almost every heat energy
of p is a positive member of the physical energy set, Z₀>0,
room eventually at every k, and a nontrivial cutoff filter.
Under a gap the dyadic sequence 256ᵏ V(R(k+7)) contracts by at
least half eventually. By the tangent inequality for heat and
5Z≤V+2H, H≤D in the shell table, this sequence dominates the
summands in the last display. The diagonal cumulative signal is
bounded. Therefore there exists B>0 such that for each m, eventually
in cutoff Tₘ < B Cref. Under these hypotheses this bound, Gap A,
and the following sublinear test are equivalent.

    For every ε>0, for arbitrarily large m, frequently in cutoff
    Tₘ ≤ εm Cref.

See [growth](../lean/oblique/WilsonTimeGrowth.lean),
[transfer](../lean/oblique/WilsonTimeGap.lean),
[tail](../lean/oblique/WilsonTimeTail.lean) and
[dichotomy](../lean/oblique/WilsonTimeDichotomy.lean).
Logs zFjxca, GzvTr9, epUqzj and f1KKdY. Fixed a zero successor,
an incorrect shell projection and the namespace of the tangent
inequality. All 29 axiom reports for these eight files standard.

No proof of the sublinear test, no construction of the matching
or physical charge data. Next check whether finite alternating
updates suffice on both sides, with no growth assumption on the
required number of updates. Test the critical control with a
periodic image term before using positivity for a decay rate.

## 08:14 UTC · A finite test and a gapless control

[WilsonTimeStage](../lean/oblique/WilsonTimeStage.lean) and
[WilsonTimeFinite](../lean/oblique/WilsonTimeFinite.lean) show
that under the same physical hypotheses the following is equivalent
to Gap A. For some B>0, for every m, eventually in cutoff there is
a finite n such that

    ∑_{k<m} 256ᵏ Uₙ(k) < B (Uₙ(0)−Dₙ(0)).

The functions Uₙ,Dₙ are the two quantities from 08:03 on the
slab for each k. One n suffices for the list because the inequality
is strict. The test uses conditional integrations over sets of
links and ordinary Wilson expectations. It is not an exact arithmetic
algorithm for those integrals. Sufficiency does not use the positive
reference limit or spectral support. Logs 2bCuJP and YwcwUt.

[WilsonTimeCritical](../lean/oblique/WilsonTimeCritical.lean) and
[WilsonTimeBoundary](../lean/oblique/WilsonTimeBoundary.lean) check
a limit to this method. With the gapless numerical model of
[WilsonControl](../lean/oblique/WilsonControl.lean), define for
0<t<2H

    F(t)=1/(3t⁸),   K_H(t)=F(t)+F(2H−t).

There is no choice of value at coincidence intended here. For
arbitrary real coefficients and times in (0,H), K_H(tᵢ+tⱼ)
has a nonnegative quadratic form. Both parts are integrals of
squares, one at tᵢ and one at H−tᵢ. It is symmetric in the period
and has the same fixed-distance transverse limit as that control.
The heat law obeys the positive energy support condition and
the reference is positive. In the limit ∑_{k<m} 256ᵏ Zₖ=m Z₀.
Already at finite H≥R(8) the sum is at least half m times the
reference on lists that fit. These abstract properties allow
the critical rate. This check provides no Wilson matching,
no local field construction, and no counterexample to a Wilson
estimate. Logs SvYYnK and xAQhPi after correcting the treatment
of a local definition and a sum over a range. Fourteen standard
axiom reports across these four files.

## 08:17 UTC · Testing the large-β input

The first 26 new Lean modules passed the grouped replay. All 247
source hashes verified, 811 distinct axiom reports. See log/audit.log.
The Python regression log covers all 13 oblique scripts including
the earlier sign-ring result. The priority request failed again.
Process inspection by ps is unavailable. Kernel replay of MirrorBatch
was launched separately under the machine lock.

The critical control calls for a Wilson input. Try to exploit the
actual Boltzmann weight for β>0, at arbitrary N. If each of the
four links lies in a neighborhood O of the identity the face
energy is at most δ, by continuity and trace(1)=1. Write h for
its normalized Haar volume. For V sites, the proposed bounds are

    h^(4V) exp(−16βδV) ≤ Z ≤ exp(−β E[action]).

The first uses an overcount of all oriented pairs at every site.
The second should follow by a tangent at the mean. If confirmed
this will control unnormalized pairs uniformly in the volume,
with the normalization problem still to be addressed.

## 08:25 UTC · Volume-independent large-coupling estimate

The first extra kernel replay stalled. The checker uses Lean.findSysroot, which calls
lean --print-prefix if LEAN_SYSROOT is absent. The machine's Lean
wrapper then waits for the same lock. Confirmed the waiting parent
and checker with lsof. A direct TERM attempt on the identified
checker was denied. Interrupted that command through its session,
then set LEAN_SYSROOT to the pinned installation for leanchecker.
It finished with exit 0 under the same lock. See log/leanchecker2.log.

Both 08:17 bounds hold for the actual Wilson model. For β>0,
normalized real trace continuous, equal to one at the identity
and bounded in absolute value by one, with the usual second
countability, for every site y,

    |E[M₀ M_y]| ≤ 256δ − (64/β) log h.

Indeed for each field the sum of absolute marks over all sites
is at most four times its action. Each of the four corner averages
summed over all sites counts just one orientation of faces. Use
|M_y|≤4 and translation invariance. The upper bound on Z follows by
integrating the tangent bound for exp(β(action−E[action])) against
the weight. Since h>0 for each fixed δ>0, the bare pair goes to
zero as β→∞ uniformly in all sites and periods. See
[pressure](../lean/oblique/WilsonTimePressure.lean),
[Haar mass](../lean/oblique/WilsonTimeHaar.lean),
[comparison](../lean/oblique/WilsonTimeCold.lean),
[marks](../lean/oblique/WilsonTimeFace.lean) and
[uniform limit](../lean/oblique/WilsonTimeWeak.lean).
Logs YRLQBW, IAgWuV, xsoXZh, hWmRwh, iET5Fm.

For SU(r), r≥2, the following holds for every β>0, y and period.

    β |E[M₀ M_y]| ≤ 768r(1+3r) + 128r² log(2β+3).

Divide the real and imaginary entry ranges into 2m+1 cells per
component with m=ceil β. Matrices with the same label differ
entrywise by at most 2/m. Their relative matrix and inverse
differ entrywise from the identity by less than 3r/m. Translate
this open neighborhood by a representative of every occupied
cell to cover the group. This gives h≥(2m+1)^(−2r²). For four
links in the neighborhood take δ=(1+3r)3r/m. The finite Haar
calculation has no asymptotic or fitted constants.
See [cover](../lean/oblique/WilsonTimeCover.lean),
[matrix](../lean/oblique/WilsonTimeMatrix.lean),
[rank](../lean/oblique/WilsonTimeRank.lean) and
[estimate](../lean/oblique/WilsonTimeWeakSU.lean).
Logs 7NO5Gf, 3NW6Zh, levLZJ, 0JjUV4. Earlier attempts corrected
the integral of a sum, a mark unfolding, continuity of matrix
entries and the induced topology. All 30 axiom reports standard.

The estimate has no improvement with y. For a positive matched
limit z, necessary proves that eventually w² times the displayed
right side exceeds βz/2. A rapidly increasing field normalization
is consistent with this constraint. The estimate does not bound
Sₘ in units of Cref. An additional gain at physical separation is
required.

## 08:30 UTC · Time differences

PressureBatch and leanchecker passed. Through the large-β estimate
there are 256 sources and 841 distinct axiom reports. See
log/extra_audit.log and log/leanchecker3.log.

Let f(a)=C(2a), Δf(a)=f(a)−f(a+1). On a period 2H the official
Wilson pair satisfies Δᵖf(a)≥0 for a≥3 and 2a+p≤H. For even p=2q
the value is the squared norm of the order q difference of the
common-plane predictors Jₐ, increment two. For odd p take
b=H−p−a. Reversing a difference gives the sign (−1)ᵖ. On [a,b)
the next even difference is nonnegative, so the starting value
is at least its negative. Lean logs BJ1ELH and pIx9zn after
fixing recursion rewrites.

Try to measure the required gain using a local difference of
order eight. For step t write Dₜ=1−shift(t). The proposed
comparison is between t⁸ Δ⁸f(t) and f(t) on dyadic shells.
The forward estimate can use the same difference with step t/16.
For recovery try Q(t)=∑_{j<8} Dₜʲ f(t). Formally Q(t) is
(1−Dₜ⁸)f evaluated at zero, with the contact term cancelled.
Then Q(t)−Q(2t) is a sum of 255 shifted eighth differences.
This would allow an endpoint limit with just Zₖ→0, avoiding
any rate assumption at large time. This is a proposed reduction.
A bound making the resulting critical quantity small is open.

## 08:35 UTC · Discrete recovery and the missing weight

Take tₖ=shell c k, Cₖ=f(tₖ)=entry c G k k and

    Aₖ = tₖ⁸ Δ⁸f(tₖ) = tₖ⁸ E[(∑_{d=0}⁴ (−1)ᵈ choose(4,d) J_{tₖ+2d})²].

The second form denotes the fourth recursive vector difference
of [product](../lean/oblique/WilsonTimeDifference.lean). This
form and the scalar difference do not require derivatives of a
continuum field. For k≤m assume room c (k+5) on the same lattice.
Then the following estimates hold for continuous cyclic symmetric
trace and arbitrary β.

    0 ≤ A_{k+1} ≤ 16⁸ (Cₖ − C_{k+1})        (k<m)
    ∑_{k<m} A_{k+1} ≤ 16⁸ C₀.

Indeed take h=tₖ/8. The coarse difference Dₕ⁸ f(tₖ) is a sum
of h⁸ fine differences, all at least Δ⁸f(2tₖ) by monotonicity.
It is bounded above by Dₕ f(tₖ)≤Cₖ−C_{k+1}. See
[sign](../lean/oblique/WilsonTimeSign.lean),
[coarsening](../lean/oblique/WilsonTimeStep.lean),
[local range](../lean/oblique/WilsonTimeShape.lean) and
[estimate](../lean/oblique/WilsonTimeGain.lean). Logs wHEnwD,
eG1u5T and SBE3JC. Fixed the simplification order for iterated
differences and an order index in the coarse drop.

The proposed Q calculation works. Lean defines Q(t)=f(0)−Dₜ⁸ f(0).
No estimate involving f(0) survives. Splitting each of the eight
steps at 2t into two at t gives

    Cₖ ≤ Q(tₖ) ≤ 8 Cₖ
    Q(tₖ)−Q(t_{k+1}) ≤ 255 Aₖ.

Consequently if B≥0 and 256ⁿ Aₙ≤B for k≤n<j then

    256ᵏ Cₖ ≤ 256 B + 8·256ᵏ Cⱼ.

See [doubling](../lean/oblique/WilsonTimeDouble.lean) and
[recovery](../lean/oblique/WilsonTimeRecover.lean). Logs hydT2k
and mB1Ymn after correcting an implicit induction index. At fixed
k and j first take a matched limit. The last term then disappears
as j→∞ by dominated convergence for positive heat energies. See
[vanishing](../lean/oblique/WilsonTimeVanishing.lean), log 3QgQH8.
The unweighted A sum alone gives no such bound on 256ⁿ Aₙ.
Next check the precise quantifier order for a local gap criterion.

## 08:38 UTC · Conditional fixed threshold

[Threshold](../lean/oblique/WilsonTimeThreshold.lean) and
[Local](../lean/oblique/WilsonTimeLocal.lean) establish the
following under the continuum, matching, support and positivity
hypotheses of the 08:11 dichotomy. Fix any ε>0 with
factor(8)·256·ε Z₀ ≤ floorW P. Then

    Gap A ↔ for every sufficiently large k, eventually in cutoff
            256ᵏ Aₖ ≤ ε C₀.

The cutoff threshold can depend on k. No convergence of Aₖ assumed.
On a fixed interval [k,j] intersect finitely many eventual sets,
apply recovery and pass to the limit on C₀,Cₖ,Cⱼ. Send j to infinity
with k held fixed. Thus factor(8)·256ᵏ Zₖ ≤ floorW P eventually.
If there were no gap then W would stay above floorW P while
decreasing at least floorW P/2 at every late step. Conversely a
gap makes the series in Z summable. Apply the drop bound at k−1
and strict comparison using Z₀>0. Logs KYMpTK and jpOLg7 after
resolving the ambiguity on diagonal and simplifying cancellation.

No estimate proving the right side in the Wilson refinement regime.
Checked [upper chain §4](upper-chain.md#4-no-constant-coupling-implication)
on the limitations of pressure at spatially constant couplings.
Test a bounded one-dimensional variation with a different exact
calculation. Take a transfer matrix with eigenvalues 1 and r, and
a label in {−1,0,1} on each site. Try a nonconstant conjugation
of the tilted transfer preserving every trace of a power, while
varying the separated correlations. Check coefficient positivity,
site reflection positivity and the local eighth difference.
This test is about information lost by a reduction, not a Wilson
model or an application of a bound on another branch.

## 08:44 UTC · Bounded transfer test

For 1/2≤r≤1, let T(r) have diagonal a=(1+r)/2 and off-diagonal
b=(1−r)/2. The symmetric matrices M_i for i=0,1,2 have entries

    16 M_0 = [[5a−4b,3b],[3b,5a+4b]]
    16 M_1 = [[6a,10b],[10b,6a]]
    16 M_2 = [[5a+4b,3b],[3b,5a−4b]].

On an N-ring the probability of a word is the trace of the
ordered product divided by 1+rᴺ. For a split ring fix the opposite
labels a₀,b₀, sum the interior words weighted by a real test to
a matrix X. The reflected test yields tr(M_{a₀} X M_{b₀} Xᵀ).
This is nonnegative by diagonal dominance, for every real X.
Lean [entries](../lean/oblique/WilsonTimeInk.lean) and
[reflection](../lean/oblique/WilsonTimeInkForm.lean) logs MqJLDH
and TPbW5v.

Put u=(1+z)/2, v=(1−z)/4 and U=[[u,−v],[v,u]]. Then

    ∑ zⁱ M_i = U T(r) Uᵀ,    Uᵀ U = s(z) I,
    s(z) = (5+6z+5z²)/16.

The probability generating function of the total label is s(z)ᴺ
for every real z, every N and every r. At z=1 this gives the
normalization. The centered label is i−1. In a split with m and
n intervening sites, m+n+2=N, its pair is exactly

    ((1−r)/4)² (rᵐ + rⁿ) / (1+rᴺ).

See [conjugation](../lean/oblique/WilsonTimeInkTilt.lean),
[word sum](../lean/oblique/WilsonTimeInkWord.lean),
[split sum](../lean/oblique/WilsonTimeInkSplit.lean),
[pair](../lean/oblique/WilsonTimeInkPair.lean) and
[differences](../lean/oblique/WilsonTimeInkDifference.lean).
Logs laNUvB, WEr9ya, RqDtyf, 6ET7SO and kitDnw. Corrected
matrix expansion order, an implicit finite-index test and the
returning power in the recursion. A separate integer sum over
closed binary paths in [oblique_ink.py](../checks/oblique_ink.py)
checked every coefficient, every separated pair and all fitting
forward eighth differences with unit increment for N=4,6,8,10,12
and four r values. See log/ink.log. The priority adjustment failed,
memory and preflight passed and the numeric lock was released.

Next test a mixture over r approaching 1. The target is one
mixing law, independent of N, with a lower bound for the local
observable in reference units at every fitting dyadic distance.

## 08:48 UTC · Same constant source at opposite sides of the local test

Let b≥1 be the reference, tₖ=b·2ᵏ and r(t)=1−1/(4t).
Use the previous ring with r=r(b) for the first law. For the
second, draw j≥0 with probability (63/64)·64⁻ʲ and then use
r=r(tⱼ). The mixing distribution is independent of N. Both
are positive normalized laws of bounded labels. The mixture
preserves the closed-half reflection inequality and the entire
generating function. For either law let f(t) be the centered pair
at separation 2t. For 4(tₖ+8)≤N the results are

    single     256ᵏ tₖ⁸ Δ⁸f(tₖ) ≤ 4(2ᵏ)¹⁶ exp(−2ᵏ/4) f(b)
    mixture    256ᵏ tₖ⁸ Δ⁸f(tₖ) > f(b) / (32·4⁸).

The first factor goes to zero uniformly in b. The second law
has f(b)>0. For the component matched to t=tₖ,
r(t)^(2t−1)≥1/2 and t(1−r(t)²)≥1/4. Thus t⁸ Δ⁸f(t) is at
least 1/(1024·4⁸ t²) for that component. All others contribute
nonnegatively. The factor 64⁻ᵏ pays precisely the remaining
six powers. The proof commutes the absolutely convergent sums
with each fixed finite difference.

See [rate](../lean/oblique/WilsonTimeInkRate.lean),
[mixture](../lean/oblique/WilsonTimeInkMix.lean),
[reference](../lean/oblique/WilsonTimeInkTail.lean),
[lower](../lean/oblique/WilsonTimeInkCritical.lean) and
[upper](../lean/oblique/WilsonTimeInkSingle.lean). Logs 9SCgvV,
x2gM9H, 4sfOws, NhSZO4 and r4F596 after fixing the exponent
argument, a nested division and reduction of a function limit.

This proves an exact obstruction for these one-dimensional
constant-source and positivity data. The mixture uses a hidden
common parameter. No claim of four-dimensional locality, a
common Wilson action, or a counterexample to Yang-Mills. In
particular the measures priced by the earlier large-β bound
are specific gauge measures. Their inhomogeneous responses
contain information absent from this test.

## 08:51 UTC · Avoiding point evaluation

TimeBatch passed together with the earlier batches. Through
bf127417b, 278 matched sources and 923 unique reports.
See log/final_audit.log and log/leanchecker4.log.

The axial match is a hypothesis about values at individual
separations. Convergence of Schwinger distributions by itself
need not give that. Try to remove it on a separate route.
For x in a fixed annulus, S=∑ x_i², take coordinate pairs
01,21,03. Write p=(x_i²−x_j²)² and d=S(S−x_i²−x_j²).
The FaceRay pair table gives exactly

    S² F_{ij} = p(P+V) + d(Z+V) − S² V.

Take c to be the vector cross product of the p and d columns,
D=∑ c_i. Then −D∑ c_i F_i should equal D² V independent of
P and Z. At x=(0,1/2,1/2,0) the determinant is nonzero.
Use a fixed smooth bump near that point times polynomial
weights. The three directions are coordinate permutations
of the same mark. Try to compare the resulting one annular
integral with V at its two endpoints and get a conditional
test using only smeared matching. No assumption that angular
matching follows from the earlier axial match or conversely.

## 08:56 UTC · One smooth annular test

[Angular](../lean/oblique/WilsonTimeAngular.lean) proves the
polynomial identity at every x with S>0. The nonnegative smooth
bump φ can be one at the stated center with compact support and
1/4<S<1 wherever it is nonzero. Put B=∫φ D² dx>0. Applying the
inverse permutations to the tests −φ D c_i and summing yields
one compactly supported smooth test ψ on the original 01 component.
There is no lattice rotation hypothesis. The permutations in this
argument preserve Lebesgue measure on the continuum displacement
space. For r=R(k+7)=2^(k+7), let F be the continuum shell table in
direction x with radial argument r√S. When the three integrands
are integrable,

    Iₖ = ∫ ψ(x) F_01(x) dx = ∫ φ(x) D(x)² V(r√S) dx,
    B Zₖ ≤ B V(r) ≤ Iₖ ≤ B V(r/2).

This uses heat monotonicity and the earlier bound on the transverse
value Zₖ. See [bump](../lean/oblique/WilsonTimeBump.lean),
[annulus](../lean/oblique/WilsonTimeAnnulus.lean) and
[change of variables](../lean/oblique/WilsonTimeSmear.lean).
Lean logs xdOp1N, y70m9X, PITkxE and t7nwm4 after fixing
finite vectors, an exponent rewrite and a support identity.

[Grid](../lean/oblique/WilsonTimeGrid.lean) takes a=shell c k
and defines the actual finite Wilson statistic

    Jₖ = a⁻⁴ ∑_{z∈[−a,a]⁴∩ℤ⁴} ψ(z/a) E[M₀ M_{z mod N}].

On grids satisfying room c k the periodic box distance of every
nonzero term is strictly above a/4. [Contract](../lean/oblique/WilsonTimeContract.lean)
proves 257 I_{k+1}<Iₖ eventually under a gap with nonzero
physical heat law, by pointwise exponential comparison on the
support of φ. Logs 1gjdJ1 and Y8m9dG.

## 08:58 UTC · A contraction criterion with smeared matching

[The sufficient direction](../lean/oblique/WilsonTimeSmoothGap.lean)
uses Rotation P, d≥6, the curl identity, FaceRay.Data, and Matches
for the single test ψ. Matches requires the three continuum
integrands to be integrable and wᵢ² Jₖ(i)→Iₖ at each fixed k, for
a common normalization. There is no assumption about the limit at
any individual displacement. If for every sufficiently large k,
frequently in cutoff

    257 J_{k+1}(i) ≤ Jₖ(i),

then Gap A. Indeed this gives 257 I_{k+1}≤Iₖ, so 256ᵏ Iₖ is
eventually below every positive threshold. Apply the charge
estimate to Zₖ using B Zₖ≤Iₖ. The choice of 257 gives a
strict geometric gain over 2⁸.

[The equivalence](../lean/oblique/WilsonTimeSmoothEquiv.lean)
adds a nontrivial cutoff filter, a nonzero heat measure and
its support on positive physical energies. With a gap the strict
inequality holds eventually in cutoff for every sufficiently
large k. [The critical calculation](../lean/oblique/WilsonTimeSmoothControl.lean)
gives Iₖ>0 and 256 I_{k+1}=Iₖ for every such test on the gapless
continuum table from WilsonControl, with integrability checked.
This last statement is about the limiting numbers only. Logs
nhGFTt, bPisLe and f0xu4x after including the rotation explicitly
and correcting density expansion.

[oblique_angular.py](../checks/oblique_angular.py) computes the
normal, vector and transverse traceless projections by matrix
products with S I−xxᵀ. With a deliberately asymmetric discrete
weight on 1168 displacements the integrated three coefficients
were exactly (0,371320986624,0), the middle equal to the
independently summed D² weight. This checks coordinates, signs and
the change of variables on a finite set. See log/angle.log.
Priority request denied, numeric preflight and memory check passed,
lock released. No physical matching or contraction is inferred.

## 08:59 UTC · Verification and open work

Science through a0ef9fe8667b31b7cb7ff58e3f939a52ba3c69e5 from the
starting revision above, pushed to the local origin. The 66 new
WilsonTime modules built individually. I also replayed the 287
Lean sources in lean/heat and lean/oblique in nine groups, checking
the source hashes against the replay manifests. No warnings in
the passing groups. All 954 distinct axiom reports list only
propext, Classical.choice and Quot.sound. All 233 reports for the
new modules agree with their individual builds. No placeholders.
leanchecker replayed MirrorBatch, PressureBatch, TimeBatch and
AngularBatch, each with exit 0. This uses the same Lean kernel.

Lean 4.33.1 at 819816b2e0a3bf405af45ae5c7af2491d8f5bee6,
fixture sa-ym4-lean-3932084a, mathlib at
0df444a360eaa60ab8c11dca51a86af692955474. WilsonDefinitions.lean
SHA-256 459555bb5c673a4d395d784b2e563dedcb99747299adee73d13fbe56b723c3f2.
For direct reproduction use a fresh output directory first in
LEAN_PATH with that fixture, follow the local imports in topological
order, and run `lean -R "$(dirname "$f")" -o "$out/$m.olean" "$f"`
with m the basename without extension. The combined replay preserves
external imports and closes file-local noncomputable sections.

Local artifacts in /tmp/ym4d-mirror include out/*.json manifests,
out/*.log build logs, log/angle_audit.log with hashes and individual
log names, and log/leanchecker2.log through log/leanchecker5.log.
All 15 oblique Python checks passed, the original twelve in
log/regress.log and the new three in log/mirror.log, log/ink.log
and log/angle.log. The separate calculations are diagnostics only.
No independent provider review. External Lean imports were reused.
No monorepo-wide suite or vocabulary lint in this partial checkout.
This is branch-local research, with no change to audited status.

**Remaining obligations, in order of direct relevance**

1. Prove the 257 comparison for the signed Jₖ on the physical
   refinement, even for SU(2). This is the highest-value missing
   estimate here. The two-scale source is ψ at radius a minus
   257/16 times ψ at radius 2a when written with common denominator
   a⁴. The immediate test for a new mechanism is the sign of this
   mixed response with the mark at the origin. The available
   estimates on the absolute pair lose its cancellation. In the
   periodic argument the density comparison loses volume, the
   difference sum lacks eight powers and the constant-source
   calculation cannot distinguish the two bounded controls.
2. Construct one renormalized limit realizing Matches, the heat
   table, the curl identity and the rotation estimates on a common
   physical space. The smooth projection removes point evaluation.
   It does not supply the stress field or justify any normalization.
3. Establish E, F, S and full-space G for every group in the
   contract. A conditional result for G does not close those
   obligations. The support of one probe alone would leave unseen
   sectors uncontrolled.

Rechecked the [route registry](gap.md#route-registry-copied-from-row-998-librarygap-crux-exercise3-maxmd-75-l668-682)
and the [earlier open estimates](gap--front.md#0525-utc--verification-and-handoff).
I have no derivation of the required typical-field contraction,
even-sector estimate or scale improvement from the gauge action.
Further changes of threshold, additional angular labels, or a
better estimate of the homogeneous pressure using the same data
would leave the missing sign unproved. A genuinely new input on
the spatially varying Wilson response or its field construction
is needed to advance this line. The results here do not preclude
such an input.
