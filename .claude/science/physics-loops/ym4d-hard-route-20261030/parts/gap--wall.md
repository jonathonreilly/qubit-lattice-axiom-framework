lead: OpenAI/Codex, configured session, wall attempt
lease_until: 2026-12-30T01:47Z

# Physical stress and the cost of the far wall

## State of attack

Started 2026-12-29 UTC on astra/mass-gap-mini, base
80d4eb3feb5ba1e23c3a6705cf98636e76344709. No user deadline.
This is the working log for the continuation. Research only.

13:47 UTC. The selected source is the head of the only branch
advertised by the local origin. It lacks main and ai/execution.
Read the workflow and physics-loop references via matching git
blobs from a local copy. Current main and PR coverage unverified.
Lab preflight, lock tooling and vocabulary lint are absent from
this sparse checkout. Using the dedicated checkout and Lean lock.
No external posts, other jobs or changes to the shared queue.

## Obligations

- gap: prove an infrared bound in one fixed Wilson limit that gives (G).
  Keep all of (E), (F) and (S) in that same phase, separately for each
  group of the [contract](../library/cmtev-contract-r8.md).
- unchecked: the physical stress, shell and charge inputs of
  [the diagonal test](../library/heat-stress-charge.md) for that limit.
- gap: (1) in that note. Test a direct bound on (8) on the straight
  periodic torus. The shift by half a period on the far wall matters.
  Test proposed bounds on a single shifted mode and the normalized
  Maxwell signal before using them. A sign alone on a square is
  insufficient. If this does not give decay, test a scale-local
  alternative to the high energy loss in the charge argument.

Repo search. Read GOAL, FINISH rules and the current heat attempt.
The account map F1 and outline index at 588–599 and 31871–31882
identify a separate gap obligation. No mass gap premise taken
from Sussman and Alpoge. Searched open lists and the queue for
the stress pair and wall parity. Row 2735 studies the sign at
(3n,2n). Here the displacement is (n,n). The transfer notes
LXXV.1 and LXXXIII.1 use different geometries. No independent
provider check, new physical axiom, framework primitive or fit.

## 13:52 UTC · A way to keep a single lattice step

Pushed 012e7f351. The single-mode test gives −1 for the shifted
self-pair of a unit odd prediction and +1 if the shift is omitted.
On the Maxwell control, deleting just an uncontrolled part or
appealing to positivity does not give decay. These are algebraic
checks, without a realization of the odd prediction. The geometric
mean (1796) of the transfer notes has an unbounded cost at linear
frequency. A stronger conditional input (2446) there would already
bound spin-two growth but needs the null and exchange results.

