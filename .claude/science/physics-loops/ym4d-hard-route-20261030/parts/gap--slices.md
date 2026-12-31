lead: OpenAI/GPT-6/configured slices-20261230
lease_until: 2026-12-31T02:06Z

# Loss on opposite time slices

## State of attack

Research on astra/mass-gap-mini from 650b42006da3a0112401814437180460ffb3b607,
2026-12-30 22:54 UTC. No user deadline. Target [clause G](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
in the same theory as E, F and S for each group. All remain open.

Current result, 2026-12-31. [Curvature.gap](../lean/oblique/WilsonSliceCurvatureGap.lean)
proves a conditional implication from measurements on one time
plane and continuum hypotheses. The critical coefficient 72 is
sharp for the stated [comparison chains](../lean/oblique/WilsonSliceResetSharp.lean).
The [SU(2) covariance bound](../lean/oblique/WilsonSliceSusOperator.lean)
and [time estimate](../lean/oblique/WilsonSliceSusDecay.lean) hold on
finite even tori at all real couplings. They control how large
the readings of affine tests can be. I have no lower estimate
of the required size in a refining Wilson family. See
[verification and open work](#verification-and-open-work).

### Initial plan

Test the power lost when one moves two opposite planes by s.
Use the finite periodic Wilson law on a cube of side 2H with mark M
and correlation C from [TimeOrder](../lean/oblique/WilsonTimeOrder.lean).
For 3 ≤ a < b = a+s ≤ H/2 compare the predictions of M at zero given
[a,H+a] and [b,H+b]. Project both on [b,H+a]. The change
C(2a) − C(2b) should equal a gain on the near side minus a cost on
the far side. Try to control the cost without a factor exponential
in plane area. Test on reversible finite rings, then prove estimates
on the Wilson predictions in Lean. Check degenerate signals too.
If moving planes loses too much, use aligned predictions with
different source positions and test their differences. Also try a
direct bound on the portion independent of the near plane.

## Repo search

Searched parts, Lean, FINISH, open-core, l17c, library and the CA
index for far walls, opposite planes, Hankel forms, conditional
covariances, changes of the source and plane losses. The [port map](../library/port-map.md#0-four-facts-that-shape-the-map)
puts the gap outside CA-I Theorem 0. CA-III 10.7 in the index uses a
gap as input. [Mirror](gap--mirror.md#0749-utc--correction-proved-and-a-replacement-estimate-to-test)
controls an interlacing error by the excess for a *larger* slab.
[Screen](gap--screen.md#what-is-missing) needs lower bounds on local
responses and initial control of box power. The opposite planes give
an exact normalization. The cost of translating both remains to be
controlled. No novelty claim.

## Obligations

- gap: prove a sufficient decrease of the transverse Wilson correlation
  in physical units as the cutoff is removed, starting with SU(2).
- gap: construct the common continuum limit with field identification,
  short-distance laws, matching and full-space charge estimates.

These are mathematical Wilson inputs. I use no framework axioms,
registered primitives, fitted masses or assumed decay. Intended use is
upstream support for the [gap test](../lean/oblique/WilsonTimeGap.lean).
Only the local campaign branch is advertised. Main, the planning ref,
review branches, PR inventory and vocabulary lint are unavailable.
Checked cached workflow, physics-loop, registry and lab tools against
the starting git blob IDs. Machine and dry push preflight passed,
model floor untested, ulimit unavailable. One Lean job, 7000 MB cap,
branch lock. Local logs under /tmp/ym4d-slices/log.

## 22:58 UTC · Test a change of the time period

For the shorter exterior I=[b,H+a] let u be the prediction of M₀.
Reflect v from the longer exterior [b,H+2b−a] in b. It should
predict M₂ᵦ on the same two planes. Write C_b = C(2b).
The planned check uses the identities

    C_b = E[u v]
    F = C_b − E[u²] = E[v²] − C_b − E[(v−u)²].

F is the far cost. Try changing the law of the two planes instead
of replacing the links there. Let S and L be positive weights of
the two paths between the planes, of lengths H−s and H+s.
Their joint density on the walls is proportional to S L. Use
r=c S/L, c>0. Test

    F ≤ E[r v²] − C_b + √(E[r v⁴] E[r+1/r−2]).

Both weighted moments should now use *two short paths*. The second
factor in the root should measure the mismatch of the path weights,
even when either path separately has a large free energy.
Check F ≤ C(H) separately. A failure would leave the weighted
bound to investigate. Test controls at zero and small separation
on rings with positive symmetric transfer, including the one in
[mirror](gap--mirror.md#0742-utc--dependence-on-two-planes).
No calculation on those rings serves as proof. Also check the
alternative using the two long paths and a difference of marked
norms. Context only, [Jaffe and Witten, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6).
No external lemma used.

## 22:59 UTC · Ring test

Exact rational diagnostic in /tmp/ym4d-slices/ring.py. Used m=(1,−1,q,−q)
with q=1,2,3. All 333 checks of the identities and the proposed weighted
bound passed. In 12 of 27 rings the far cost exceeded C(H) in at
least one comparison. One example has rows (7,5,1,1), (5,7,1,1),
(1,1,6,6), (1,1,6,6), q=1, H=8, a=1, b=2. The exact fractions
are in log/ring.log. These are only diagnostic data on other laws.
No Wilson conclusion from the examples. The numeric lock and memory
guard worked. The OS denied the nice adjustment. Lock released.

Lean accepted dual in [Geometry](../lean/oblique/WilsonSliceGeometry.lean)
on the periodic Wilson law, all real β. The reflection fixes the
near plane and sends the outer far plane to the inner far plane.
Used the spatial-link dependence of the earlier slab result. Removed
an unused instance after log/Geometry.gerfaabq. All 344 previous
heat and oblique source hashes matched the previous build manifests.

## 23:02 UTC · Exact comparison at finite volume

KERNEL. [Geometry](../lean/oblique/WilsonSliceGeometry.lean) and
[Balance](../lean/oblique/WilsonSliceBalance.lean). Logs
Geometry.e45cd_m0 and Balance.8sa5ak2n. Supplied explicit
arguments in outer_eq after a timeout. Only propext,
Classical.choice and Quot.sound. No separate provider check.

Take a continuous cyclic inversion-symmetric trace on a second
countable GaugeModel and any real β. Assume 3 ≤ a ≤ b and
2b+3 ≤ H. Put s=b−a. All intervals are closed. Let f,g,u be
the M₀ predictions given link origins in [a,H+a], [b,H+b] and
[b,H+a]. Let v be the reflection through b of the M₀ prediction
given [b,H+b+s]. All use the actual law. Put C_t=E[M₀ M₂ₜ].

    D = E[(f−u)²],    F = E[(g−u)²],
    C_b + D = C_a + F,    0 ≤ F ≤ D,
    C_b² ≤ (C_a−D) E[v²],
    E[v²] = C_b + F + E[(u−v)²].

Nested projections give D and F by subtraction. For the mixed
pairing replace u against v by M₀. Reflect, then replace the
outer prediction against M₂ᵦ by M₀. This gives C_b. The last
line follows by expanding the square. A separate check on a ring
uses the matrices B_t=Tᵇ diag(m) T^(t−b). In the two-wall marginal
with entries proportional to (T^(H−s))ᵢⱼ (T^(H+s))ᵢⱼ, u and v
divide the corresponding B by the path weight entrywise. Their
product cancels both denominators. Summing gives the trace with
separations 2b and 2H−2b. This checks the orientations, including
the choice of s, independently of the projection calculation.

[Split](../lean/oblique/WilsonSliceSplit.lean) now proves the
factorization of the actual Wilson density on the two walls.
Each face lies on one side or both. Give the latter faces half
weight on each side. Integrate off the walls using a separate
Haar field per side. Exchange off-wall links of one side between
the two fields to get the true marginal. Fixed a Boolean case
split and probability normalization. Log Split.nkjj9ph9.

## 23:03 UTC · Two bounds with no plane area factor

KERNEL. [Pairing](../lean/oblique/WilsonSlicePairing.lean) and
[Cost](../lean/oblique/WilsonSliceCost.lean). Logs Pairing._czmx3ke
and Cost.etzk8pb4. Added the probability instance and made the
integrand explicit in Pairing. The same three standard axioms.

On the two planes of I use the product Haar measure divided by the
original partition function as the reference for inner products
and norms. Let S,L be path weights on the short and long sides.
Multiply them by t and 1/t respectively for any t>0.
Then ⟨S,L⟩=1 and ⟨Sv,Lu⟩=C_b. Put d=‖S−L‖²=‖S‖²+‖L‖²−2. Then

    F + E[(u−v)²] ≤ ‖Sv‖² − C_b + √d ‖Sv²‖,
    F ≤ C_b − ‖Lu‖² + √d ‖Lu²‖.

Indeed E[v²]−‖Sv‖² = ⟨Sv²,L−S⟩, with the corresponding identity
for u. These are the two Cauchy bounds. Equivalently, under the
original probability law the weight r=S/L gives d=E[r+1/r−2].
This also gives the test at 22:58. Both forms are exact at s=0
if the two weights are then equal. No smallness of d or of the
weighted moments has been used. The doubled pieces are defined by
integrals, without assuming they are periodic laws on a new torus.

Next show the amplitudes Sv and Lu are integrations of the
corresponding marked half, each depending only on spatial links.
Investigate whether controlling the mismatch really requires fourth
moments. Then bring the one-layer Wilson estimates into D.

## 23:09 UTC · Change of approach to the far cost

A tighter route to an unmarked bound avoids identifying squared path
weights with a shorter torus. Let E=[b,H+a], D=[b,H+b] and
A=[−c,b) across the seam, c≥3, disjoint from D. Include all
outgoing links of each time in these sets. Write K(J) for the
expectation of the log of the unnormalized marginal on J.
Test the following directly on the Wilson law.

    F ≤ 64 (K(D∪A) − K(D) − K(E∪A) + K(E)).

The quantity in parentheses is conditional mutual information.
For either exterior divide the marginal with A included by the
marginal without A. On the same Haar field these are two densities
on A. Try a pointwise Hellinger inequality with the difference of
predictions as test. The bound should hold for any bounded function
of E∪A. This could permit clipping the prediction with an intermediate
wall in place of using the raw mark, whose physical normalization
can diverge. The pressure difference is itself unproved small.
The planned identification of the doubled marked paths is deferred.


## 23:11 UTC · The unmarked comparison

KERNEL. [Pinsker](../lean/oblique/WilsonSlicePinsker.lean),
[Region](../lean/oblique/WilsonSliceRegion.lean),
[Conditional](../lean/oblique/WilsonSliceConditional.lean) and
[Information](../lean/oblique/WilsonSliceInformation.lean).
Logs Pinsker.ak_7t0c6, Region.jbl0e3e9, Conditional.x30ugiiw
and Information.yx_q9_no. Fixed integral rewrites and an unused
simp argument. The same three standard axioms.

For E=D∩A, B containing D∪A, let m_J be the unnormalized Haar
marginal on J and K(J)=E_μ log m_J. Use the law μ at β and
the projection P_J onto all link origins in J. For |f|≤M reading
only A the result is

    E_μ[(P_D f − P_E f)²] ≤ 4 M² I,
    I = K(B) − K(D) − K(A) + K(E).

For a fixed field on D fill the other links from a fresh Haar
field. The densities p=m_B/m_D and q=m_A/m_E, evaluated on
this extension, have integral one. This follows from exchange
of the off-region links in two copies of the field. The extension
with just E fixed gives the same q and f, since A∩D=E. At each
Haar field use (√p−√q)² ≤ p log(p/q)−p+q. Bound the product
d(p−q)f, with d the difference of predictions, by
d²(p+q)/4 + 2 M² (p log(p/q)−p+q). Its integral on the left is d².
The remaining integration in the original law gives the display.
For B=D∪A the arbitrary normalization cancels. The nonnegative
quantity is the information about A given by D beyond E.


## 23:13 UTC · Physical scaling at each fixed cutoff

KERNEL. [Blocks](../lean/oblique/WilsonSliceBlocks.lean) log
Blocks._zdhhgux and [Smooth](../lean/oblique/WilsonSliceSmooth.lean)
log Smooth.zlag8r6b. Removed an unused instance and specified
the subtractions. Standard axioms only.

Take 3≤c, b+c+2≤H. Use E=[b,H+a], D=[b,H+b], A=[−c,H+a]
and B=[−c,H+b] in the 23:11 result. If |trace|≤1 the raw
mark gives F≤64 I. For arbitrary normalization t take h the
prediction of the mark given [b,N−c]. It reads only b,N−c
and therefore belongs to A. For every continuous g on A with
|g|≤M the following requires no trace bound.

    t² F ≤ 2 E[(t h−g)²] + 8 M² I.

Indeed f=P_D M₀ − P_E M₀ has squared norm F. Pair t f with
t h−g + P_D g−P_E g to get t² F. Apply the inequality on the
sum of two squares. This permits clipping t h if its square
is uniformly integrable. It avoids multiplying the whole
information term by t². Neither uniform integrability nor
smallness of I is proved. Next reduce I to a difference in
block entropy increments. This may allow a volume-dependent
estimate of the required precision.

## 23:14 UTC · Amplify the information estimate

Write s=b−a and J(n) for K of n consecutive times. Strong
subadditivity should make J convex. Increase the displacement
to q s, keeping D fixed, replacing E by [b,H+b−q s] and c by
C=c+(q−1)s. Then A retains the same length. For q≥1 the new
information should be at least q times the old one. Aim to bound
it above by ordinary mutual information of D and the single plane
N−C. Locality suggests this because that plane, together with the
new E, splits the two open arcs. The plane can be far from either
end of D. A bound o(q) for this macroscopic information would then
suffice for I→0. Check the factor even when s=0.

## 23:19 UTC · Reduction to ordinary information at large separation

KERNEL. Logs Interval.ww4u628s, Convex.ueh723mu, Markov.jz2tq9q9,
Plane._msunwd0 and Amplify.yng_q9pr. Corrected a translation,
modular wrap, implicit instances and a reserved identifier.
Standard axioms only.

[Interval](../lean/oblique/WilsonSliceInterval.lean) translates both
the field and its Haar substitute. For J(n)=K([0,n)) this gives
K of any closed or wrapping interval in terms of its cardinality.
[Convex](../lean/oblique/WilsonSliceConvex.lean) uses the information
inequality with the zero observable on overlapping intervals.
For n+s<N the increments J(n+s)−J(n) are nondecreasing in n.

[Markov](../lean/oblique/WilsonSliceMarkov.lean) uses the action
split from 23:02. Fix both walls and any extra set of upper links.
The ratio of the marginal after adding the entire lower side
to that before is the lower weight divided by its average off
the walls. Indeed the upper factor in the numerator integrated
over the other links depends only on the original retained values.
The same factor occurs in the denominator. No count of boundary
links or uniform bound on the weights.

[Plane](../lean/oblique/WilsonSlicePlane.lean). Write P(z,y) for
the ordinary mutual information of time z and [b,y], b≤y<z.
Use [b,z] as upper side and retain [b,y] and z. The previous
density ratio is independent of y. For b≤x≤y<z this gives

    J(N−z+y+1) − J(N−z+x+1) − J(y−b+1) + J(x−b+1)
      = P(z,y) − P(z,x) ≤ P(z,y).

[Amplify](../lean/oblique/WilsonSliceAmplify.lean). Let q≥1,
C=c+(q−1)s, b+C+2≤H. Take z=N−C, y=H+b, x=y−qs.
The large positive increment in the display starts at the
same length as the small one for I. The subtracted increment
ends at the same length. Convexity on q successive steps gives

    q I ≤ P(z,y),     q F ≤ 64 P(z,y)    (|trace|≤1),
    q (t² F − 2 E[(t h−g)²]) ≤ 8 M² P(z,y).

This allows z deep in the complement of [b,H+b] if q is chosen
appropriately. It only asks for sublinear growth of this unmarked
information in q for the truncated comparison. It gives no such
growth estimate on its own.

Independent check of the geometry in [oblique_slices.py](../checks/oblique_slices.py).
Enumerated all configurations on each of 16 binary rings, summed
integer masses on the actual blocks and squared differences of
rational predictions. Used 60-digit decimal logs with tolerance
10⁻⁴⁰ for the information identities and inequalities. All passed,
including the independent and zero-shift controls. These rings use
site marks and allow smaller buffers. No Wilson conclusion from
the diagnostics. See log/info.log. Numeric preflight and memory
guard passed, priority adjustment denied, lock released.

## 23:20 UTC · Near loss without a new prediction on every layer

Use the calibrated SU(2) jumps from Screen. Start only with f
on the first opposite walls. Allow successive sets of moves
anywhere off the common slab. For one separated set write V
for the force sum acting on f. Replace f by f−αV, optimizing α.
This should preserve every pairing with a function of the common
slab. Iterate on the updated f, with no separation required
between different steps. Try a bound by the sum of the optimized
savings. Compare with the original prediction power, now exactly
C_a. No a priori control of a box prediction needed.

## 23:23 UTC · An SU(2) criterion

KERNEL. [Jump](../lean/oblique/WilsonSliceJump.lean),
[Descent](../lean/oblique/WilsonSliceDescent.lean),
[Tails](../lean/oblique/WilsonSliceTails.lean),
[Gap](../lean/oblique/WilsonSliceGap.lean). Logs Jump.r0l4356e,
Descent.lmy44nak, Tails.kc1tacrw and Gap.iaifqimo. Qualified
the topology instance, made the initial iterate explicit and
included the rotation hypothesis. Same standard axioms.

At step i take the separated moves defined in
[Screen](../lean/oblique/WilsonScreenGradient.lean) with bases
strictly off [b,H+a]. Apply the force sum V to the current
observable fᵢ, starting with f₀ = f. Write Lᵢ for the first
energy and Qᵢ for the diagonal expense plus mixed second energy.
These equal the pairing with V fᵢ and the squared norm of V fᵢ,
respectively. Set fᵢ₊₁=fᵢ−(Lᵢ/Qᵢ)V fᵢ, with 0 for division by
zero. All pairings with the common slab are unchanged. Thus

    ∑_{i<n} Lᵢ²/Qᵢ + E[(fₙ−u)²] = D,
    C_b + ∑_{i<n} Lᵢ²/Qᵢ ≤ C_a + F.

For the conditional result gap_of_sweeps, a=shell c k, b=2a
on each cutoff c with room at k+1. Use the earlier physical
inputs of Rotation with dimension parameter ≥6, FaceRay.Data,
curl identity and the axial match with a common normalization w.
For every sufficiently large k suppose all three hold.

1. Frequently in cutoff with room, some finite sequence saves
   at least (256/257) C_a. The number of sweeps is unrestricted.
2. For each positive tolerance and eventually on cutoffs with
   room, w times the prediction from [b,N−b] has a bounded
   continuous approximation on [−b,H+a] within the given mean
   squared error. The bound can depend on k and tolerance.
3. For each positive δ and eventually on cutoffs with room,
   some fitting q≥1 with c=b in the 23:19 formula has
   P(N−b−(q−1)a,H+b) ≤ qδ.

Then w² F is eventually below any positive tolerance when there
is room. Hence 257 Z(k+1)≤Z(k) for the matched limiting pairs.
Since 256<257 the charge threshold gives Gap A. With inputs
2 and 3 and no gap, at arbitrarily late scales all finite
sweeps fail 1 on every sufficiently late fitting cutoff.
No proof of the three estimates or the physical inputs.

## 23:25 UTC · Test a bound by unmarked squared path weights

Take N=2H. Let B_t=∫ S_t² dν with ν the original Haar law and
S_t the path integral of just the upper piece on an interval
of width t, with no balancing scalar. Try

    q I ≤ log (B_t B_{H−t} / Z),

when H−2t is large enough to fit the displaced intervals, where
Z is the original partition function. No change of torus needed.
Try to prove this just by convexity of J and Jensen applied to
the quotient of the two path weights. Choose the two intervals
contiguous, summing to a half period, to cancel the expected bulk
actions exactly. Goal an estimate by three scalar integrals.

## 23:31 UTC · Scalar bound proved

KERNEL. [Jensen](../lean/oblique/WilsonSliceJensen.lean),
[Seam](../lean/oblique/WilsonSliceSeam.lean),
[Bulk](../lean/oblique/WilsonSliceBulk.lean),
[Endpoints](../lean/oblique/WilsonSliceEndpoints.lean),
[Price](../lean/oblique/WilsonSlicePrice.lean),
[Thermal](../lean/oblique/WilsonSliceThermal.lean) and
[Scale](../lean/oblique/WilsonSliceScale.lean). Logs Jensen.7v_0d6no,
Seam.yg5255sp, Bulk.m9ebv6pj, Endpoints.hgytmj2f, Price.fttabjeg,
Thermal.uvuelusr, Scale.b5ad3saa. Fixed dependent rewriting,
Bool negation, name disambiguation and explicit arguments to
expectation lemmas. Standard axioms only. Process listing denied
during a compile, the job itself completed.

For any two adjacent blocks A,B making up an opposed interval L
of width H write their widths as t and H−t. Use S_A and S_B
from Split with no scalar. Write B(A)=∫S_A² dν. The letters A,B
here only denote pieces of L. Define

    T = log B(A) + log B(B) − log Z.

Suppose q≥1 and a+c+q s+2t≤H. Then

    q I ≤ J(N−2t+1)+J(2t+1)−2J(H+1) ≤ T,     q F ≤ 64 T

where the last estimate uses |trace|≤1. To check the constants
write W=J(N), W_A the mean log of the upper piece before
integrating, S and L' the two path integrals for A. Then

    J(N−t+1) − J(t+1) − W + 2 W_A
        = E log(S/L') ≤ log B(A) − log Z.

Indeed the marginal on each closed arc is its piece times the
integrated piece from the other side. E[S/L']=B(A)/Z by the
wall marginal. The tangent bound for log gives the inequality.
Convexity bounds J(N−2t+1)−J(1) by J(N−t+1)−J(t+1).
For B the corresponding left side is J(2t+1)−J(1).
The expected actions satisfy 2(W_A+W_B)=W by additivity and
half-period translation. Finally 2J(H+1)≥2J(1)+W−log Z by
nonnegative information of the antipodal pair and the separation
identity. This cancels W. Convexity extends the q displacements
on both sides to the displayed symmetric difference. The three
integrals still use only unmarked finite Wilson data. No bound
on T as a function of the cutoff is proved.

Next take t=floor(H/4) with the first wall at time 3. Try one
sublinear estimate for T times the squared normalization divided
by the physical length parameter L^m. This may remove the bounded
approximation hypothesis on a separate route.

## 23:35 UTC · One scalar sequence suffices for the far cost

KERNEL. [Length](../lean/oblique/WilsonSliceLength.lean),
[Gap](../lean/oblique/WilsonSliceGap.lean) and
[ThermalGap](../lean/oblique/WilsonSliceThermalGap.lean).
Logs Length.e0nkkra9, Gap.cx12twzs and ThermalGap.o3ckeasv
after sharing the limit argument across the criteria. Same
standard axioms. The clean grouped build is in progress.

Set L₀=L^m and H=L^(m+K) in the repository cutoff convention.
Use time blocks [3,3+t] and [3+t,3+H] for t=⌊H/4⌋ in T.
At fixed k let j=2^(k+7), a=j L^K, b=c=2a. With room at
k+1 choose q=⌊L₀/(8j)⌋. Then q≥1, L₀≤16 j q and
a+c+q(b−a)+2t≤H. This gives, on each such SU(2) cutoff,

    w² F ≤ 1024 j w² T / L₀.

There is no k in T. In gap_of_cost assume the same physical
data and local savings as at 23:23. For every δ>0 require
w² T ≤ δ L₀ eventually on the large enough tori. Then Gap A.
No tail assumption here. In gap_of_cost_and_tails use the
bounded approximations from 23:23 and only T ≤ δ L₀. In both,
the tolerance is taken at fixed k before taking k large. These
implications do not construct a field, choose w or give any of
the required growth or local savings estimates.

[oblique_actions.py](../checks/oblique_actions.py) tests the
signs and normalizations on eight binary rings by direct sums.
The two transfer eigenvalues give the quotient X=exp T. Even
q F ≤ 4 (1−1/X) passed on these examples. This stronger inequality
is only a diagnostic, with no general assertion. The site mark is
±1. Five accepted-flip descent steps on each ring, some revisiting
the first site, gave the exact loss and preserved the common
pairing with rational arithmetic. Includes zero denominators.
See log/actions.log. Memory guard passed, priority denied,
numeric lock released. No SU(2) inference from this check.

## 23:40 UTC · Check the first results and test the depth cost

At a22e4262de75a24236957aad6055edf6053c1854 clean grouped Lean
through SlicesBatch passed all 373 heat and oblique files. There
were 1252 distinct axiom reports. The 104 new ones match the
individual builds of the 29 new modules. LeanChecker replayFromImports
passed for SlicesBatch. The Python import harness rejected three
names with printed universe parameters. All nine signatures are in
the output and the corrected name comparison passed. The harness did
not save the import exit code. Logs suite.log, audit.log, replay.log,
all.log, import-all.log, checks.log, regression.log. All 15 earlier
oblique Python scripts and both new checks passed.
[Chatterjee, Theorem 2.1](https://arxiv.org/pdf/1602.01222#page=4)
on leading free energy for U(N) does not give the needed subleading
control of T. No theorem imported from there.

Next check the actual price of reaching the savings threshold.
Count a step only when it touches the current plane, beginning at a
and advancing one plane per counted step. If m steps count, test

    savings ≤ C_a − C_(a+m) + F(a,a+m).

In particular the number of rotations in an individual sweep
should not compensate for too few advances. Use the original mark,
the locality of the acceptance ratios and the exclusion of the
common slab. Try to bound the right side linearly in m/a using
time convexity and a fresh packing for the smaller displacement.
The question is whether the threshold requires many successive
planes even if the scalar cost is under control.

## 23:45 UTC · Savings per plane

KERNEL. [Reach](../lean/oblique/WilsonSliceReach.lean),
[Propagation](../lean/oblique/WilsonSlicePropagation.lean),
[Stop](../lean/oblique/WilsonSliceStop.lean),
[Fraction](../lean/oblique/WilsonSliceFraction.lean),
[Speed](../lean/oblique/WilsonSliceSpeed.lean) and
[Depth](../lean/oblique/WilsonSliceDepth.lean). Individual logs
Reach.t671ivew, Propagation.7anhyf_y, Stop.sz5bqop1,
Fraction.prfvpbuf, Speed.g8pyybud and Depth.y_qbfr32. Fixed a
face inequality, decidability on the time coordinates, an initial
iterate rewrite and the scale arithmetic. Qualified Screen.jump
after a name collision in the grouped build. Standard axioms only.

Start m=0. When a sweep has at least one base at time a+m,
increase m by one. Otherwise do nothing to m. Always m≤b−a and
m≤n after n sweeps. For a base at x the ratio only reads origins
in nbr(x). All these have first-slab depth at most depth(x)+1 by
the face inequality. The initial prediction needs only depth 3.
Before a sweep all sites of depth greater than 3+m are invisible
to the observable, so a force at any such site vanishes. All
other allowed bases either precede the newly counted plane a+m'
or follow H+a. Thus the depth bound persists with m', and
pairings on [a+m',H+a] are unchanged. The same calculation as at
23:23 gives the exact remainder identity for the shorter shift.

Write S for total savings. If a=2d, b=2a with d≥3 and q fits as
at 23:31, the finite bound at these dyadic cutoffs is

    d S ≤ m (C_d − C_a + 64 T/q).

Indeed S ≤ C_a − C_(a+m) + F(a,a+m). Bound the first difference
by m times the slope taken over [d,a] by convexity. To bound
the far term when m>0 use floor(qa/m) copies. They still fit
and their number is at least qa/(2m). When m=0 the far term
is zero. These estimates apply to all the separated sets and
move choices, including repetitions and vanishing prices.

Now impose only matching and the stronger sublinear cost from
23:35. Use d=shell(c,k), a=shell(c,k+1), b=shell(c,k+2).
For any fixed k and η>0 with

    257 η (Z(k) − Z(k+1)) < 128 Z(k+1),

eventually every fitting cutoff and every sequence saving
at least (256/257) C_a has m>ηa. For a positive Z(k+1) some
such η exists. For zero signal the strict test supplies no
positive fraction when Z(k)≥0. Neither success of the sequence
nor the cost bound is assumed in the finite estimate.

[oblique_depth.py](../checks/oblique_depth.py) uses a different
calculation on 12 binary rings with 64 to 128 sites. The two-spin
conditional mean is linear by spin flip, with coefficients from
the transfer covariance matrix. Replacing a spin by its conditional
mean is linear too. Updated coefficient vectors with rational
arithmetic for eight prescribed sweeps per ring. Checked every
intermediate plane pairing, the stopped bound and the speed bound,
including skipped planes, negative nearest-neighbor correlation and
the independent case. See log/depth.log. Memory guard passed, nice
denied, lock released. This is a diagnostic for the calculations,
with no assertion about SU(2) inferred from two-state spins.

## 23:47 UTC · A possible shortcut through convexity of marked power

Fix b. For a path length l between the retained planes, with
the marked point on that path at distance b from its first end,
write Y(l) for the prediction power when the other path has
length 2H−l. Then Y(H)=C_b and F=Y(H)−Y(H+s). Does one have

    r (Y(H)−Y(H+s)) ≤ s (Y(H−r)−Y(H))

for r=H−2b? A positive result would reduce the error to the
power at two near planes with a factor of order b/H. The
entropy argument gives such factors with unmarked data. Check
this stronger marked comparison first for reversible transfer
matrices, including choices with a spectral separation and
strong persistence. Check local convexity at H as well.

## 23:51 UTC · Fixed endpoint comparison fails in a bridge model

Diagnostic only. For a positive symmetric transfer P let Q=P^(2b),
r=H−2b and K=P^b diag(mark) P^b. In units of the partition function
the averaged comparison from 23:47 with s=1 is

    r (C − Y₊) ≤ Y₀ − C,
    Y₀ = sum Kᵢⱼ² (P^(2r) Q)ᵢⱼ / Qᵢⱼ,
    C = sum ((K P^r)ᵢⱼ)²,
    Y₊ = sum ((K P^(r+1))ᵢⱼ)² (P^(H−1))ᵢⱼ / (P^(H+1))ᵢⱼ.

Y₀ means Y(2b), Y₊ means Y(H+1). For r=1 this is just
the nonnegative mismatch at 23:02. In scratch conv.py, log/conv.log,
no violation detected in a floating-point scan of 12000 positive
semidefinite transfers, s=floor(b/2), for site marks. Also tested
the summed quadratic form with s=1 for arbitrary symmetric K
and for site marks in matrix.py, log/matrix.log. Another 12000
examples with no detected violation at the script tolerances.
Both scans use related transfer computations. Neither is a proof.

For one fixed row relax the common-power and symmetry constraints
between rows. Write x for a vector of endpoint weights and y
for those weights times a mark. Then

    V(t) = sum (P^t y)ⱼ² (P^(2r−t) x)ⱼ / (P^t x)ⱼ

with zero terms at zero mass. Comparing each row this way
would need r (V(r)−V(r+1)) ≤ V(0)−V(r). Scratch row.py gave
a tentative violation. To check independently use states 0 to
2r and the matrix of all ones plus M^(4r) times the tridiagonal
matrix with M on the diagonal and 1 on both adjacent diagonals.
This P has all entries positive and is positive definite by
diagonal dominance of the tridiagonal part. Take x=e₀+e₂ᵣ
and y=e₀−e₂ᵣ. Propagate each column by the three-term recurrence
plus its sum. Exact rational checks in corridor.py for M=10,1000
and r=2,3,4,6,10,12,20 give

    0 < V(0)−V(r) < r (V(r)−V(r+1)).

For M=1000 the single-step loss exceeds 99% of V(0)−V(r).
See log/row.log and log/corridor.log in /tmp/ym4d-slices.
Memory guards passed, priority changes denied, numeric locks
released. This tests the relaxed endpoint version only. These
x,y need not be rows of Q,K and the comparison after summing
over initial states remains open. No Wilson or continuum claim.

## 23:54 UTC · Test a product bound on exceptional path weights

New target. Remove the loss of a large normalization in the
fourth-moment estimate at 23:03. Use positive transfer kernels
for the moment. Write L for the longer unmarked kernel and S
for the shorter, in the same bulk normalization per unit time.
Write v for the prediction on the short side. Bound

    ∫ S L v² ≤ (1+ε) ∫ S² v² + 16 ∫ S (L−(1+ε)S)₊.

Try to make the second term smaller than any chosen inverse
power of the length ratio. Factor L into many chunks. Replacing
any one by a slightly shorter kernel gives S. If at a pair of
endpoints S/L is unusually small, a path with many simultaneous
decreases must have appreciable weight. A product of operators
then offers a power of the single-chunk change. There is no need
to control the reciprocal of a small matrix entry. For the first
term try log convexity of the squared norm of the marked kernel
when extending its unmarked end. Keep the transfer identities,
bulk normalization, thermal bounds and any link to the actual
Wilson paths explicit. None of those links is assumed proved.

## 23:59 UTC · An arbitrary power from a product of positive operators

KERNEL. [Count](../lean/oblique/WilsonSliceCount.lean),
[Dominate](../lean/oblique/WilsonSliceDominate.lean),
[Ladder](../lean/oblique/WilsonSliceLadder.lean),
[Amplified](../lean/oblique/WilsonSliceAmplified.lean). Logs
Count.q7ini9np, Dominate.p4am7e39, Ladder.6gc36q1j,
Amplified.39ftkyh9, suite-count.log. Fixed the choice of argument
for a product rewrite, a strict inequality and a dependent rewrite.
Standard axioms only.

Use a shared positive operator A and an extra positive operator D.
Let Lᵢ and Sᵢ be nonnegative functions with

    Lᵢ₊₁ = (A+D)Lᵢ,
    Sᵢ₊₁ ≥ A Lᵢ,    Sᵢ₊₁ ≥ (A+D) Sᵢ.

Take z≥1, Rₙ=(A+zD)^n L₀. For any positive linear functional f

    z^d ((n−d+1) f(Lₙ) − n f(Sₙ)) ≤ (n+1) f(Rₙ).

When a product uses D fewer than d times, it has at least
n−d+1 opportunities to shorten via A. The other products gain
a factor of at least z^d in Rₙ. The Lean induction uses f∘A and
f∘D without a commutation hypothesis.

Suppose Sₙ=S and Lₙ=L from 23:03. Take f(X)=⟨S v²,X⟩ with
v from 23:02. The absolute mark bound gives |v|≤4. To compare
⟨Sv,Sv⟩ with C_b, use functions Kᵢ with Kᵣ=Sv, Kᵣ₊₂=Lu,
|K₀|≤4U and ⟨Kᵢ,Kᵢ₊₂⟩=‖Kᵢ₊₁‖² for 0≤i≤r. For example one
self-adjoint map extending the unmarked end suffices. Then
‖Kᵣ₊₁‖²=C_b by the actual mixed pairing. If ‖Kᵣ‖²>t C_b
the norms squared increase by at least a factor t per step
going back to 0, by Cauchy. So for t≥1, d≤n, n≤(n−d+1)t and
z^d≤t^r, on the Wilson law one obtains

    (n−d+1) z^d (F − (t²−1) C_b)
        ≤ 16 ((n+1) ⟨S,Rₙ⟩ + n ‖U‖²).

The norms and pairing use the reference from 23:03. This
estimate is conditional on the two representations. It would
allow d large at fixed t>1, then the cutoff limit before t↓1,
given suitable growth bounds for the two terms at right.

[oblique_products.py](../checks/oblique_products.py) tested the
inequalities on six transfer models. Expanded 128 ordered products
per model with rational entries. In four models AD≠DA. The mark
bound is one, and the corresponding coefficient one sufficed.
See log/products.log. Memory guard passed, priority denied,
lock released. No inference to Wilson theory from these models.

Next try to construct the representations. Use the lower path
with a moving endpoint and all plaquettes weighted as in Split.
One step appends a time interval at the moving end. Check that
the two-wall kernels read only spatial links before using
reflection at a seam. Try to derive the integral recursion first,
keeping all gauge transformations and field exchanges explicit.

## 2026-12-31 00:07 UTC · Actual Wilson transfer, one step

KERNEL. The representation now has an operator on the original
field space. For [x,y] start with a path from y round the seam
through zero to x. Move y by even steps. Hold all the different
right boundary data on one reference plane. Only even widths
of at least two sites are needed below.

[Insert](../lean/oblique/WilsonSliceInsert.lean) and
[Attach](../lean/oblique/WilsonSliceAttach.lean). An insertion in
the lower path equals the unmarked path times the prediction.
The upper action factor is fixed on the retained arc and cancels
in the ratio. For x<y<z attach [y,z] to the lower path for [x,z].
The seam rule for the action gives the product before integration.
Keep x,y,z fixed, use two independent Haar fields, and exchange
the outside of [y,z]. The integral is the product of the upper
kernel on [y,z] and the lower kernel for [x,z]. Integrating y
last gives the lower path for [x,y], also with the mark present.

[Spatial](../lean/oblique/WilsonSliceSpatial.lean) and
[Reverse](../lean/oblique/WilsonSliceReverse.lean). A gauge
transformation at the next time after each boundary changes
the outgoing temporal links as desired while fixing boundary
spatial links. Use Haar invariance of the marginal to integrate
those temporal links. Reflection now acts on just the spatial
boundary data. For a temporal face it reverses the order of
the two time origins and changes orientation.

[Position](../lean/oblique/WilsonSlicePosition.lean),
[Crossing](../lean/oblique/WilsonSliceCrossing.lean) and
[Equal](../lean/oblique/WilsonSliceEqual.lean). Reflection
through b identifies the lower path for the outer cut with the
upper path for the inner cut, with the same two arguments.
With insertion it gives the upper kernel times v. Reflections
also identify equal even widths starting at the same parity
and give symmetry under exchange of the two boundary arguments.

[Operate](../lean/oblique/WilsonSliceOperate.lean),
[Adjoint](../lean/oblique/WilsonSliceAdjoint.lean) and
[Append](../lean/oblique/WilsonSliceAppend.lean). Refresh just
the reference plane with a Haar field weighted by the kernel.
Exchange that plane in two fields to prove self-adjointness in
the product Haar pairing. Translate the integration variable of
the seam formula to see that the operator appends one interval.

Logs Insert.ceq6aalq, Attach.xclcw11u, Spatial.syppgkyq,
Reverse.ilevv3a3, Position.fabv_t4y, Crossing.j8hjcc79,
Equal.36itv1g8, Operate.nqpdalbg, Adjoint.d1c8y1t3,
Append.7wea17mw. Corrected the side argument of locality,
rewriting under the product integral, a modular cast, ambiguous
names and unused instances. Standard axioms only. Next combine
the operations with one positive normalization per two sites.

## 00:13 UTC · Unmarked error with arbitrary integer power

KERNEL. [Power](../lean/oblique/WilsonSlicePower.lean), Transfer.power.
The two representation hypotheses in Shift.amplified have been
discharged for even displacements in the finite Wilson law.
Write b=a+2j, j>0. Normalize every pair of extra time steps by
ρ>0. Use the path Pᵢ on the lower side for [b,H+a+2i], multiplied
by ρ^(j−i), with its right argument always taken from H+a.
Then P₀=L and P₂ⱼ=S. Let X be the scaled unmarked transfer for
2k steps, Y for 2(k−2j) steps. Split the *kernels* at their
pointwise minimum A and put D=X−A. Denote their operators by
the same letters. Take

    R = ⟨P₂ⱼ, (A+zD)ⁿ Pₙₖ⟩,   U = P_{(r+2)j}.

As before the pairing uses Haar divided by the actual partition
function Z. Then

    (n−d+1) z^d (F − (t²−1) C_b) ≤ 16 ((n+1) R + n ⟨U,U⟩).

Here k>2j, H+a+2 max(nk+2j,(r+2)j)+3≤2H, z,t≥1, z^d≤t^r,
d≤n and n≤(n−d+1)t. This uses symmetric cyclic continuous trace
bounded in modulus by one, second countability and the normalized
finite probability law. No decay of R or size bound for U is
established here. The left side is independent of ρ. The right
side depends on its choice, including through the minimum A.

[Even](../lean/oblique/WilsonSliceEven.lean),
[Scaled](../lean/oblique/WilsonSliceScaled.lean),
[Realize](../lean/oblique/WilsonSliceRealize.lean).
The transfer for 2k steps takes P_{i+k} to Pᵢ. This holds also
for the inserted paths. Iterate with k=j starting at (r+2)j
to supply the marked ladder. [Product](../lean/oblique/WilsonSliceProduct.lean)
uses Lᵢ=P_{(n−i)k} and Sᵢ=P_{(n−i)k+2j}. Then X advances both
sequences and Y takes Lᵢ to S_{i+1}. [Finite](../lean/oblique/WilsonSliceFinite.lean)
extends the abstract inequalities beyond n without any geometry
there. The estimate through n is unchanged.

Logs Even.dqzu8fmh, Scaled.6ssridt8, Realize.uhirdeqi, Finite.77m0h9sc,
Product.g0_qto2a, Power.zh3926nd, suite-power.log. Resolved a
unification timeout by specifying all three intervals, removed
an unused order instance and unfolded operators for rewriting.
PowerBatch verified, 16 reports, standard axioms only.

Next bound the loaded product R. Control D in Hilbert–Schmidt
norm by the distance between the two unmarked kernels. Test
whether convolution and convexity bound that distance at a
power rate in j/k using only unmarked norms at nearby times.

## 00:19 UTC · Quadratic bound at two wider times

KERNEL. Write Kᵢ for the unmarked kernel at 2i sites multiplied
by ρⁱ. Write |K|² for its integral square under two independent
Haar fields, with no factor of Z. [Convolve](../lean/oblique/WilsonSliceConvolve.lean),
[Column](../lean/oblique/WilsonSliceColumn.lean) and
[Bracket](../lean/oblique/WilsonSliceBracket.lean) prove convolution,
action on columns and the identity (Kᵤ,Kᵥ)=|K_{(u+v)/2}|² when
u+v is even. The interval endpoints stay on lattice planes.

[Dilation](../lean/oblique/WilsonSliceDilation.lean) proves

    4 |K_{c−j} − K_{c+j}|² ≤ |K_{c−2j} − K_{c+2j}|².

Subtract the left from the right. The result is exactly
|K_{c−2j} − 2 K_c + K_{c+2j}|². Iterate m times with z=2^m.
For c>zj and space through c+zj, the squared norm of z times
the original difference is at most |K_{c−zj}|² + |K_{c+zj}|².

[Hilbert](../lean/oblique/WilsonSliceHilbert.lean) and
[Inflate](../lean/oblique/WilsonSliceInflate.lean). Apply Cauchy
on the fresh plane and exchange it in two fields to factor the
integral of the bound. With X=K_{c+j} and Y=K_{c−j}, the square
of the operator norm of A+zD can be bounded by

    2 ( |K_{c+j}|² + |K_{c−zj}|² + |K_{c+zj}|² ).

This is used in product_mass and budget, without constructing a
completed Hilbert space. A linear scale ratio z is available
instead of its square root. Ordinary unmarked integrals suffice.

Logs Convolve.cof8y7po, Column.gl_8uzuq, Bracket.94d_ek1v,
Dilation.ukwjx6ax, Hilbert.1v42zjg_, Inflate.0hu9n0g9,
suite-dilation.log. Corrected rewrite order, an implicit scalar,
the side of an inequality to expand, and unused arguments.
DilationBatch verified, 17 reports, standard axioms only.

Next try to use a single earlier unmarked integral for all three
terms and for the Pᵢ. Need to handle odd H, see WilsonRead.period.
A reflected Pᵢ has site width H+2j−2i. For odd H, split a kernel
of even width q just before the end. Its squared norm should
equal the pairing at widths q−3 and q+3 by reflecting the
three-site piece through the seam.

## 00:25 UTC · Single unmarked cost for odd or even H

KERNEL. [Suppression](../lean/oblique/WilsonSliceSuppression.lean),
Transfer.suppress. Fix ρ by ρ^H=1/Z. Write z=2^m, R=zj,
L=⌊H/2⌋+j+2−R and B≥max(1,⟨P_L,P_L⟩). The lower path at L
has width 2R−4 if H is even and 2R−3 if H is odd. For j>0,
b=a+2j, n≥1, b+7≤R, (6n+6)R≤H, take t≥1, d≤n such that
z^d≤t^z and n≤(n−d+1)t. Then

    z^d (F − (t²−1) C_b) ≤ 16 (2n+1) (6B)^n B.

No assumption about the size of the normalization of the local
operator appears in this finite inequality.

[Complement](../lean/oblique/WilsonSliceComplement.lean) and
[Back](../lean/oblique/WilsonSliceBack.lean). Pair two lower paths
with the same left plane and right reference plane. Exchange the
left plane for fresh Haar data, translate, then reflect each path
into a separate upper interval. When i+u+2k=H+2j the scalar from
the profile pairing is precisely ρ^(2k).

[Between](../lean/oblique/WilsonSliceBetween.lean) and
[Parity](../lean/oblique/WilsonSliceParity.lean). Start with a
kernel of width 2k. Move its left end by ±δ, where δ=2 for even
H and 3 for odd H. The resulting intervals have the required
reflections. Their kernel pairing equals the original squared
norm by reflecting the removed piece, using convolution twice
and interchanging integrals. Thus |Kₖ|²=⟨Pᵢ,Pᵤ⟩ with
2k+2i=H+2j+δ and 2k+2u=H+2j−δ. This avoids a half-site
reflection rule and handles the odd L of the original challenge.

[Cap](../lean/oblique/WilsonSliceCap.lean) proves ⟨Pⱼ,Pⱼ⟩=1
and convexity of i↦⟨Pᵢ,Pᵢ⟩. Therefore all squared norms from j
to L are at most B. [Radius](../lean/oblique/WilsonSliceRadius.lean)
and [Single](../lean/oblique/WilsonSliceSingle.lean) check all
widths. For R≤k≤3R the two profiles both lie in that range.
Use c=2R, r=z. The inflated product has squared operator bound
(6B)^n and the unmarked test pairing is at most (6B)^n B.

Logs Complement.5c010_oj, Back.0si6pgib, Between.gg8xq6oy,
Parity.27wam3kg, Cap.4swnq7af, Radius.i533t314, Single.ggdftbpp,
Suppression.__1dyggw, suite-suppression.log. Corrected integral
rewriting, pairing order, transparency of a local definition,
unused typeclasses and an unnecessary unfold. SuppressionBatch
verified, 19 reports, standard axioms only.

Next pass to the cutoff limit with polynomial normalization and
a subpower bound on the unmarked integral at each fixed fraction
of H needed by the product. Neither input is established.

## 00:28 UTC · Passing the single cost to physical units

KERNEL. [Rates](../lean/oblique/WilsonSliceRates.lean) and
[PowerGap](../lean/oblique/WilsonSlicePowerGap.lean).
In Dyadic.control at a fixed physical scale k require some p
working for arbitrarily large n. For each such n and each M,
eventually at all fitting cutoffs require some m≥M with

    b=a+2j,   z=2^m,   R=zj,   b+7≤R,   (6n+6)R≤H,
    B≥max(1,⟨P_L,P_L⟩),   w² B^(n+1) ≤ z^p.

Thus polynomial growth of w² in z with degree independent of n
and subpower growth of B would suffice on suitable radii.
The condition concerns one unmarked path plus the normalization.
It is open. There is no bound on a marked fourth moment in it.

Assuming matching, the scaled correlation w² C_b is eventually
below Z(k+1)+1. Given ε>0, first pick t>1 to make (t²−1) times
this upper bound at most ε/2. Choose d=p+1, then a large n
for the fit at t. Eventually z^d≤t^z since every fixed multiple
of m is eventually bounded by 2^m. Apply Transfer.suppress.
The scaled additive part is at most 16(2n+1)6^n/z. This proves
w² F≤ε eventually under control, see vanishing_cost.

Dyadic.gap_of_control is a conditional implication for SU(2).
It still assumes matching, rotation, the field and curl data,
control and enough local savings. In particular it does not
prove control from the continuum physics. Logs Rates.2rfg_mgk,
PowerGap.2anpqz35 and suite-rate.log. Seven reports, standard
axioms only.

Next address the local savings. Large savings require reaching
many successive planes. Try a different test using the prediction
on [t,H+a] for each t. Removing the next plane is an orthogonal
increment. A single force there might witness a fixed fraction
of that increment without comparing the previous updates.

## 00:36 UTC · A local conditional covariance test

KERNEL. [Peel](../lean/oblique/WilsonSlicePeel.lean) proves that
the energy loss from removing one plane is at least the saving of
any single separated sweep at that plane on its exact prediction.
It uses screen gradients and hence mixed differences. For a
different test, remove one or two sites at a time.

[Tilt](../lean/oblique/WilsonSliceTilt.lean) and
[Benefit](../lean/oblique/WilsonSliceBenefit.lean). Use SU(2).
For A a retained region and x a retained site remote from M, use
a calibrated rotation T of two outgoing links at x. Let r be the
Wilson weight at TU divided by that at U. It depends only on the
local faces. Condition on A, writing

    f = E[M|A],   m = E[r|A],   c = E[r M|A] − m f,
    P = E[f²],    gain = E[c² / (m(1+m))] / 2.

Exactly c=m(f∘T−f). Resampling outside A commutes with T. Haar
invariance gives E[m(h∘T)]=E[h] for h reading A. If B⊂A omits
x and g=E[M|B], then g∘T=g. Minimize (f−g)²+m(f∘T−g)²
pointwise in g. Its expectation is twice the loss P−E[g²],
so the loss is at least gain. [Average](../lean/oblique/WilsonSliceAverage.lean)
proves gain ≥ half the accepted jump energy from the full weight
ratio. The supporting line for r/(1+r) at m leaves a nonnegative
remainder. The linear term integrates to zero.

[Erase](../lean/oblique/WilsonSliceErase.lean) and
[Order](../lean/oblique/WilsonSliceOrder.lean). Remove x and
its spatial mirror (possibly the same site), preserving the
Depth symmetry. Begin with [a,H+a] and visit any finite list
of sites in [a,b). Sum gain/P on the current retained region
using a fresh conditional prediction for each removal. Skip
missing sites and count zero on zero power. For this sum S,

    C_b − F ≤ exp(−S) C_a.

[TiltGap](../lean/oblique/WilsonSliceTiltGap.lean). Thus frequently
obtaining S≥log 257 at every sufficiently large physical dyadic
scale suffices under the unmarked control and the same continuum
hypotheses. Conversely under those hypotheses, absence of a gap
forces every ordering to miss this threshold eventually at
arbitrarily large such scales. No proof that the test succeeds.

[oblique_tilts.py](../checks/oblique_tilts.py) enumerates binary and
ternary six-spin laws by rational sums in 24 cases. The score
agreed with the prediction change. Single binary deletions gave
equality. There were 24 strict improvements over using the raw
ratio among all the rotations tested. These are examples on
other laws, without SU(2) inference. Log tilts.log, memory guard
passed, priority denied and numeric lock released.

Logs Peel.gx9fca0e, Tilt.3b0j0i2n, Benefit.8wcaa1ck,
Erase.ue9ekbgt, Order.xbq9z5vp, Average.vqpzsouo,
TiltGap.alxxajn6, suite-tilt.log. Fixed componentwise multiplication,
a namespace, a commutativity lemma, locality for the original mark,
nonzero denominators, and a declaration name collision. TiltBatch
verified, 19 reports, standard axioms only. Next scrutinize the
input of the local test and check the accumulated Lean results.

## 00:40 UTC · A possible improvement for polynomial thermal growth

At ed043ad4e, individual builds and grouped builds cover 422
heat and oblique sources, 1385 distinct axiom reports, 237 in 78
new modules. The new reports agree, sources match the grouped
manifests and new committed blobs. LeanChecker replayFromImports
passed for the seven groups CountBatch through TiltBatch, following
SlicesBatch and DepthBatch. Simultaneously imported the 78 individual
objects, checked 26 signatures. See audit-tilt.log, replay-tilt.log,
all-tilt.log, import-tilt.log. No independent provider review.

Proposal. The factor B^n came from Hilbert–Schmidt control at
the block length. Try to control the *entrywise* positive part
of the time difference in operator norm with much less B loss.
For a symmetric strictly positive transfer T, take f>0 of unit
L² norm and set aᵢ=Tⁱf, Kᵢ the kernel of Tⁱ. Write Mₖ=⟨f,aₖ⟩.
For 0<i<k define

    Qᵢ(x,u)=f(x)Kᵢ(x,u),  vᵢ=a_{k−i},
    Eᵢ=∫ Qᵢ(x,u)vᵢ(u) log(Kᵢ(x,u)/(f(x)vᵢ(u))) dx du.

On x,u,v compare Qᵢ(x,u) v_{i+1}(v) with Q_{i+1}(x,v) vᵢ(u)
under density T(u,v). Relative entropy including the two mass
terms should equal Eᵢ−E_{i+1}+M_{k+2}−Mₖ. Use the backwards
amplitude v in the reference so that Eᵢ can be bounded above
using log of the unmarked squared kernel norm. Reverse the
next edge and add the two absolute errors. This should dominate

    ∫ f(x) |K_{k+2}(x,y)−Kₖ(x,y)| f(y) dx dy

up to ⟨a_{i+2}, |vᵢ−v_{i+2}|⟩ by convolution. Average i
over many steps. Bound remaining powers of T on f by interpolation
to much longer times. Check the triangle inequality and both
time indices independently first. No such bound assumed.

## 00:45 UTC · Keep the correction

Scratch flow.py, flow.log in the same temporary run directory.
18 symmetric positive-entry matrices of sizes 2 through 5,
L=1,2,3. Rational checks on both masses, the triangle inequality,
Cauchy–Schwarz on the correction and the moment increment. Decimal
precision 50 on the entropy identity and one-edge variation with
absolute tolerance 10⁻⁴⁰. All passed. No sample needed a nonzero
correction to meet the inequality. That observation supplies no
proof that we can omit it. OS denied lowering priority as before.
WilsonSliceFlow and Edge now pass individual Lean checks on the
tensor integrals and one-edge entropy inequality. Initial integral
rewrite failed until the tensor was kept explicit. A rearrangement
of the negative difference was needed in the scalar inequality.

## 00:51 UTC · Repair of an import cycle

The first Reverse build of two_edges collided with the old module
of that name. I also wrote two drafts to Balance and Endpoints.
After a stalled import, three probe timeouts and an inspection of
git status, I moved the drafts to FlowReverse, FlowBalance and
FlowEndpoints, restored all three earlier sources from ed043ad4e
and compared the hashes with the original individual build logs.
Rebuilt the affected earlier object, Reverse.a5aw4h0h. The source
graph of all 428 modules at this point is acyclic. File creation
now refuses name collisions. The interrupted runs count for nothing.

## 00:54 UTC · Absolute variation bound proved

WilsonSliceFlowVariation.Powers.estimate (namespace Time.Flow).
For a positive symmetric transfer with continuous kernels Kᵢ
on the field, take f strictly positive of unit Haar L² norm,
u(i)=‖Tⁱf‖² ≤ M through 4L+2, and B ≥ max(1,‖K_L‖²_HS).
For every positive z with z² ≤ L and z² log B ≤ L, Lean proves

    z ∫ f(x) |K_{4L+2}(x,y)−K_{4L}(x,y)| f(y) dx dy ≤ 14 M.

The main estimates are FlowBalance.balance, FlowEndpoints.entropy_upper,
FlowMoment.Powers.correction and FlowSum.sum_bound in their respective
files. The sum uses i=L,L+2,…,3L−2. Twice the backward correction
times d is at most d²u(i+2) plus the second difference of u at
4L−i−2. Convexity sums the latter and bounds L(u(2L+1)−u(2L)).
Final choice d=1/z. All ten individual files and FlowBatch pass,
27 axiom reports, no warnings, 432 heat and oblique sources covered
including prior groups. See suite-flow.log and out/FlowBatch.log.
After the name repair, fixed the power rewrites and explicit
continuous map applications. No Wilson cutoff conclusion yet.

A shorter possible proof suggested by the checks. Marginalize each
edge over v first. Its difference at u is already vᵢ(u) times
Kᵢ−K_{i+2} in that row, so the correction might be avoided.
Keep the verified estimate. Next bound u using longer powers,
turn this quadratic test into an operator estimate and transfer
it to the Wilson field with the off-plane links fixed.

## 00:59 UTC · Operator bound and Wilson product

Pushed the variation argument as 15e614a5b. Individual Lean checks
now through FlowProduct. The n-th root M of a long-time bound E
suffices as the moment cap. Apply discrete convexity to
u(i k)/Mⁱ using the squared norm of T^((i+2)k)f−M T^(ik)f.
On unit positive test functions, the inflated kernel has quadratic
form ≤15M. Testing on a scaled sum gives norm ≤60M on positive
inputs. Integrating this estimate on each fixed off-plane fiber
works since the refreshed kernel reads only the plane on its left.
For k=4L+2 one can bound the whole product by 60ⁿE² if E bounds
the squared kernel at nk blocks and the two endpoint path masses.
The short-time bound B appears only via z² log B ≤ L. This is
useful when B is much larger than E. The cost in time is that
the longer block must fit the period. Fixed an integral rewrite,
the order of the kernel symmetry simplification and the exponent
in a power rewrite. Next enforce both radii and the continuum rate.

## 01:00 UTC · Two unmarked integrals

Scales and suppress_flow passed individual checks. At radii
R=L j and S=n(4L+2)j require Fits with one block at each radius
and n≥1. For bounds B and E on the respective thermal integrals,
z≥1, z²≤L, z² log B≤L, z^d≤t^L and the earlier count condition,

    z^d (far−(t²−1)C_b) ≤ 16(2n+1)60ⁿ E².

No uniform estimate on either integral has been used. To take the
cutoff limit try n=q r, d=2r for q sufficiently large depending on
t>1. Allow r to increase with the cutoff. With z=2^m, z r≤L and
w²E²≤z^r, the extra power z^r should absorb the entire overhead
for all r≥1 when m is large enough depending only on q and the
error tolerance. Only need a common frequent set of good cutoffs
for the two unmarked tests and the local response.

## 01:03 UTC · Cutoff implication and checks

[FlowGap](../lean/oblique/WilsonSliceFlowGap.lean) proves
Time.Dyadic.gap_of_joint for the same SU(2) axis and charge
hypotheses as gap_of_response. At every sufficiently large dyadic
k require joint, meaning that for arbitrarily large q and every M
one can frequently find a cutoff with the response sum at least
log 257 and the two unmarked bounds above for n=q r, z=2^m,
m≥M, r≥1, z r≤L and w²E²≤z^r. This includes fixed r for a
polynomial allowance and permits unbounded r. The proof takes
t>1 close to one, q large for that t, m large for q and the
error tolerance. The factor 16(2qr+1)60^(qr) is at most
(16(2q+1)60^q)^r. Neither joint nor the matching has been proved.
An ambiguous off in the combined build was resolved to Transfer.off
in the fiber integrals. All ten files passed individually and
JointBatch passed with 30 reports, standard axioms only. See
suite-joint-qualified.log and out/JointBatch.log.

[oblique_flow.py](../checks/oblique_flow.py) checked the direct
single-edge marginal in exact rational arithmetic over all
i=L,…,3L−1 on the 18 matrices and used 60-digit arithmetic for
the logarithms. On 12 binary product chains of 100 or 1000
coordinates it also evaluated absolute kernel differences and
the inflated operator norm by binomial sums over the Hamming
distance. All passed with memory guard and numeric lock. The OS
again denied nice. For instance at dimension 1000, L=16384, n=32,
damping 0.5, the two log squared kernel norms were about 576
and 1.27·10⁻¹¹, the inflated norm about 1.00044. See flow-cubes.log.
These numbers illustrate scale separation in those chains only.

## 01:04 UTC · Can the marked difference pay for the far edge?

At 3e9ca4e84 all 442 local sources agree with grouped manifests.
The 294 new individual axiom reports across 98 modules agree with
grouped reports. 1442 unique axiom reports in total. Verified new
sources against the commit, replayed FlowBatch and JointBatch with
LeanChecker and imported all 98 together with 36 signature checks.
Logs audit-joint.log, replay-joint.log, all-joint.log and import-joint.log.

Try to avoid assuming unmarked control. For b=2a and a symmetric
positive-entry transfer T with site mark m, let C_a and C_b be
the two correlations, F the loss on the remote wall. Test how
large F/C_a and F/(C_a−C_b) can be as H/b increases. A uniform
vanishing bound for the first ratio would suffice for the local
test and a simpler limit argument. The counterexample at 23:51
concerns a different inequality in a relaxed model.

## 01:05 UTC · Counterexample candidate to a universal marked comparison

A floating-point eigenvalue scan of 24000 small positive kernels
suggests that F/(C_a−C_b) can be large. See scratch ratio.py,
ratio.log. The generalized eigenproblem discarded small denominator
eigenvalues. This is exploratory only. The OS denied nice. Numeric
guard and lock passed. A simpler symbolic example suggests the
stronger failure F/C_a→1, even with an odd mark.

Use four states in two pairs, mark +1 on the first pair, −1 on
the second. Write P for the projection on constants, Q for the
projection on the two within-pair contrasts. Let T=P+λQ for
0<λ<1/2, positive entries, symmetric and positive semidefinite.
Then for 0<b<l the marked kernel T^b M T^(l−b) should equal
λ^l Q M. Therefore C_a=C_b, and the common prediction should
retain less than λ^(2s) of C_b, for s=b−a>0. Check by direct
enumeration independently. If confirmed, this concerns general
reversible transfers and exponentially small power. It is not a
Wilson counterexample.

## 01:09 UTC · The universal relative estimate fails

[Contrast](../lean/oblique/WilsonSliceContrast.lean) through
[ContrastLimit](../lean/oblique/WilsonSliceContrastLimit.lean)
proved the following in Lean. The four-state example has positive
entries, row sums one, a Gram factorization and a pair-swap
symmetry reversing the bounded mark. Matrix multiplication gives
T^l=P+λ^l Q and the marked formula proposed above. On a ring of
length 2H the trace gives Z=1+2λ^(2H). For 0<a<b<H,

    C_a=C_b=2λ^(2H)/Z,
    (C_b−F)/C_b=λ^(2s)(1−4λ^(2H))/(1−4λ^(2H+2s)).

Here s=b−a, the marked arc has length H+s and the opposite
arc length H−s. Contrast.conditional identifies the ratio of
marked and ordinary weights on the marked arc. Contrast.opposite
checks the power at s=0. Contrast.obstruction gives, for every
δ<1, all sufficiently large a and all H>2a, F>δ C_a for b=2a.
Thus H/b can diverge. Contrast.vanishes also gives the limit
zero for the unscaled signal. There is no dimension-free argument
using just those transfer properties to bound the relative loss
by a quantity vanishing with b/H. This leaves open estimates
using a lower bound on the signal or growth control on the
physical normalization. This example has a zero eigenvalue.

Independently, four.py enumerated every assignment on eight
rings with H=3,4,5, grouping by all states on the retained arc
and evaluating conditional means from counts. Exact rational
results in four.log, e.g. λ=1/4, a=1, b=2, H=5 gives
C_a=1/524289 and F/C_a=1310720/1398101. Guard and lock passed,
priority change denied. These short rings test the formulas,
outside the geometry imposed on Wilson slabs. The four individual
files and ContrastBatch passed, 14 reports, after fixing the
Boolean cases, clearing denominators explicitly, and evaluating
the pointwise quotient in the limit. See suite-contrast.log.
Lean proves the matrix formulas and limits. It does not use the
enumerator.

The committed [enumerator](../checks/oblique_contrast.py) uses
integer step weights and also tests a=2, b=4 at H=5 and strict
loss on every ring. All ten checks passed. Log arc-count.log,
same priority denial and numeric safeguards.

## 01:15 UTC · Proposed two-sided local test at 0896621b7

A force at an interior plane sees exactly one member of the nested family
of predictions. Pair against an alternating sum of consecutive differences.
The two coefficients adjacent to that plane should add. Check cross terms
between local moves at different times using spatial separation and derive
a weighted estimate for the logarithm of the surviving power. The open step
will still be a lower bound on the resulting Wilson responses.

## 01:17 UTC · Locality and overlap

[Walls](../lean/oblique/WilsonSliceWalls.lean) passed Lean after
importing Reach for the depth estimate and expanding both sums before
using symmetry. It proves exact detection at the force's own time and
zero pairing for two forces at distance at least two. Consequently
the Gram matrix is tridiagonal. With positive powers P_i and
c_i=1/√P_i, set v_i to the force for prediction i+1 multiplied by
c_i slope_i/price_i, R=Σ‖v_i‖² and B=‖Σv_i‖². Plan to prove

    4 R² ≤ (2 R − B) log(P_0/P_end).

The factor 2R−B is the squared norm of the alternating sum and the
same proof should work for arbitrary nonnegative increasing weights
with the log replaced by Σ c_i²(P_i−P_{i+1}).

[Independent enumeration](../checks/oblique_alternate.py) formed
predictions by suffix counts and local residuals by resampling one
coordinate on binary Markov paths, with c_i=r^(−i), r the correlation
per step. All 12 cases passed in alternate.log. Preflight and lock
passed, priority change denied. In a single chain with r=15/16 and
four interior updates R=6975/30784, weighted loss 155/256 < 4R.
On two independent chains using alternating coordinates B=R. A blind
factor four would be false for the overlapping binary update. These
models test the algebra and do not give a Wilson rate.

## 01:21 UTC · Alternating bound proved

[Signs](../lean/oblique/WilsonSliceSigns.lean) through
[Alternate](../lean/oblique/WilsonSliceAlternate.lean) give
a finite test on the SU(2) Wilson law. Write A_i for the force
at the (i+1)st moving plane, s_i for its pairing with f_{i+1},
p_i for its squared norm. The predictions f_i and powers P_i
are those of [Peel](../lean/oblique/WilsonSlicePeel.lean).
For n interior planes and any real amplitudes t_i and weights c_i,

    (Σ t_i (c_i+c_{i+1}) s_i)²
        ≤ (2 Σ t_i² p_i − ‖Σ t_i A_i‖²) Σ c_j²(P_j−P_{j+1}).

The rightmost sum has n+1 terms. The proof uses an alternating
sum of the consecutive prediction differences. For positive terminal
power set c_i=1/√P_i. Then that last sum is at most log(P_0/P_{n+1}).
With t_i=c_i s_i/p_i the left side is at least 4R² as proposed.
Lean's Interior.estimate allows all t. For the explicit corollaries
we used t_i=(c_i+c_{i+1})s_i/p_i. With R=Σ s_i²/(p_i P_i),
Interior.log_test gives 2R ≤ log(P_0/P_{n+1}) unconditionally on
these moves. Interior.spaced_test gives 4R in place of 2R when the
sites on different planes are separated. Each sweep still requires
separation on its own plane. Zero prices contribute zero.

Shift.alternate_signal gives 257(C_b−F) ≤ C_a if either lower
bound reaches log 257, or if the measured quadratic test reaches
that threshold for some amplitudes of positive cost. Terminal
power zero is included. The unproved physical inputs are a lower
bound of this size and negligible rescaled F on common cutoffs,
plus the continuum data above. No dependence of the proof on the
binary checks. Individual Lean checks and AlternateBatch passed,
23 reports, suite-alternate.log. Fixed a dependent rewrite under
an if and normalized reciprocals explicitly.

Next try the initial fixed-plane alternative. The squared norm of
the difference of aligned predictions at distances i−1 and i+1
is C_{i−1}−2 C_i+C_{i+1}. Sum with U_i=∏_{j=−4}^4 (i+j).
The second difference of U should be 72 H_i where
H_i=∏_{j=−3}^3 (i+j). A strict weighted surplus over 72 times
the signal should bound its dyadic sum by the entry at the start.
Try to use a local test on the aligned difference and avoid any
estimate on F. Check the critical power and the cutoff endpoints.

## 01:23 UTC · Fixed-plane controls at 4980b2b82

Use unit a=shell c 0 and C_i=corr(2ai). Measure Q_i by
the squared correlation with M_{−(i−1)a}−M_{−(i+1)a} of any
continuous trial observable on time zero divided by its second
moment. Then Q_i should be at most the curvature above. Write
S=Σ H_i C_i and T=Σ U_i Q_i from 5 through 2^m. Test
m(T−72S)≥L S for arbitrarily large L and m, frequently in the
cutoff at each fixed m. The telescoping identity should give
T−72S ≤ 9! C_4. Thus a fixed positive surplus ratio suffices
and even a ratio falling slower than 1/m may work.

[Exact controls](../checks/oblique_curvature.py) on periodic
binary transfers with one spin as the test and the critical
sequence i^(−8) with full curvature. The first expectation that
the critical case would approach from above failed at m=3,
52.56 instead of over 72. Checked the terms and corrected that
sign in the diagnostic. All seven critical lists gave less than
72. For rates 1/2, 2/3, 4/5 the final ratios at m=8 were about
80.010, 72.659, 72.020. Identities, upper and lower bounds by
exact fractions, printed ratios rounded. Logs curvature.log and
curvature-control.log. Both preflights and locks passed, priority
change denied. No Wilson premise inferred.

## 01:27 UTC · One-plane criterion verified

[Curvature](../lean/oblique/WilsonSliceCurvature.lean),
[CurvatureSum](../lean/oblique/WilsonSliceCurvatureSum.lean),
[CurvatureWall](../lean/oblique/WilsonSliceCurvatureWall.lean),
[CurvatureGrid](../lean/oblique/WilsonSliceCurvatureGrid.lean),
[CurvatureRate](../lean/oblique/WilsonSliceCurvatureRate.lean) and
[CurvatureGap](../lean/oblique/WilsonSliceCurvatureGap.lean).
Individual Lean checks and CurvatureBatch passed with 16 reports,
suite-curvature.log. Fixed sum endpoints, a namespace ambiguity,
a normalization of the first spacing and an explicit power bound.

This works for any of the second countable gauge models with
continuous cyclic inversion-symmetric normalized trace, any β.
For each i take g_i continuous, reading only the links based at
time zero. Define

    X_i=M_{−(i−1)a}−M_{−(i+1)a}
    Q_i=E[g_i X_i]²/E[g_i²]    (zero if the denominator vanishes).

Translation and projection put the numerator on the common
walls. The Hankel identity bounds Q_i by the centered second
difference of C_i at stride a=shell c 0. No prediction appears
in the inputs of the test. All correlations are bare. For
n=2^m, m≥2, and room at m+1, the exact estimates are

    T−72S ≤ 362880 C_4 − (U_{n+1} C_n − U_n C_{n+1}) ≤ 362880 C_4,
    Σ_{k=0}^m 256^k C_{2^k} ≤ 65793 C_1 + 32768 S.

The first uses the degree-nine polynomial, the second the
blocks (2^k,2^{k+1}] and monotonicity. For L arbitrarily large,
for arbitrarily large m at that L, require that frequently along
the cutoff some g_i give L S ≤ m(T−72S) with room. This would
contradict Dyadic.obstruction in a gapless theory. Curvature.gap
checks that implication assuming the same dyadic matching,
FaceRay data, curl identification and rotation estimate with
d≥6. No uniformity in m of matching and no thermal estimate or
relative far-wall bound is needed. The required one-plane
surplus is open. It is a quantitative large-distance condition,
not established by the three binary examples or the upper bounds.

## 01:29 UTC · Which plane trials can work?

At 939eeee9e try the affine span of spatial plaquette energies on
time zero, with coefficients and offset depending on cutoff and i.
Start with a gauge-invariant spatial function g. For distance 2d
try to bound the square of its mixed reading by C(d) times the
ordinary autocorrelation of g at separation 2d, by projecting both
functions on the walls d and H+d. For an affine sum use the SU(2)
coercivity bound from [ResponseVariance](../lean/oblique/WilsonResponseVariance.lean)
in the denominator. Test whether even optimal linear weights with
K active plaquettes lose all power if K times the individual
centered autocorrelation times (1+640|β|)² vanishes. This is a
hypothesis to investigate, not a proved cutoff rate.

## 01:34 UTC · Price of affine tests

[SpatialTest](../lean/oblique/WilsonSliceSpatialTest.lean) and
[SpatialPair](../lean/oblique/WilsonSliceSpatialPair.lean)
verify the reflection estimate for any continuous g reading only
spatial links based at time zero. Even gauge-dependent g is allowed.
Use the projection on [d,H+d], which is gauge invariant by depth
separation. It depends on the two walls and is fixed under reflection.
With A_g(t)=E[g(0)g(t)] and 3≤d≤H−3,

    E[g(0) M_{−2d}]² ≤ A_g(2d) corr(2d).

[Affine](../lean/oblique/WilsonSliceAffine.lean),
[SpatialFaces](../lean/oblique/WilsonSliceSpatialFaces.lean),
[AffineGrid](../lean/oblique/WilsonSliceAffineGrid.lean) and
[AffineLimit](../lean/oblique/WilsonSliceAffineLimit.lean)
specialize to SU(2). Take g_i affine in spatial plaquette energies
on D_i at time zero. Let A_p be the autocorrelation of the
centered energy of plaquette p. For the fixed-plane criterion,

    V_i = 38400(1+640|β|)² Σ_{p∈D_i} [A_p((i−1)a)+A_p((i+1)a)],
    T ≤ C_1 Σ U_i V_i.

This holds uniformly in all coefficients and offsets. No cutoff
hypothesis is needed for the finite bound. At fixed m≥3, assume
dyadic stress matching with Z(p,3)>0. If each V_i tends to zero,
then eventually every such trial in the available room gives
T < 72 S. It suffices that the weighted sum converges to a number
x with x Z(p,0) < 72 H_8 Z(p,3). This limits the linear approach
under an explicit extra condition. I have not proved the decay
of the individual autocorrelations at a sufficient rate.

[Independent check](../checks/oblique_affine.py) enumerated a
binary Markov chain observed through K noisy sensors with independent
noise of variance one, sensor signal s. Six coefficient and offset
choices for each of 16 cases. All exact checks passed in affine.log.
Preflight and lock passed, priority change denied. Uniform centered
weights capture fraction K s²/(1+K s²) of the squared predicted
difference in this example. Terms can add coherently even with
independent local noise. No inference to Wilson. The six individual
Lean files and AffineBatch passed with 16 reports. Corrected the
direction of a gauge transformation in the first draft, disambiguated
identifiers and made the test summand explicit. See suite-affine.log.

## 01:36 UTC · Can positivity lower the critical coefficient?

The audit at 8183b5bcf found agreement on 363 new reports, 1511
overall across 465 sources. All 15 new batches replayed, 121 modules
imported together and 52 signatures checked. Inspected the matching,
rotation and test hypotheses of Curvature.gap in import-affine.log.

Before trying a smaller coefficient than 72, test whether it could
possibly control the critical dyadic sum by positivity and reversibility
alone. Use a finite chain of K+1 rates and two signs, geometric
stationary weights proportional to 256^(−j) and stay rates
r_j=exp(−1/2^j). On a reset take the stationary weights times
1−r_j, renormalized, and a fair sign. This should give a strictly
positive reversible transition, positive semidefinite, preserving
constants. The sign has exact prediction r_j^a times the current
sign. Try to prove in Lean, uniformly for K≥m, that the dyadic
sum grows at least linearly through m and the optimal one-plane
ratio approaches 72. Scope is the estimate for stationary chains.
These are neither Wilson fields nor finite periodic boundary
conditions. Prior Ink treats a different stencil on ring mixtures.

## 01:38 UTC · Finite transfer check

For cleaner exact constants use r_j=exp(−log(32)/2^j).
[Reset](../lean/oblique/WilsonSliceReset.lean) and
[ResetStep](../lean/oblique/WilsonSliceResetStep.lean)
verify unitality, strict positivity of all entries, stationarity,
detailed balance, the positive quadratic form, the mean-zero sign
and a nonzero centered eigenmode with eigenvalue at least
1−log(32)/2^K. [ResetReading](../lean/oblique/WilsonSliceResetReading.lean)
identifies C_i=⟨mark,P^{2i} mark⟩ and a current-state test with
Q_i equal to the full curvature for i≥1. Still need the estimates
uniform in K≥m.

[Check](../checks/oblique_reset.py) propagated by dense matrices
directly in 70-digit decimal arithmetic. K=5,8,10 passed at the
stated tolerances. At K=m=10, T/S about 70.03072. Preflight,
lock and memory guard passed, priority denied. Log reset.log.
This is a diagnostic, not evidence of a limit.

## 01:42 UTC · Critical coefficient for stationary transfers

[ResetScale](../lean/oblique/WilsonSliceResetScale.lean) through
[ResetSharp](../lean/oblique/WilsonSliceResetSharp.lean) passed
individually and with ResetBatch. All seven files in the construction
gave 30 reports, suite-reset.log. Fixed the denominator cancellation
at zero, used Nat.lt_succ_of_le in the lower bound and explicitly
instantiated the sum in the last identity.

For every 0≤j≤m≤K,

    1/2048 ≤ 256^j C_{2^j} ≤ 4.

The mode at level j gives the lower bound. Squaring the stay
probability at level j+1 gives the probability at j. This makes
the upper estimate a geometric recursion plus the first term.
Convexity bounds n(C_{2n}−C_{2n+1}) by C_n. This controls the
endpoint, so |T−72S|≤13·4^8·4 for m≥2. For m≥2^32 the coarse
constants give m≤2^27 S. Thus the ratio approaches 72 uniformly
for K≥m. No limiting inference depends on decimal arithmetic.

Reset.sharp proves that for any c<72 and any L, eventually in m,
for every K≥m these finite stationary examples have

    m(T−cS) > L S,     Σ_{j=0}^m 256^j C_{2^j} ≥ (m+1)/2048.

Reset.no_uniform_gap gives a centered eigenvalue arbitrarily close
to one. This prevents a lower coefficient in an argument inferring
sublinear sums from these trial measurements using only the general
stationary transfer properties verified here. It says nothing against
a bound using the particular plaquette action, spatial locality, or
other continuum input. Each individual chain has strictly positive
transitions. The comparison does not construct a continuum field.

## 01:49 UTC · Test all affine sources at once

At cb1c7d691 all 472 source hashes matched manifests, 1541 distinct
axiom reports, 393 new in 128 modules. All new batches replayed,
128 imported together with 60 signatures checked. See audit-reset.log,
replay-reset.log, all-reset.log and import-reset.log.

The 01:34 test loses one price per plaquette. A bound by the
variance of a single plaquette averaged along a time line would
retain that loss, prohibitive for sources covering a spatial box
of fixed physical size. Try instead to bound the largest eigenvalue
of the full Wilson plaquette covariance from above by a fixed number
of zero-momentum susceptibilities on even sublattices. This would
complement Response.regression. No bound on the susceptibilities is
assumed for the finite estimate. For a source of one orientation,
cut across coordinate j, and write it as a sum of translates of
different functions g_t based in the slice x_j=0. For large even
separations 2d try to dominate twice each cross term by the sum
of two autocorrelations. Site reflection puts the autocorrelations
at 2d for tangent faces but at 2d−1 and 2d+1 for normal faces.
The odd sum should be bounded above by the even sum by positivity
of the ordinary square. Pay for short separations by contact terms.
Iterate along each axis, leaving only sums with constant coefficients
on selected even sublattices. If successful, average in time before
testing the marked response. Check normal plaquettes, signs, boundary
and the alternating mode. Uniform estimates on the resulting
susceptibilities would still be needed for a cutoff conclusion.

## 02:00 UTC · Upper bound for the whole covariance matrix

[Susceptibility](../lean/oblique/WilsonSliceSusceptibility.lean)
through [SusOperator](../lean/oblique/WilsonSliceSusOperator.lean).
All 14 new modules passed individually with 36 reports. The fresh
grouped build and LeanChecker replay passed, 486 files through
SusBatch. See suite-sus.log and replay-sus.log. Corrected a cast,
a sum over the two parities and the orientation reversal. Explicit
evaluation of translated functions resolved two elaboration timeouts.
[The diagnostic](../checks/oblique_susceptibility.py) used direct
integer transfer powers and absolute row sums in products of four
independent rings. All 16 cases passed, including negative adjacent
or next-nearest correlations and periods not divisible by four.
See susceptibility.log. Machine checks and lock passed, nice denied.
The diagnostic checks the algebra in other measures.

For SU(2), any β and N=2B>0, write P_a for the centered energy
at the origin with face directions a. Write Q(f)=E[f²] and
Π_j f for the sum of the B translates by 0,2,…,N−2 in direction j.
Define

    K = 6 Σ_a Σ_{I ⊆ {0,1,2,3}} 32^(4−|I|) (2/B)^|I| Q(Π_I P_a).

The six directions and sixteen subsets are fixed. Π_I composes
the indicated operators. In Lean K is Columns.cost, using axis
order 2,0,1,3. Thus K uses just contacts and susceptibilities
on even sublattices, including lines and lower-dimensional planes.
For arbitrary real coefficients b on all plaquettes let f be the
corresponding centered source. Columns.operator proves

    Q(f) ≤ K ∑ b_p².

For b supported on origins in the time-zero plane the stronger
Columns.plane_bound proves

    32 Q(f) + (2/B) Q(Π_2 f) ≤ K ∑ b_p².

Opposite site reflections bound the long cross terms at each
step. There are at most eight short even displacements per axis.
Each needs two contacts per side, one to pay the cross term and
one in case the inserted autocorrelation is negative. Separating
parities costs another factor two. The odd sum is at most the even
sum by the translation identity for the square of Π_j f. This
allows both signs of the coupling without link-plane positivity.

This is a finite upper bound for the same covariance as the lower
bound Response.coercive. Its constants are crude. No volume growth
estimate for K has been established. Next test whether the reflected
time autocorrelation at distance 2d is bounded by a multiple of
K/d times ∑ b_p², then compare with the minimum variance.

## 02:04 UTC · What a successful affine trial would force

[SusConvex](../lean/oblique/WilsonSliceSusConvex.lean),
[SusDecay](../lean/oblique/WilsonSliceSusDecay.lean),
[SusResponse](../lean/oblique/WilsonSliceSusResponse.lean),
[SusGrid](../lean/oblique/WilsonSliceSusGrid.lean) and
[SusLimit](../lean/oblique/WilsonSliceSusLimit.lean).
The five modules passed individually and in SusLimitBatch, 12
reports and a successful LeanChecker replay. The grouped run needed
a qualified name for Response.penalty. See suite-sus-limit-qualified.log
and replay-sus-limit.log.

At 50389a9ad the price K was proved for all sources. Now take
f centered with b on the *spatial* plaquettes at time zero.
With A_f the autocorrelation, 2d≤B,

    2d A_f(2d) ≤ K Σ b_p².

Indeed, reflect the difference of f shifted by +1 and −1.
Its nonnegative square gives convexity of A_f on the even grid
away from contact. The periodic reverse identity then gives
monotonicity to the midpoint. Charge the missing terms in the
first d positions and possible negative terms in the whole sum
to the eight short displacements. This proves the estimate with
the time-zero price above. In the mixed reading the constant
offset drops out. Response.regression bounds the sum of squares
of the coefficients by the second moment times 19200(1+640|β|)².

For each g_i affine in spatial plaquettes at time zero the
curvature measurements therefore satisfy, for a=shell c 0,

    R = 38400(1+640|β|)² K/a,
    Q_i ≤ R C_1,     T ≤ R C_1 Σ_{i=5}^n U_i.

There is no restriction on the size of the supports. At any
fixed m≥3 with dyadic matching and Z(p,3)>0, if the affine
trials frequently reach T≥72 S with room along the cutoff,
there is some ε>0 with R≥ε frequently. In particular if R→0,
all the trials eventually miss at that m. The order of quantifiers
does not allow m to be selected after inspecting a single cutoff.
The required bound on K is unproved. Even control of total energy
fluctuations would concern a particular direction in the matrix.
The argument uses separate fixed orientations and sublattices.

## Verification and open work

Checked science commit 3c20fef4f4f1758f089434ffb7e40520e8ffcf6a
on astra/mass-gap-mini. Lean 4.33.1 at
819816b2e0a3bf405af45ae5c7af2491d8f5bee6, fixture
sa-ym4-lean-3932084a with mathlib revision
0df444a360eaa60ab8c11dca51a86af692955474.
Formulation/WilsonDefinitions.lean SHA-256
459555bb5c673a4d395d784b2e563dedcb99747299adee73d13fbe56b723c3f2.

The local suite covers lean/heat and lean/oblique. The 491 source
files matched the grouped build manifests. All 1589 distinct
`#print axioms` reports were confined to propext, Classical.choice
and Quot.sound. The 441 reports from the 147 new modules agreed
with their individual builds. New sources matched committed bytes,
and the individual object files matched their receipts. The 18
new groups passed LeanChecker.replayFromImports. The 147 new
modules imported together with 70 selected signatures checked.
These checks use the same kernel. No separate provider review.
The 15 existing and 12 new checks/oblique_*.py diagnostics passed
during the run. They supply no premises to Lean.

For individual builds, put a fresh output directory first in
LEAN_PATH with the fixture available. Sort the files in the two
directories by their local imports. For each file f, with m its
basename without the extension, run
`lean -R "$(dirname "$f")" -o "$out/$m.olean" "$f"`.
The grouped checks use fresh local builds, collect imports and
close sections per file, reusing installed external dependencies.
No full monorepo build, vocabulary lint, PR or public post.
Only the local origin branch was available.

Local scratch under /tmp/ym4d-slices contains build.py, suite.py,
audit.py, replay.py and all.py. Group manifests and full grouped
logs are in out. The log directory contains the individual logs,
suite-sus-limit-qualified.log, audit-sus-limit.log, all-sus-limit.log,
import-sus-limit.log, replay-*Batch.log and regression.log.
The audit log SHA-256 is
eb5ed5d7b49433b3b180da2f939706eb0d57324a9b82d763520c7a3cd44660bc.

### Remaining decisions in order

1. Prove a lower bound in the Wilson law. For the one-plane route
   take a=shell c 0 in lattice steps and C_i=corr(2ai). With
   H_i the product from i−3 to i+3 and U_i=(i²−16)H_i, sum
   S=Σ H_i C_i and T=Σ U_i Q_i over 5≤i≤2^m. The open condition
   is L S ≤ m(T−72 S) with room, frequently in the cutoff for
   arbitrarily large m at each of arbitrarily large L.
   The most useful untried construction is a nonlinear spatial
   trial on a region of fixed physical size. A benchmark is the
   conditional mean of X_i given links based at time zero. In
   ordinary L², pairing any plane trial with X_i pairs it with
   this conditional mean, so Cauchy–Schwarz identifies the maximum
   over square-integrable trials. This calculation alone gives no
   lower bound. X_i itself reads links outside the plane. The
   comparison chains preclude simply lowering 72 using positivity
   and reversibility. The affine bounds are upper estimates,
   and neither R→0 nor its failure is proved for the physical
   refinement.
2. For the moving-plane route the relative remote cost bound
   fails for general periodic transfers. The counterexample
   has vanishing unscaled signal. The Wilson local response and
   the two thermal bounds of gap_of_joint are still unproved.
   Neither is required by the one-plane criterion. Reweighting
   the upper bounds or adding more predictors without estimates
   would leave the same lower-bound problem.
3. Construct a common continuum theory and verify the hypotheses
   of Curvature.gap there. In particular identify the dyadic
   stress normalization and the curl, realize FaceRay.Data and
   prove Rotation with d≥6 and a threshold controlling the full
   energy spectrum. [StressControl](../lean/heat/StressControl.lean)
   already gives a gapless example for the numerical rotation
   hypotheses alone. The field construction, short-distance laws
   and full-space gap for every target group remain open. No
   positive physical mass is proved here.
