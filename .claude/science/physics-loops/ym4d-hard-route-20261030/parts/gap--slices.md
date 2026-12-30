lead: OpenAI/GPT-6/configured slices-20261230
lease_until: 2026-12-31T10:54Z

# Loss on opposite time slices

## State of attack

Research on astra/mass-gap-mini from 650b42006da3a0112401814437180460ffb3b607,
2026-12-30 22:54 UTC. No user deadline. Target [clause G](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
in the same theory as E, F and S for each group. All remain open.

I will test the power lost when one moves two opposite planes by s.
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
