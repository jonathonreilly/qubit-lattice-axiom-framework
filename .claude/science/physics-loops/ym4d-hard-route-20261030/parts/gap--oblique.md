lead: OpenAI/GPT-6/configured oblique-20261229
lease_until: 2026-12-30T03:39Z

# The two diagonal directions of the marked Wilson pair

## State of attack

Started 2026-12-29 15:39 UTC at 98b34e9461443c13e3217aa4f6d1b127d47e6ac7
on astra/mass-gap-mini. No user deadline. This is the checkpoint.
Target [contract §0.1](../library/cmtev-contract-r8.md#01-done-the-clay-contract),
including all compact connected groups with simple Lie algebra.
I want a gap for the full time generator in one physical theory.
Its positive spectrum must be nonempty. Require E, F and S there too.

## Repo search

- [Sign test](../library/face-sign.md), [time wall](../library/face-modes.md)
  and [quadratic estimate](../library/face-link.md#test-of-the-wall-comparison).
  The ordinary spatial mode support leaves the sign of the cosine sum open.
  Moving-ray hits would give the edge under matching. That equivalence
  by itself leaves the hard part intact.
- Searched FINISH, open-core, l17c, open-registry, library, fresh attacks
  and transfer for moving rays, diagonal time and reflections,
  transverse unimodality and diagonal transfer. [Row 2437 §6](../library/cmtew-crux-gpt-6.3-astra.md#6-removing-the-remaining-torsion-by-a-diagonal-transfer)
  already gives a diagonal operator with a glide. It distinguishes
  straight and rotated periods. Use that distinction for the marked pair.
  [Port map F1](../library/port-map.md) and CA index III 108223
  concern a construction and decay given clustering or a gap.
- Literature search on Wilson plaquette correlations, reflection positivity
  and the [Clay problem](https://www.claymath.org/millennium/yang-mills-the-maths-gap/)
  for context only. No external theorem of infrared decay imported.
  Fetched the sole advertised local branch. No current main,
  ai/execution or PR inventory here. Checked 23 cached methodology
  and registry blobs against the base. No framework primitives used.
  The sparse tree lacks lab_ops, automation_lock and vocab_lint.
  Use this attempt lease and the machine's serial Lean wrapper.
  No public posting, independent review or ledger edits.

## Obligations

- gap: derive a long-distance sign from the actual Wilson weight.
  First use the mirror that exchanges directions 0 and 1 with
  both signs reversed. Its normal is close to the moving direction.
  Determine what is positive at finite period and how much the
  half-period shift costs. Test using odd tangential momenta.
- gap: control the width of the negative part about that normal.
  Try integrating the transverse variables and use both mirrors.
  Compare the predicted width to the free stress and to an isolated
  massive shell. Then try local variations of the plaquette weight
  to control the difference across a diagonal cut.
- gap: product matching, nontriviality, spectral transfer and
  E, F, S in the same phase. Any use of these is conditional.
  Keep finite, iterated-limit and full-space statements separate.
  Write Lean proofs of mathematical steps and report the hypotheses.
  This attempt aims to support G. No result on G yet.

## 15:44 UTC · Repeated pairs

Let n = 2lm, m even, for the two ordinary sides in the
0,1 plane. Take height h=t+x and j=−x. In the diagonal
frame the straight torus closes with a shift by n/2 along
the length-n tangent circle. Call its partition Z. Omitting
the shift gives D with periods (n/2,n/2),(n,−n).
Odd translation modes of the far side enter with a minus sign.
Reflection positivity of the unshifted measure does not directly
give the sign of a straight-torus pair.

Place X=F θF about the center of one block of 2l heights.
Take |F|≤1 and put a translated copy in every block. Test
the product of 1−sX, 0<s≤1/2. Integrating a block gives
T−sB, where T and B are positive Gram operators from the half
blocks. They need not commute. The positive eigenvalues contribute
at most Tr T^m. The negative ones contribute at most s^m Tr B^m.
This can be checked by diagonal moments in an eigenbasis of T−sB.
Even m gives Tr B^m ≤ D by the bounded insertion. Jensen then
suggests pricing a negative mean by s + log(2D/Z)/(ms).
A separate half-block comparison should cost just the connected
four-mark reading times (D/Z)^2−1 in squared error. Try this for
normalized marks, since raw boundedness alone loses the scale.
Test the first inequality on a two-mode transfer with opposite
shift signs. A vanishing straight partition at fixed D should
make the estimate weak. No claim about the moving sign yet.

## 15:46 UTC · Spectral bound

Lean 4.33.1 verified Oblique.trace_bound. It uses real Hilbert
bases including zero modes and an arbitrary norm-preserving closure.
No simultaneous eigenbasis is required. The scalar tangent inequality
is by induction. Squared change-of-basis entries then give the trace
majorant. The spectral expansions and trace identities are inputs.
ObliqueTrace1.log in /tmp/ym4d-oblique had a summation rewrite error.
ObliqueTrace2.log passed with propext, Classical.choice and Quot.sound.
For the probability step I will keep the second moment and use
2s² E X² as the cost per block. This works with just sX ≤ 1/2.

## 15:51 UTC · Comparing the two geometries

ObliqueRing2.log and ObliqueCut2.log passed. First runs exposed
integral rewrites under function addition and an index reversal in
a double sum. Same three axioms. [The two estimates](../library/oblique-seam.md)
give a cost in terms of ordinary partitions and a reflected fourth
moment or, for bounded marks, a logarithmic price for many blocks.
The Wilson gluing is on paper. For a bare mark the latter price
can dominate the normalized signal. The former still needs
large-distance control of a connected four-mark reading.
Neither proves the off-normal sign.

The next comparison uses the diagonal displacement and a tangent
translation of order the square root of that displacement. The
ordinary angular pair has a cancellation at threshold equality,
explicitly left undecided in face-sign §1. Test whether it is
strictly positive even there. The shell measure suggests
D ≥ (ct+5/2)V by dilation of the excess energy. Need the
correlation between the spin-two moments A,B,C for the last
terms. Compare this approach with a direct radial integration
by parts. If this works, derive the cost of nearly invariant
diagonal predictions. A positive edge is still to be proved.
