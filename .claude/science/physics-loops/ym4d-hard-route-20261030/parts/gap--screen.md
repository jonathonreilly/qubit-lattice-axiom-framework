lead: OpenAI/GPT-6/configured screen-20261230
lease_until: 2026-12-30T23:00Z

# Conditional prediction across Wilson layers

## State of attack

Started 2026-12-30 19:02 UTC at 2651b962ace660dab674d3647cbe922d376a4c1b
on astra/mass-gap-mini. No user deadline. Research only.
The [target](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
requires E, F, S, G together for each group. See
[Jaffe and Witten, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6)
for context. The [port map](../library/port-map.md#0-four-facts-that-shape-the-map)
places the gap beyond CA-I Theorem 0. No imported physical estimate.
The Wilson action, torus and mark specify the finite mathematical problem.
No framework axioms, scale reference, kinetic isotropy primitive, realized
state or fitted value enter.

## 19:07 UTC · Test which sums of strings lose power

The [previous attempt](gap--response.md#what-is-missing) gives relative
suppression for a word. The issue is summation with cancellations.
I will test arbitrary real linear combinations, even when no site
is common to all words. Work on SU(2) at every real β and period N≥2.
Use n mutually separated bases on an inner layer. A term uses k of
them exactly once and ignores the others. The set can vary by term.

Try the operator I+t(I−A) at each selected site. A averages a rotation
and its inverse. Each term should be multiplied by the same
(1+tδ)^k, where δ=1/(1+640|β|). The squared cost of its adjoint on
an exterior test should be at most 1+2t² per site. Aim for decay once
k²δ²/n is large, measured against the norm of the **sum**.
Check the sharp cost with all mixed differences and test variable
degrees. Then attack the actual inner prediction. A small approximation
error relative to its norm could yield a drop without any global
bound for the conditional distribution. Try also direct responses
on successive layers and the far-plane error in opposed time cuts.

## Obligations

- gap: prove enough loss on the actual stress predictions in the
  refining regime for [product_floor](../lean/oblique/WilsonGaugeProduct.lean).
- gap: the common physical limit, field identification, charge data
  and transfer of the energy test to the full space for each group.

Searched the starting branch with rg for mixed rotations, Bessel bounds,
likelihood ratios, prediction, Chapman–Robbins and wall velocities.
Searched parts, Lean, FINISH, library including open-core, l17c and the
CA index. [Single words](../lean/oblique/WilsonResponseString.lean)
use joint eigenconditions. The [earlier trial](../library/astra63-what-a-proof-needs.md#63-how-much-is-lost-by-moving-the-wall-alone)
uses differential scores. The plaquette trial in gap-brainstorm2-max
concerns flux. No matching estimate found in those searches. No novelty
claim. Web search supplied no premise.

Only the local campaign branch is advertised. Main, planning, wider
review surfaces, the PR inventory and vocabulary lint are unavailable.
Matched the workflow, physics-loop references and primitive registry
cached under /tmp/ym4d-slab-sign to git blobs after direct reads
failed. Matched lab_ops and automation_lock under /tmp/ym4d-response.
Machine and dry push preflight passed. Model floor untested, ulimit
unavailable. Branch-local lock and one Lean job with 7000 MB cap.
Local builds and logs in /tmp/ym4d-screen. No ledger change.

## Local response and its products

[Score](../lean/oblique/WilsonScreenScore.lean) and
[Family](../lean/oblique/WilsonScreenFamily.lean) passed Lean 4.33.1,
logs Score.sgrdkl6a and Family.bgcgaf2r. Corrected a subset
hypothesis in Family. Only propext, Classical.choice, Quot.sound.

For a face p let T₊, T₋ be the inverse rotations from
[Move](../lean/oblique/WilsonResponseMove.lean) with the calibrated
angle. Put A f=(f∘T₊+f∘T₋)/2 and σ=1−(w∘T₊+w∘T₋)/(2w) for Wilson
weight w. When g ignores all outgoing links at that base,

    E[σ g f]=E[g(f−A f)],       E[(σ g)²] ≤ 2 E[g²].

The average of the two transported g has squared norm at most
3 E[g²]. Subtraction removes exactly E[g²]. Require that the
base of each selected face is outside the neighbors of each other
base. Then σ at one site ignores all the others. For each subset
A of these faces multiply the corresponding σ factors. Against
an arbitrary exterior multiplier g the products for distinct subsets
are orthogonal. Use a site in their symmetric difference. Their
squared norms are at most 2^|A| E[g²]. No bound on g in the sup
norm occurs. Next combine these responses in a signed test.

## A bound on the norm of a sum

KERNEL. [Test](../lean/oblique/WilsonScreenTest.lean),
[Degree](../lean/oblique/WilsonScreenDegree.lean),
[Rate](../lean/oblique/WilsonScreenRate.lean),
[Words](../lean/oblique/WilsonScreenWords.lean). Logs
Test.1l7d2a_y, Degree.879d3vhp, Rate.165mwpop, Words.ucgal1jn.
Corrected rewriting under local definitions and a missing argument
of image_mono.

Let D be n separated faces and g continuous and exterior to D.
Let F=∑ aᵢ fᵢ. Each fᵢ is continuous and has a subset Sᵢ of D.
On Sᵢ the averaged rotation A acts as 1−δ. Elsewhere in D the
term ignores the outgoing links at the base. If |Sᵢ|=k then

    E[g F]² ≤ exp(−(δ k)²/(8n)) E[g²] E[F²].

For n=0 take the exponential factor as one. For example, take
simple words in the direction-zero links with any continuous
SU(2) return factor ignoring D, as in words. Count k intersections
with the tested origins, in different positions and orders if
needed. The coefficients can have either sign.

For each subset J and each term insert the factors σ from above.
Their pairing is zero unless J⊆Sᵢ. Otherwise it is δ^|J| E[g fᵢ].
Thus inserting ∏(1+tσ) costs at most (1+2t²)^n in squared norm,
yet multiplies the pairing by (1+tδ)^k. Use t=δ k/(4n) and
exp(x)≤(1+x)² on [0,1]. All individual theorems used only the
three axioms listed above. This price can be poor when k≪√n.
Adding interleaved exterior factors in the single-visit version
requires the stated rotation or single-visit tests.

Different check by disintegration, informal. Freeze all links except
the outgoing ones at the selected bases. The remaining density is
a product since no plaquette meets two bases. At each factor use
the signed measure (1+t)μ−t(T₊μ+T₋μ)/2. Its mass is one. The
squared L² norm of its density relative to μ is at most 1+2t²,
by the second difference estimate on the affected action and
Jensen. Tensorize, apply Cauchy–Schwarz on each fiber, and
integrate against the true law of the frozen links. This checks
the multiplication across sites by a separate calculation. It
shares the one-site estimate. No independent provider review.

Next test nonconstant degree. Requiring one common multiplier
can discard useful information. Try pairing against a sum over
independent binary choices, one per site. A choice should kill a
term when it deletes any required site. Seek a bound even when
a term depends arbitrarily on sites outside its required set.