New target from [§§84,88](../ym4d-fresh-attack-astra63/build.md#L9237).
At fixed physical period P, (560) retains the shift, with log cost
polynomial in P under the paper inputs. Lemma 227 gives an analytic
disk at a separation T comparable with P. I want the same uniform
moment control for a **single lattice step** at fixed t as P grows.
Ordinary reflection positivity makes the two-variable axial law
positive, including backward thermal transitions. For its one-step
spatial symbol D, set m_q(t) = integral of D^(2q) at separation t.
Test on one arbitrary mode with signed energy. Expect

    m_q(t)^k ≤ m_0(s)^(k−1) m_(qk)(T),   T=s+k(t−s), s=t/2.

The analytic radius at T would pay the growing moment order qk.
An ordinary large-volume weak limit alone does not give even m_1.
First use the expensive fixed-P bound for each diagonal difference
to exclude moment escape at fixed P. Then use the disk in the
fixed-P limit. This would allow a positive one-cell curl test on
the ordinary Wilson law, without adding the trace label in (7)
or a zero spatial mode estimate. It still needs a dynamical bound.

The single-mode comparison is equality even for negative energy.
The first proposed check fails if one uses the same moment
order at both heights. Check frequencies of order the inverse mesh
and bound mixed components before using the result on curls.

## 13:57 UTC · Signed estimate

[WallSymbol](../lean/heat/WallSymbol.lean) passes Lean 4.33.1.
For an axial transition write X = exp(−aE) and U = exp(iap).
Then S = 2−U−1/U, G = X+1/X−2 are nonnegative. For
Z = 2−XU−1/(XU) the exact sign-sensitive estimate is

    S^n ≤ 2 Re(Z^n) + cost(n) G^n.

This controls the positive spatial moment with a **signed**
diagonal difference and the ordinary time difference. The loss
depends on n. It will be used only at fixed physical period for
one extra order. In the continuum at that period I can then use
the uniform analytic bound from Lemma 227 to remove the loss.
The first compilation got the multiply-by-inverse inequality
backwards. Logs in /tmp/ym4d-wall-logs/WallSymbol{1,2}.txt.
The API search probe.txt included unknown names. Current
Mathlib fixture manifest 0df444a360eaa60ab8c11dca51a86af692955474.
Next verify propagation on the positive axial spectral measure,
then a comparison of the one-step curl to a macroscopic difference.


## 14:06 UTC · Propagation and the curl

[WallMoment](../lean/heat/WallMoment.lean) proves the factorial
and measure estimates. [WallStep](../lean/heat/WallStep.lean)
proves telescoping, the contraction bounds and recovery of the
small-step limit on a filter. [WallGap](../lean/heat/WallGap.lean)
now compiles against StressCharge, with a style warning to clean up.
The theorem is conditional on a high moment bound on the actual
translations and convergence at fixed physical increments, then on
smallness of the readings and the charge comparison. The first
two conditions are separate from the decay question. Hand derivation
in [the wall note](../library/wall-step.md).

Lean logs under /tmp/ym4d-wall-logs, WallMoment{1,2}.txt,
WallStep{1,2,3}.txt, StressChargeimport.txt, WallGap1.txt.
Corrections included removing an extra ring step, resolving imports,
a norm inequality and filter types. Dependencies reported for the
main theorems are propext, Classical.choice and Quot.sound.

Next decision. For a one-sided test only, average the **whole**
curl with the same translations on both components. The averages
telescope without a high moment bound. Test this also for second
differences of bare diagonal plaquettes, where the direction
dependence of the scalar spectral term has to cancel.


14:07 UTC. WallGap2.txt passes without diagnostics after the let
changes. The last paragraph of the wall note gives a simpler
one-sided recovery on compact separated convergence. A second
option for the dynamics is projecting the traceless diagonal
along a single bisector. This kills the scalar on that momentum
plane and uses a common bare normalization if (799) applies.

## 14:11 UTC · A signed product of bare faces

Pushed 4ab51555e. A simpler use of the diagonal labels avoids
differentiation and an infinite-line projection. The rotation of
J00−J11 on a unit ray n gives a P + (1−w) Z − (w−a) V in (32),
a=(n0²−n1²)², w=n0²+n1². Keep all four coordinates nonzero
as in (779). On the ray (k+1,k−1,1,1), multiply by (k²+2)².
I get 4k² P + (k²+2) Z − (k⁴−k²+2) V. Using the identity
under (51) this is k² dV − (k⁴+2)V − (2k²−2)Z − 2k² H,
H = t² Q. Hence a nonnegative sign implies dV ≥ k² V.
Test k=6. By (799) the same mark at both ends needs just
P02+P03−P12−P13 with one common normalization. I will check
the implication for sparse signs, including the phase average.

This combines the signed test idea in [CurlRay](../library/heat-curl-ray.md)
with the diagonal lift and [2733](../library/astra63-angular-persistence.md).
The exploratory search for the separate one-sign draft relative
to library failed. It is not used. The preceding mixed pair with
two complementary differences has a negative Z coefficient and
can fail even on a massive tensor shell, so I dropped that choice.

14:12 UTC. Correction to the preceding entry. FaceRay1.txt
caught a wrong Z sign in my algebra. Substituting for 4P gives
**+(4k²+2)Z**, so the sign implication as written there was
unsupported. Instead 5Z ≤ V + 2H entry by entry. This yields
dV ≥ (k²−1)V, still enough at k=6. The first run also left
a support-tangent parameter implicit. The failed file reported
sorryAx and is excluded from all verification claims.

## 14:15 UTC · Dyadic implication and another ray

FaceRay2.txt and FaceGap1.txt pass with just propext,
Classical.choice and Quot.sound on the printed theorems.
CurlRayimport.txt builds the spectrum and tangent dependency.
On (7,5,1,1), 2^24 times the later V is at most the earlier V
whenever the measured pair is nonnegative. With half the signs
on arbitrarily long initial lists, the last eighth of each list
has small normalized V and hence small curl readings four
dyadic steps later. FaceRay.phases applies the existing
almost-everywhere argument. The signs remain unproved.

A way to measure the threshold itself uses the same mark but
displacement (5j+5,5j−5,6,8) at scale l. The spectator squares
sum to 100. This makes the Z coefficient approach 2 after
scaling P to 4. The combination 4P+2Z differs from dV by at
most 4V, on both columns. Try l proportional to j so t grows
quadratically, then the sign should locate the mean energy
within O(1/t) of j²/t at the change of sign. Next check this
and the passage from the tilted mean to spectral support.

## 14:19 UTC · Spectral edge from signs

The sign calibration works conditionally. [FaceEdge](../lean/heat/FaceEdge.lean)
excludes every energy below c almost everywhere in the V measure
from arbitrarily late nonnegative signs at radii j sqrt(j²+3)/c.
[FaceTest](../lean/heat/FaceTest.lean) proves the equivalence of
existence of a positive V edge and existence of a passing calibration
in any positive sequence tending to zero, assuming convergence of
the matched pairs and nonzero V. A separate detection hypothesis
then gives c/2 for the full energy set. No evidence for a particular
positive c was supplied by these calculations.

FaceEdge{1,2}.txt corrected a beta reduction under integral_mono,
FaceTest{1,2}.txt a reserved identifier. The last runs pass.
EdgeProbe.txt included a failed search for Integrable.max.
Next test the bare sign directly by conditioning out the links
appearing in the plaquette differences, at positive coupling.
