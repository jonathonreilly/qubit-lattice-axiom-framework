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
